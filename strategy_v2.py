# Strategy v2: reverse-engineered from InvestingPro "Bharat" Dec-2026 picks (20 stocks)
from data import load
d=load(); g=d[d.typ=='g'].copy()
r=lambda s: s.rank(pct=True).fillna(0.5)
W={'mom6m':.35,'value_pe':.30,'piotroski':.20,'fcf':.15}
g['mom6m']=r(g.r6m); g['value_pe']=r(-g.pe); g['piotroski']=r(g.pf); g['fcf']=r(g.fcf)
g['score']=sum(g[k]*w for k,w in W.items())*100
g=g.sort_values('score',ascending=False)
g['rank']=range(1,len(g)+1)
top=g.head(15)
print("v2 top-15 hits:",int(top.pick.sum()),"of 15 company picks  (random expectation ~%.1f)"%(15*15/len(g)))
print("top-25 hits:",int(g.head(25).pick.sum()))
print(g[['score','rank','pick','pe','pf','fcf','r6m']].head(25).round(2).to_string())
print("\nRanks of actual picks:"); print(g[g.pick==1][['rank','score','pe','pf','r6m']].round(2).to_string())
