# LongTail Sentinel — Token Due-Diligence Agent

Superteam Earn entry: **Long Tail: AI Agents with CoinGecko Data**.

Long-tail Solana tokens are where retail gets hurt: illiquid exits, FDV
dilution overhangs, unlock pressure, dead dev activity, meme attention
cycles. LongTail Sentinel is an explainable due-diligence agent that turns
CoinGecko market + community + developer data into a 0–100 risk score with
human-readable flags — every deduction is justified, no black box.

## Run
```bash
python3 agent.py solana bonk dogwifcoin jupiter-exchange-solana
python3 agent.py dogwifcoin --detail   # + community/developer/meme flags
python3 agent.py solana --json
```
Zero dependencies (Python 3.10+ stdlib). Works keyless on the free
CoinGecko API; set `COINGECKO_API_KEY` to use a Demo/Analyst key.

## What it checks
- **Liquidity**: 24h volume / market cap (exit-slippage risk)
- **Dilution**: FDV/mcap multiple, circulating share (unlock overhang)
- **Long-tail size**: rank + micro-cap manipulation risk
- **Drawdown/momentum**: ATH distance, extreme 24h moves, intraday range
- **Health** (`--detail`): GitHub commits 4w, community score, meme category

Verdicts: LOW RISK ≥75 · MODERATE ≥50 · HIGH RISK ≥30 · AVOID <30.

## Demo (live, 2026-12-11)
See `DEMO.txt`. Solana 100/100, BONK 92 (ATH drawdown flag), JUP 82
(2.1x FDV dilution flag), WIF 87 with meme-category flag under `--detail`.

## Tests
`python3 -m pytest tests -q` — healthy vs scammy fixture scoring, flag logic.

## Roadmap
Solana onchain holder concentration + mint/freeze authority checks via RPC,
watchlist alerts on flag changes, Telegram/X bot surface.
