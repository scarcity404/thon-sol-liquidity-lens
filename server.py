"""Local, fixed-route bridge for the keyless APIs. Python 3.10+."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError
import time, threading,json
routes={}
for token,coin,mint in [
    ('SOL','solana','So11111111111111111111111111111111111111112'),
    ('JUP','jupiter-exchange-solana','JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN')]:
    routes[f'/api/{token}/price']=f'https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd&include_24hr_change=true&include_last_updated_at=true'
    routes[f'/api/{token}/pools']=f'https://api.geckoterminal.com/api/v2/networks/solana/tokens/{mint}/pools'
locks={k:threading.Lock() for k in routes}
cache={}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        k=self.path
        if k in ('/', '/index.html'):
            data=Path(__file__).with_name('index.html').read_bytes().replace(b'<script>',b'<script>window.localBridge=true;')
            mime='text/html; charset=utf-8'
        elif k in routes:
            mime='application/json'
            with locks[k]:
                ts,data=cache.get(k,(0,None))
                if not data or time.time()-ts>=90:
                    try:
                        with urlopen(routes[k],timeout=12) as res:
                            data=res.read()
                        json.loads(data)
                        cache[k]=(time.time(),data)
                    except Exception as exc:
                        print(exc,flush=True)
                        return self.send_error(exc.code if isinstance(exc,HTTPError) else 502)
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type',mime)
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(data)
if __name__=='__main__':
    print('Open http://127.0.0.1:8765',flush=True)
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
