"""Verify new model against complete frozen cover by exact rational supports."""
from quotient1225 import *
D=json.load(open('grid1225.json'));ns,cs=setup(D);J=json.load(open('fixture1141.json'));r,u=F(J['r0']),F(J['u']);T=10**28
parent=json.load(open('class1224.json'));cover=json.load(open('cover1224.json'));assert [x['row'] for x in parent]==cover[0]['rows'] and len(parent)==372 and cover[0]['T']==10**27 and cover[0]['Q']==10**137
# Normals are exact annihilators of all 12 shared generators of the NEW model.
# For each row and sign evaluate normalized strict support separation.
cert=[];cache={};survive=[]
for rec in parent:
 q,p,h=rec['row'];assert 0<q<=10**137 and math.gcd(q,p,h)==1
 best=None
 for k,(x,y,m,a,b,w) in enumerate(cs):
  z=x*(F(p,q)-r)+y*(F(h,q)-u)-m;cost=sum(w);assert cost>0
  for s in (-1,1):
   ca=max(0,s*a);cb=max(0,s*b);d=s*z-cost
   gap=(d-F(ca,T*T)-F(cb,T))/cost
   if best is None or gap>best[0]:best=(gap,k,s,d,ca,cb)
 gap,k,s,d,ca,cb=best
 if d>0:
  hi=T
  while d*hi*hi<=ca+cb*hi:hi*=10
  lo=0
  while hi-lo>1:
   mid=(hi+lo)//2
   if d*mid*mid>ca+cb*mid:hi=mid
   else:lo=mid
  assert d*hi*hi>ca+cb*hi and d*(hi-1)**2<=ca+cb*(hi-1)
  cert.append(dict(row=rec['row'],normal=k,sign=s,T=hi,ratio=str(gap)))
 else:survive.append(rec['row'])
print('PASS',len(cert),'strict permanent exclusions',len(survive),'not excluded',flush=True)
if cert:print('Tmax',max(x['T'] for x in cert),'min ratio at 1e28',float(min(F(x['ratio']) for x in cert)),'directions',len(set(x['normal'] for x in cert)),flush=True)
if survive:print('first remaining',survive[0][0],flush=True)
json.dump(dict(normals=ns,cert=cert,survive=survive,T=T),open('clear1225.json','w'))
