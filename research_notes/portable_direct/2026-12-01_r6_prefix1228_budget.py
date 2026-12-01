"""Exact signed quotient sensitivity on frozen 70-row cover at t>=10^30."""
from quotient1225 import *
D=json.load(open('grid1225.json'));ns,cuts=setup(D)
J=json.load(open('fixture1141.json'));r,u=F(J['r0']),F(J['u']);T=10**30
rows=json.load(open('extend1226.json'))[1]['rows'];cert=json.load(open('compact1227.json'));assert len(rows)==len(cert)==70 and len(ns)==91
sets={'anchors':[0,1],'row2':[2],'radial':list(range(2,15)),'radial3':list(range(3,15)),'all':list(range(15)),'anchors_row2':[0,1,2],'radial4':list(range(4,15)),'row3':[3],'radial23':[2,3],'all_except3':[i for i in range(15) if i!=3]}
results={s:[] for s in sets}
for idx,((q,p,h),c) in enumerate(zip(rows,cert)):
 if len(c)!=12:continue
 x=F(p,q)-r;y=F(h,q)-u
 for name,S in sets.items():
  best=None
  for i,(na,nb,nm,aa,bb,es) in enumerate(cuts):
   val=na*x+nb*y-nm;pay=sum(es[j] for j in S);rest=sum(es)-pay
   if not pay:continue
   for sg in (-1,1):
    ratio=(sg*val-rest-F(max(0,sg*aa))/T**2-F(max(0,sg*bb))/T)/pay
    if best is None or ratio>best[0]:best=(ratio,i,sg)
  results[name].append([idx,str(best[0]),best[1],best[2]])
for name,ls in results.items():
 a=[F(x[1]) for x in ls];print(name,'min',float(min(a)),'max',float(max(a)),'minimum denominator',float(a[0]),'positive',sum(x>0 for x in a),'at half',sum(x>F(1,2) for x in a),flush=True)
json.dump(results,open('budget1228.json','w'))
