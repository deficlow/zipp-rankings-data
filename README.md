# Zipp top-100 monthly changes

What changed in the crypto top 100 by market cap, one file per month and
per data provider. Published by [Zipp](https://zippfeed.com)
(zippfeed.com), a crypto news publication built by
[HyperGPT](https://www.hypergpt.ai/).

Each file is the data behind one monthly report on the site:

| Month | Report | CoinGecko | CoinMarketCap |
|---|---|---|---|
| 2026-11 | [November 2026](https://zippfeed.com/rankings/2026-11) | [csv](data/2026-11/coingecko.csv) | [csv](data/2026-11/coinmarketcap.csv) |
| 2026-10 | [October 2026](https://zippfeed.com/rankings/2026-10) | [csv](data/2026-10/coingecko.csv) | [csv](data/2026-10/coinmarketcap.csv) |
| 2026-09 | [September 2026](https://zippfeed.com/rankings/2026-09) | [csv](data/2026-09/coingecko.csv) | [csv](data/2026-09/coinmarketcap.csv) |
| 2026-08 | [August 2026](https://zippfeed.com/rankings/2026-08) | [csv](data/2026-08/coingecko.csv) | [csv](data/2026-08/coinmarketcap.csv) |
| 2026-07 | [July 2026](https://zippfeed.com/rankings/2026-07) | [csv](data/2026-07/coingecko.csv) | [csv](data/2026-07/coinmarketcap.csv) |
| 2026-06 | [June 2026](https://zippfeed.com/rankings/2026-06) | [csv](data/2026-06/coingecko.csv) | [csv](data/2026-06/coinmarketcap.csv) |

New months are added by a scheduled job on the 2nd of each month, once
the month is finished. A file is never rewritten after it is added. The
table above is updated by hand; the `data/` folder is always current.

## Columns

| Column | Meaning |
|---|---|
| `month` | `YYYY-MM` |
| `provider` | `coingecko` or `coinmarketcap` |
| `ticker`, `name` | The token |
| `status` | `stayed` (in the top 100 at both ends of the month), `entered`, or `exited` |
| `rank_start`, `rank_end` | Rank on the first and last snapshot of the month; empty when the token was outside the top 100 |
| `rank_change` | Places gained (positive) or lost (negative); empty for `entered` and `exited` |
| `price_start_usd`, `price_end_usd` | Price on the first and last snapshot; empty for `entered` and `exited` |
| `price_change_pct` | Price change over the month, in percent |
| `market_cap_end_usd` | Market cap on the last snapshot |

One row per token that was in the top 100 at the start or the end of
the month, so a file has a little over 100 rows.

## How the data is made

Zipp stores one top-100 snapshot per day from each provider. The monthly
file compares the first and the last snapshot of the month. Nothing is
estimated or written by a model. The method and the full report,
including the overlap between the two providers' lists, are on each
report page.

## Other ways to get it

- Report pages: `https://zippfeed.com/rankings/YYYY-MM`
- JSON: `https://zippfeed.com/api/v1/news/rankings/monthly/YYYY-MM`
- CSV: `https://zippfeed.com/api/v1/news/rankings/monthly/YYYY-MM/csv?provider=coingecko`
- Live top 100 and daily ranking stories: <https://zippfeed.com/news/rankings>
- MCP server for AI assistants: <https://github.com/deficlow/zipp-mcp>

## Use

Free to quote and chart with a link to the report page of the month you
use. Rank data comes from CoinGecko and CoinMarketCap daily snapshots.
The code in `scripts/` is MIT licensed.

To refresh a local copy:

```bash
python scripts/update.py
```
