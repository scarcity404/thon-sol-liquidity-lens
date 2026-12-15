import html from './index.html';
const routes = new Map()
for(const [symbol,coin,mint] of [['SOL','solana','So11111111111111111111111111111111111111112'],['JUP','jupiter-exchange-solana','JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN']]){
 routes.set('/api/'+symbol+'/price','https://api.coingecko.com/api/v3/simple/price?ids='+coin+'&vs_currencies=usd&include_24hr_change=true&include_last_updated_at=true')
 routes.set('/api/'+symbol+'/pools','https://api.geckoterminal.com/api/v2/networks/solana/tokens/'+mint+'/pools')
}
export default {async fetch(request,env,ctx){
 const path=new URL(request.url).pathname
 if(!['GET','HEAD'].includes(request.method))return new Response(null,{status:405})
 if(path==='/'||path==='/index.html')return new Response(html.replace('<script>','<script>window.localBridge=true;'),{headers:{'content-type':'text/html; charset=utf-8','x-content-type-options':'nosniff'}})
 if(!routes.has(path))return new Response(null,{status:404})
 const key=new Request(new URL(path,request.url)),cache=caches.default
 const hit=await cache.match(key)
 if(hit)return hit
 try{
 const upstream=await fetch(routes.get(path),{headers:{Accept:'application/json'},signal:AbortSignal.timeout(11000)})
 if(!upstream.ok)return new Response(null,{status:upstream.status})
 const out=Response.json(await upstream.json(),{headers:{'cache-control':'public, max-age=90'}})
 ctx.waitUntil(cache.put(key,out.clone()))
 return out
 }catch{return new Response(null,{status:502})}
}}
