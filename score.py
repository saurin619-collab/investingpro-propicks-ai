# ProPicks-style multi-factor score (midcap). Data: DalalOS, EOD 1 Dec 2026.
import pandas as pd
rows = [
# sym, pe, roe, roce, de, icov, pf, rev_g, ni_g, r6m, r1y
("INDHOTEL",59.1,.175,.261,.009,14.4,7,.164,.103,.387,.226),
("LODHA",29.2,.187,.190,.411,8.8,6,.208,.240,.406,.127),
("PERSISTENT",54.6,.229,.308,0,23.2,4,.236,.332,.150,-.018),
("MCX",56.6,.643,.839,0,2900,6,1.009,1.378,.386,None),
("LUPIN",18.9,.238,.273,.229,16.6,7,.239,.620,-.043,.034),
("COFORGE",40.6,.144,.157,.253,10.1,8,.349,.864,.370,.094),
("DIXON",46.2,.312,.397,.114,19.5,7,.275,.334,.146,-.087),
("KALYANKJIL",45.4,.267,.404,.027,5.7,7,.427,.891,.994,.389),
("APARINDS",42.7,.206,.315,.104,4.6,5,.230,.190,.098,.623),
("APLAPOLLO",33.8,.253,.313,.160,12.0,8,.116,.589,-.103,-.085),
("IPCALAB",31.4,.174,.227,.072,32.6,8,.087,.508,.150,.221),
("AJANTPHARM",33.0,.275,.359,.022,132,4,.186,.147,.147,.303),
("HINDCOPPER",27.3,.409,.539,0,239,9,.466,.975,-.240,.224),
("ENDURANCE",36.1,.151,.178,.188,19.8,4,.261,.138,-.030,-.030),
("KEI",34.0,.158,.214,.040,21.1,6,.214,.319,-.286,-.086),
("GODFRYPHLP",23.3,.210,.234,.006,114.8,6,.335,.423,-.177,-.340),
("CRISIL",32.1,.274,.372,0,47.6,None,.296,.459,.021,-.126),
]
c=["sym","pe","roe","roce","de","icov","pf","rev_g","ni_g","r6m","r1y"]
d=pd.DataFrame(rows,columns=c).set_index("sym")
p=lambda s,asc=True: s.rank(pct=True,ascending=asc).fillna(0.5)
d["Quality"]=(p(d.roe)+p(d.roce)+p(d.pf))/3
d["Growth"]=(p(d.rev_g)+p(d.ni_g))/2
d["Value"]=p(d.pe,asc=False)
d["Momentum"]=(2*p(d.r6m)+p(d.r1y))/3
d["Safety"]=(p(d.de,asc=False)+p(d.icov))/2
W={"Quality":.25,"Growth":.25,"Value":.20,"Momentum":.20,"Safety":.10}
d["Score"]=sum(d[k]*w for k,w in W.items())*100
d["Pass_momentum"]=d.r6m.fillna(0)>0
out=d.sort_values("Score",ascending=False)[["Score","Quality","Growth","Value","Momentum","Safety","pe","roce","r6m","Pass_momentum"]].round(2)
print(out.to_string())
