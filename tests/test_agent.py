import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from agent import analyze

HEALTHY = {"id":"solana","symbol":"sol","name":"Solana","current_price":58,"market_cap":3.4e10,
 "total_volume":2.5e9,"fully_diluted_valuation":3.7e10,"circulating_supply":5.9e8,
 "total_supply":6.3e8,"market_cap_rank":7,"ath_change_percentage":-80,
 "price_change_percentage_24h":-4.6,"high_24h":61,"low_24h":57.5}
SCAMMY = {"id":"x","symbol":"x","name":"X","current_price":0.001,"market_cap":5e5,
 "total_volume":1e3,"fully_diluted_valuation":5e7,"circulating_supply":1e7,
 "total_supply":1e9,"market_cap_rank":None,"ath_change_percentage":-99,
 "price_change_percentage_24h":85,"high_24h":0.002,"low_24h":0.0005}

def test_healthy_scores_high():
    r = analyze(HEALTHY); assert r["score"] >= 75 and r["verdict"] == "LOW RISK"

def test_scammy_scores_low():
    r = analyze(SCAMMY); assert r["score"] < 30 and r["verdict"] == "AVOID"
    levels = [f["level"] for f in r["flags"]]; assert levels.count("CRITICAL") >= 2

def test_meme_and_stale_dev_flags():
    d = {"developer_data":{"commit_count_4_weeks":0},"community_score":5,"categories":["Meme"]}
    r = analyze(HEALTHY, d)
    msgs = " ".join(f["message"] for f in r["flags"])
    assert "Meme" in msgs and "Zero GitHub" in msgs
