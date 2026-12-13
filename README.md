# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rengorengoku-a11y/makefun-btc-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rengorengoku-a11y/makefun-btc-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

A single exact Bitcoin USD call for next Friday — **Friday 18 December 2026** — with one concrete market reason, written by `main.py` to `/output/entry.txt`.

## The line

> $50,180 Fri Dec 18 (58% above $49,500): from $47,770 Dec 13, dealer hedging toward $52,000 max pain on $2.33B Dec 18 open interest pulls BTC up.

## Evidence anchor

- **Probability + dated measurable threshold:** 58% chance BTC closes above $49,500 on Fri Dec 18, 2026, with the point call at exactly $50,180.
- **Dated baseline:** BTC $47,770 on 2026-12-13 — Finnhub BTC/USDT snapshot of 47,769.56 USDT at 01:20 UTC on 2026-12-13, rounded to the nearest ten dollars (https://finnhub.io/?q=%22BTC%22). The Dec 12, 2026 close in the same series was 48,167.27 USDT.
- **Named mechanism:** dealer (market-maker) hedging toward the $52,000 max-pain strike of the Fri 18 Dec 2026 weekly options expiry. That expiry carried $2.33B of open interest across Deribit, OKX, Bybit and Binance as of Dec 13, 2026, 00:33 UTC, with max pain at $52,000, +8.9% above the $47,732 index (https://www.alertachart.com/max-pain/btc). As spot rises toward expiry, hedging flows from short-dated call positioning pull price toward the strike where the most contracts expire worthless; the call stops short of $52,000 because max pain is a magnet, not a settlement guarantee, and the Dec 9, 2026 Federal Reserve rate hike to 4.00–4.25% still caps risk appetite.

## Requirement mapping

| Requirement | Where it is satisfied |
| --- | --- |
| Program at repo root (`main.py` or `main.ts`) | `main.py` |
| Writes `/output/entry.txt` | `main.py:main()` writes `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`) |
| Gate: UTF-8 text, 1–160 characters, not only whitespace | `ENTRY` is 144 characters; `main()` asserts non-empty, length ≤ 160, and UTF-8 round-trip before writing |
| One exact Bitcoin USD number for next Friday | $50,180 for Fri Dec 18, 2026, first token of the line |
| Single concrete reason (flows / liquidity / positioning / dated catalyst) | Positioning: dealer hedging toward the $52,000 Dec 18 max-pain strike on $2.33B open interest |
| Checkable, not a range or direction | 58% probability of closing above the $49,500 threshold on Dec 18, 2026 |
| Signal over hype, plain English | One sentence, no promised gains, no adjectives doing the work |
| Deterministic, no network or dependencies | Pure standard-library Python; same bytes every run |
| Payout wallet pinned | `.makefun/owner.json` carries the owner's wallet |
| License | MIT, see `LICENSE` |

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```
