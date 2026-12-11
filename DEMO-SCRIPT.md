# Demo Video Script — LongTail Sentinel (≤3 menit)

Rekam layar terminal + browser GitHub repo. Bahasa Inggris sederhana / voiceover.

## 0:00–0:20 Hook
"This is LongTail Sentinel, an AI-style due-diligence agent for long-tail Solana tokens, powered by CoinGecko data. Most long-tail tokens look fine until you check liquidity, dilution, and drawdown. Sentinel scores that in seconds."

Tampilkan: repo GitHub zzstwn/coingecko-agent

## 0:20–1:10 Demo utama
Jalankan:
```
export COINGECKO_API_KEY=your_key
python3 agent.py solana bonk jupiter-exchange-solana dogwifcoin
```
Narasi: "Solana scores 100. BONK 92 but flagged minus 97 percent below ATH. Jupiter 82, dilution overhang FDV 2.1x market cap. Every flag is explainable — no black box."

## 1:10–1:50 Detail mode
```
python3 agent.py bonk --detail
```
Narasi: "Detail mode pulls CoinGecko coin data: developer activity, community, categories — meme tokens get flagged explicitly."

## 1:50–2:30 JSON / integrasi
```
python3 agent.py solana --json
```
Narasi: "JSON output makes it composable: plug it into a trading bot, a Telegram alert, or a portfolio dashboard. Zero dependencies, Python standard library only."

## 2:30–3:00 Penutup
"Built during Long Tail hackathon. CoinGecko API is core: markets and coin detail endpoints. Solana is the focus ecosystem. Data by CoinGecko, not financial advice. Repo link in submission."

## Checklist sebelum upload
- [ ] Sembunyikan API key di layar (export pakai placeholder / blur)
- [ ] Video public / anyone-with-link (YouTube/Loom/X)
- [ ] Judul: LongTail Sentinel — CoinGecko Long Tail AI Agents
