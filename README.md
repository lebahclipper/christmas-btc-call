# Christmas Day Bitcoin Call

[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/lebahclipper/christmas-btc-call/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/lebahclipper/christmas-btc-call/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

A short, reasoned Bitcoin outlook for the [make.fun bounty](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e): **"Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast"**.

## The call

**$52,000 on Christmas Day 2026**, range $44,000–$58,000, confidence 55%.

Bitcoin trades at $47,144 on 7 Dec, up 6.8% in 24 hours after a washout: $59,552 on 1 Dec to $43,042 on 6 Dec, down 28% in five days. US spot ETFs are still bleeding — $1.4B out so far in December, $7.1B over 30 days — though the 10-day outflow streak broke on 2 Dec with a $190M inflow, and cumulative inflows since launch still stand at $49.5B. The Fed is priced for a 25bp hike on 9 Dec, a headwind. Capitulation plus a bounce off $43k argues for partial recovery, not a V back to $60k. The call is wrong if BTC closes below $43,042 or ETF outflows top $1B in a day again.

## How it works

`main.py` writes the analysis to `/output/entry.txt` (634 characters, inside the 1–800 gate). The text is baked into the program as a constant: the grader runs it in a sandbox with no network, so nothing is fetched at run time. Every figure was checked against public sources on 7 Dec 2026 (CoinGecko for prices, Farside/TFTC for US spot ETF flows, futures pricing for the 9 Dec FOMC decision) before the program was written. Two runs produce byte-identical output.

```sh
python3 main.py
# writes /output/entry.txt (634 characters)
```

## Files

- `main.py` — the entrypoint (Python 3.13, stdlib only, deterministic)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet claim file
