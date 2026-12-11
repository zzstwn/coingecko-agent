#!/usr/bin/env python3
"""LongTail Sentinel — AI-style token due-diligence agent on CoinGecko data.

Built for Superteam Earn "Long Tail: AI Agents with CoinGecko Data".
Analyzes long-tail (esp. Solana ecosystem) tokens and emits an explainable
risk report: liquidity, dilution/unlock, drawdown, volatility, momentum,
community/developer health. Works keyless on the free CoinGecko API;
set COINGECKO_API_KEY to use a Demo/Analyst key for higher limits.
"""
import argparse, json, os, sys, urllib.request, urllib.parse

def fetch(path, params=None):
    key = os.environ.get("COINGECKO_API_KEY")
    base = "https://pro-api.coingecko.com/api/v3" if key else "https://api.coingecko.com/api/v3"
    url = base + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = {"accept": "application/json", "User-Agent": "longtail-sentinel/1.0"}
    if key:
        headers["x-cg-pro-api-key"] = key
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def analyze(m, detail=None):
    """Pure scoring over a markets row (+ optional coin detail). Testable."""
    flags, score = [], 100
    mcap = m.get("market_cap") or 0
    vol = m.get("total_volume") or 0
    fdv = m.get("fully_diluted_valuation") or 0
    circ, total = m.get("circulating_supply"), m.get("total_supply")
    # Liquidity: volume/mcap
    liq = vol / mcap if mcap else 0
    if liq < 0.01: flags.append(("CRITICAL", f"Illiquid: 24h volume is {liq:.2%} of market cap — exit slippage risk")); score -= 30
    elif liq < 0.05: flags.append(("WARN", f"Thin liquidity: volume/mcap {liq:.2%}")); score -= 12
    else: flags.append(("OK", f"Healthy liquidity: volume/mcap {liq:.2%}"))
    # Dilution / unlock overhang
    if fdv and mcap and fdv / mcap > 3:
        flags.append(("CRITICAL", f"Heavy dilution overhang: FDV/mcap {fdv/mcap:.1f}x — most supply not circulating")); score -= 25
    elif fdv and mcap and fdv / mcap > 1.5:
        flags.append(("WARN", f"Dilution overhang: FDV/mcap {fdv/mcap:.1f}x")); score -= 10
    if circ and total and circ / total < 0.3:
        flags.append(("WARN", f"Only {circ/total:.0%} of total supply circulating — unlock pressure ahead")); score -= 10
    # Size / long-tail
    rank = m.get("market_cap_rank")
    if not rank or rank > 500: flags.append(("WARN", f"Deep long-tail: rank {rank or 'unranked'}, mcap ${mcap:,.0f}")); score -= 8
    if mcap and mcap < 1_000_000: flags.append(("CRITICAL", f"Micro-cap ${mcap:,.0f} — manipulation-prone")); score -= 15
    # Drawdown & momentum
    ath_dd = m.get("ath_change_percentage")
    if ath_dd is not None and ath_dd < -90: flags.append(("WARN", f"{ath_dd:.0f}% below ATH — possible dead-cat / abandoned")); score -= 8
    ch24 = m.get("price_change_percentage_24h") or 0
    if abs(ch24) > 30: flags.append(("WARN", f"Extreme 24h move {ch24:+.1f}% — volatility/manipulation check")); score -= 10
    # Intraday range volatility
    hi, lo, px = m.get("high_24h"), m.get("low_24h"), m.get("current_price")
    if hi and lo and px and (hi - lo) / px > 0.4:
        flags.append(("WARN", f"24h range {(hi-lo)/px:.0%} of price — unstable")); score -= 8
    if detail:
        dev = (detail.get("developer_data") or {}).get("commit_count_4_weeks")
        if dev is not None and dev == 0: flags.append(("WARN", "Zero GitHub commits in 4 weeks — dev activity stale")); score -= 10
        comm = detail.get("community_score")
        if comm is not None and comm < 20: flags.append(("WARN", f"Low community score {comm}")); score -= 6
        cats = detail.get("categories") or []
        if any("meme" in (c or "").lower() for c in cats):
            flags.append(("INFO", "Meme category — value is attention-driven, no cashflow anchor")); score -= 5
    score = max(0, min(100, score))
    verdict = "LOW RISK" if score >= 75 else "MODERATE" if score >= 50 else "HIGH RISK" if score >= 30 else "AVOID"
    return {"id": m.get("id"), "symbol": m.get("symbol"), "name": m.get("name"),
            "price_usd": px, "market_cap": mcap, "rank": rank,
            "liquidity_ratio": round(liq, 4), "score": score, "verdict": verdict,
            "flags": [{"level": l, "message": msg} for l, msg in flags]}

def report(ids, detail=False):
    rows = fetch("/coins/markets", {"vs_currency": "usd", "ids": ",".join(ids)})
    out = []
    for m in rows:
        d = fetch(f"/coins/{m['id']}", {"localization": "false", "tickers": "false",
              "market_data": "false", "community_data": "true", "developer_data": "true"}) if detail else None
        out.append(analyze(m, d))
    return sorted(out, key=lambda x: x["score"], reverse=True)

def main():
    ap = argparse.ArgumentParser(description="LongTail Sentinel token due-diligence agent")
    ap.add_argument("ids", nargs="+", help="CoinGecko coin ids, e.g. solana bonk dogwifhat")
    ap.add_argument("--detail", action="store_true", help="also pull community/developer data")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    results = report(a.ids, a.detail)
    if a.json:
        print(json.dumps(results, indent=2)); return
    for r in results:
        print(f"\n=== {r['name']} ({r['symbol'].upper()})  score {r['score']}/100  {r['verdict']} ===")
        print(f"price ${r['price_usd']}  mcap ${r['market_cap']:,.0f}  rank {r['rank']}  liq {r['liquidity_ratio']:.2%}")
        for f in r["flags"]:
            print(f"  [{f['level']}] {f['message']}")
    print("\nData by CoinGecko (https://www.coingecko.com) — not financial advice.")

if __name__ == "__main__":
    main()
