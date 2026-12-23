"""
Strategy v3 - "Bharat Small-Cap Movers" clone (reverse-engineered from InvestingPro ProPicks Oct/Nov/Dec-2026)
Run on the 1st of every month with fresh data. Usage:  python3 strategy_v3.py [previous_holdings.txt]
Portfolio = 20 stocks, equal weight:  14 MOMENTUM + 2 DEEP VALUE + 2 BANKS + 2 InvITs
"""
import sys, pandas as pd
r = lambda s, asc=True: s.rank(pct=True, ascending=asc).fillna(0.5)
prev = set(open(sys.argv[1]).read().split()) if len(sys.argv) > 1 else set()

# ---------- 1. MOMENTUM SLEEVE (14) ----------
m = pd.read_csv("dec_universe.csv").set_index("sym")
m = m[(m.fin == 0)]                                   # banks/NBFC/InvIT go to other sleeves
gate = ((m.mcap.between(5500, 21500)) & (m.r6m > 0) & (m.dist52 <= 25) &   # ENTRY GATE
        (m.pe > 0) & (m.pe <= 60) & (m.roce >= 10) & (m.cfo_pat > 0))
m = m[gate].copy()
m["fcf_yield"] = m.fcf / m.mcap
m["S_mom"] = r(m.r6m)
m["S_val"] = r(m.pe, asc=False)
m["S_qual"] = (r(m.roce) + r(m.cfo_pat.clip(upper=200))) / 2
m["S_fcf"] = r(m.fcf_yield)
m["score"] = (0.35*m.S_mom + 0.30*m.S_val + 0.20*m.S_qual + 0.15*m.S_fcf) * 100
m = m.sort_values("score", ascending=False); m["rank"] = range(1, len(m)+1)
# hold buffer: an existing holding stays while rank <= 25; new names need rank <= 14
held = [s for s in m.index if s in prev and m.loc[s, "rank"] <= 25]
new = [s for s in m.index if s not in held][: max(0, 14 - len(held))]
mom = m.loc[held + new].sort_values("rank")

# ---------- 2. DEEP VALUE SLEEVE (2) ----------
v = pd.read_csv("value_universe.csv").set_index("sym")
v = v[~v.index.isin(mom.index)]
v = v[(v.holdco == 0) & (v.ev_ebitda < 6) & (v.roce > 10) & (v.de < 1.5) & (v.divy >= 1.5)]
v["score"] = ((r(v.ev_ebitda, False) + r(v.pb, False) + r(v.divy)) / 3 * 100)
val = v.sort_values("score", ascending=False).head(2)

# ---------- 3. DEFENSIVE SLEEVE (2 banks + 2 InvITs) ----------
d = pd.read_csv("defensive_universe.csv").set_index("sym")
b = d[(d.kind == "bank") & (d.r6m > 10) & (d.dist52 <= 15)].copy()
b["score"] = (r(b.r6m) + r(b.pe, False)) / 2 * 100
banks = b.sort_values("score", ascending=False).head(2)
i = d[(d.kind == "invit") & (d.r6m > 0) & (d.dist52 <= 10) & (d.divy > 0)].copy()
invits = i.sort_values("divy", ascending=False).head(2)

# ---------- OUTPUT ----------
pd.set_option("display.width", 200)
print(f"Momentum gate passed: {gate.sum()} stocks\n")
print("== MOMENTUM (14) ==");  print(mom[["rank","score","pe","r6m","dist52","roce","cfo_pat","fcf_yield"]].round(2).to_string())
print("\n== DEEP VALUE (2) =="); print(val[["score","pe","ev_ebitda","pb","divy","roce"]].round(2).to_string())
print("\n== BANKS (2) ==");      print(banks[["score","pe","r6m","dist52"]].round(1).to_string())
print("\n== InvITs (2) ==");     print(invits[["divy","r6m","dist52"]].round(1).to_string())
final = list(mom.index) + list(val.index) + list(banks.index) + list(invits.index)
print(f"\nFINAL PORTFOLIO ({len(final)} stocks, {100/len(final):.1f}% each):", ", ".join(final))
if prev:
    print("SELL:", ", ".join(sorted(prev - set(final))) or "-")
    print("BUY :", ", ".join(sorted(set(final) - prev)) or "-")
open("holdings_current.txt", "w").write("\n".join(final))
pro = {"DIACABS","AARTIPHARM","AKUMS","ALIVUS","APLLTD","ASKAUTOLTD","DCBBANK","ENGINERSIN","GPPL","INDUSINVIT",
       "KRBL","METROPOLIS","NAZARA","PARAS","PGINVIT","PVRINOX","RIIT","TMB","THOMASCOOK","UNIMECH"}
print(f"\nOverlap with InvestingPro Dec-2026 list: {len(pro & set(final))}/20 ->", ", ".join(sorted(pro & set(final))))
