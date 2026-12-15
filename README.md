# Liquidity Lens

[Open the live app](https://thon-sol-liquidity-lens.dryprogrammer.workers.dev/)

In the recorded 20-pool JUP sample, venues outside Meteora held 21.2% of reserves and handled 54.1% of reported 24-hour volume. Live results will change. The top two bars preserve the original denominators when a venue is excluded. The lower chart shows the mix among remaining venues.

A Solana market brief for researchers checking a price headline. Compare where reserves sit with where trading happened, then remove one venue and measure what remains. Original build for Long Tail, December 15, 2026. AI-assisted.

## Run locally

Clone this repo or download and unzip it, open a terminal in the folder containing server.py and run `python3 server.py` (Windows users can use `py server.py`). Use Python 3.10+ and a recent browser. Open http://127.0.0.1:8765 and wait for the timestamp. Press Ctrl+C to stop. No packages, account, key, wallet or .env configuration needed. The server binds to loopback only and exposes four fixed API routes. The HTML also supports direct browser requests when network policy allows them. Use the server for the verified path.

## How CoinGecko API is used

[CoinGecko](https://www.coingecko.com/) supplies USD price, 24-hour percent change and update time via /api/v3/simple/price for solana and jupiter-exchange-solana. [GeckoTerminal](https://www.geckoterminal.com/) provides the [keyless on-chain API](https://docs.coingecko.com/docs/keyless-public-api) at /api/v2/networks/solana/tokens/{mint}/pools. A successful pool response is required. The hosted app retries a failed price request directly from the browser. If the global price endpoint fails, the app explicitly marks the benchmark unavailable and continues with real on-chain data from CoinGecko’s GeckoTerminal API. Price is a global benchmark. Pool measures describe a Solana sample.

The browser and local server each cache successful requests for 90 seconds. The fetch timestamp is browser receipt time, not block time. Upstream caches and different update schedules can add delay. JUP opens on a labeled archived sample from December 15 while the live request runs. If the network is unavailable, the archived pool rows remain inspectable. The demo was recorded earlier in the day, so the data can differ. No polling. On failure the existing label and values stay visible. On HTTP 429 the browser enforces increasing waits. Use example explicitly loads invented values. Keyless access is for prototypes and subject to [API terms](https://www.coingecko.com/en/api_terms).

## How Solana is used

The app matches the JUP or wrapped SOL mint on either side of each indexed Solana pool. Inspect pool addresses opens a table with Solana Explorer links. It deduplicates pool addresses and skips missing venue IDs, invalid addresses and missing or negative reserve or volume fields. The browser sums reserve_in_usd and volume_usd.h24 separately by DEX ID. Each bar divides by its own total. Removing a DEX recomputes those shares. The headline compares what remains to the original sample.

Only page one is included. A DEX ID can represent one version of a protocol. Reserve totals include both sides, may contain mispriced pairs and cannot establish available liquidity at a particular price. Volume is reported activity. The exclusion is arithmetic, with no simulation of rerouting or price impact.

## Verify the demo

1. Check JUP loads an API snapshot. Compare the reserve leader and volume leader. Open the evidence table and inspect a pool. Switch to SOL to repeat.
2. Use example, then exclude Alpha. The synthetic sample retains 36% of reserves and 83% of daily volume. Restore and copy the brief. Check the fixture label and attribution.
3. With network access disabled, reload. The JUP archive or SOL synthetic example must remain labeled and a request error should appear. Reconnect and fetch again.

## Screenshots from the recorded build

The deployed version adds two fixed-scale bars to the summary.

Price data by [CoinGecko](https://www.coingecko.com/). On-chain data provided by [GeckoTerminal](https://www.geckoterminal.com/). Historical sample recorded December 15, 2026.

![JUP venue comparison](overview.png)
![JUP with the leading reserve venue removed](exclude.png)
