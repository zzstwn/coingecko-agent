# LongTail Sentinel — Token Due-Diligence Agent

Superteam Earn entry: **Long Tail: AI Agents with CoinGecko Data**
(built during the hackathon build window, December 2026).

Long-tail Solana tokens are where retail gets hurt: illiquid exits, FDV
dilution overhangs, unlock pressure, dead dev activity, meme attention
cycles. LongTail Sentinel is an explainable due-diligence agent that turns
CoinGecko market + community + developer data into a 0–100 risk score with
human-readable flags — every deduction is justified, no black box.

![Risk scores](screenshots/01-risk-scores.png)
![Detail flags](screenshots/02-detail-flags.png)
![JSON output](screenshots/03-json-output.png)

## Setup

Requirements: Python 3.10+ (standard library only, zero dependencies).

```bash
git clone https://github.com/zzstwn/coingecko-agent.git
cd coingecko-agent

# Optional: use a CoinGecko Demo/Analyst key for higher rate limits.
# The agent also works keyless on the free public API.
cp .env.example .env        # then fill in COINGECKO_API_KEY, or:
export COINGECKO_API_KEY=your_key_here   # never commit a real key
```

## Run

```bash
python3 agent.py solana bonk dogwifcoin jupiter-exchange-solana
python3 agent.py dogwifcoin --detail   # + community/developer/meme flags
python3 agent.py solana --json         # machine-readable output for agents/bots
```

Coin IDs are CoinGecko IDs (e.g. `solana`, `bonk`, `dogwifcoin`,
`jupiter-exchange-solana`).

## What it checks

- **Liquidity**: 24h volume / market cap (exit-slippage risk)
- **Dilution**: FDV/mcap multiple, circulating share (unlock overhang)
- **Long-tail size**: rank + micro-cap manipulation risk
- **Drawdown/momentum**: ATH distance, extreme 24h moves, intraday range
- **Health** (`--detail`): GitHub commits 4w, community score, meme category

Verdicts: LOW RISK ≥75 · MODERATE ≥50 · HIGH RISK ≥30 · AVOID <30.

## How CoinGecko API is used

CoinGecko data is the core of the product — every score and flag is derived
from it:

- `GET /api/v3/coins/markets?vs_currency=usd&ids=...` — price, market cap,
  24h volume, FDV, circulating/total supply, market-cap rank, ATH change,
  24h price change and high/low. These fields drive the liquidity,
  dilution, size, drawdown and volatility checks.
- `GET /api/v3/coins/{id}` (with `--detail`) — `developer_data`
  (GitHub commit count, 4 weeks), `community_score`, and `categories`
  (meme detection) for the project-health checks.
- Auth: optional `x-cg-demo-api-key` header from `COINGECKO_API_KEY`
  (see `.env.example`); keyless free-tier access works without it.

## How Solana is used

The agent is built for the Solana long tail: it screens Solana-ecosystem
tokens (SOL, BONK, WIF, JUP and any other Solana token listed on CoinGecko)
for the failure modes that specifically hurt Solana retail — thin DEX
liquidity relative to market cap, FDV/unlock overhangs from large
non-circulating allocations, and abandoned meme tokens trading far below
ATH. Scores are comparable across Solana tokens in a single run, and the
`--json` output is designed to plug into Solana trading/alert bots.
Roadmap: Solana RPC checks for holder concentration and mint/freeze
authority, watchlist alerts on flag changes, Telegram/X bot surface.

## Demo (live, 2026-12-11)

See `DEMO.txt` and `screenshots/`. Solana 100/100, BONK 92 (ATH drawdown
flag), WIF 92 / 87 with `--detail` meme flag, JUP 82 (2.1x FDV dilution
flag).

## Tests

```bash
python3 -m pytest tests -q   # or run the 3 test functions in tests/test_agent.py directly
```

Healthy vs scammy fixture scoring and flag logic (3 tests).

## Attribution

Market, community and developer data by
[CoinGecko](https://www.coingecko.com). Data is attributed in the CLI
output footer and in this README. Not financial advice — scores are an
explainable screening heuristic, not a recommendation to buy or sell.
