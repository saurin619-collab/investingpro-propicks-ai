# investingpro-propicks-ai

Reverse-engineering InvestingPro ProPicks AI ("Bharat Mid-Cap Movers") stock picks for Indian small caps, and a monthly-rebalanced clone strategy.

Full strategy write-up (Gujarati): [STRATEGY_v3_GUJARATI.md](STRATEGY_v3_GUJARATI.md)

## Files
| File | What it is |
|---|---|
| `strategy_v3.py` | Final strategy: 14 momentum + 2 deep value + 2 banks + 2 InvITs, entry/exit rules, hold buffer. Run: `python3 strategy_v3.py [previous_holdings.txt]` |
| `dec_universe.csv`, `value_universe.csv`, `defensive_universe.csv` | Input data for Dec-2026 (Stockscan, 2-Dec-2026) |
| `holdings_current.txt` | Latest portfolio written by `strategy_v3.py` |
| `history.py` | Point-in-time check of ProPicks Oct/Nov-2026 lists and their next-month returns vs Nifty Smallcap 250 |
| `data.py`, `strategy_v2.py` | v2: logistic-regression factor inference on the Dec-2026 picks (DalalOS data) |
| `score.py` | v1: first multi-factor midcap screen |

Requires Python 3 with `pandas` (and `scikit-learn` for the v2 analysis).

For education and research only. Not investment advice.
