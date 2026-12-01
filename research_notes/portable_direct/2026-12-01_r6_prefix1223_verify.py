"""Exact cut-and-chart verification on frozen external auxiliary grid1222.
Run inside the extracted PREFIX-1222-execution-evidence.zip directory.
No LP, LLL or anchor/radial recomputation in the proof kernel.
"""
from advance1218 import *
from itertools import product
assert sha256(Path('grid1222.json').read_bytes()).hexdigest()=='fd5521a8ba21e1c60b78958241fbfcea8d3e7da01c0e7b57b801b5d1ffd2103e'
D=json.load(open('grid1222.json'));G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')]
assert G==10**218 and len(m)==len(e)==15 and len(C)==12 and all(x>0 for x in e)
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
J=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H0=[F(J[k]) for k in ('r0','u','aj','am','dj','K','H')]
L=10**182;A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;a=[-x*K/L**2 for x in A];b=[x*H0/L for x in B]
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];I=inv([U[j] for j in piv]);assert all(dot(row,U[j])==int(i==k) for i,row in enumerate(I) for k,j in enumerate(piv))
# Exact signed supports; integers discovered in the preceding classification.
ws=[{3:-193114909541,10:404007302309,12:-301162118296},{3:-360716608382,9:386556645442,12:-158683817326},{4:-162343833342,10:436105431003,12:-305068322851},{3:-92854481795,4:-84580580645,10:421466257012,12:-303745834383},{3:-189362012276,4:-3190351152,10:404726292897,12:-301304632912},{3:-233414806363,8:91655507502,9:309386217985,12:-268253165928},{3:-196417788997,8:7449120714,9:396374869092,12:-298530526431}]
ns=sorted(set(ns+[primitive(c) for c in I]+[primitive([dot([w.get(i,0) for i in range(15)],c) for c in zip(*I)]) for w in ws]));M.Jall=[]
for n0 in ns:
 for s in (1,-1):
  n=[s*x for x in n0];x,y=dot(n,A),dot(n,B);M.Jall.append((x,y,x*r+y*u+dot(n,m)+sum(abs(dot(n,c)) for c in U),max(0,dot(n,a)),max(0,dot(n,b))))
assert len(M.Jall)==516
# Unimodular change of coordinates, proposed by exact 3-dimensional LLL.
V=[[-44953419332417358889133603585255953515106272449935452705667562826325,49532875431540104475516637885674479295292960312472606018641673250901,-10258451515645298877174204958919698276585422701671599280209248451538],[1312910932978983676715085085645069347853762747897886236092422806364770,-1696035103024362047973376372691410718985097192653073341248331356663017,353538296616321933662038429121291587422416785218621728109522641453498],[-1265563949530780456557836427080291667170207928308976850511796097805088,1633467252627944786232291681610976002913631843574667044859825881761299,-340485070500765691285603875369778940713003659664879055761263952092217]]
W=inv(list(zip(*V)));assert all(F(x).denominator==1 for row in W for x in row);W=[list(map(int,row)) for row in W]
assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
results=[]
for Q,T,expected in [(10**134,10**21,0),(10**135,245402349701990443620037,0),(10**136,10**25,1),(10**136,16968412713719525416538493,0),(10**136,0,0)]:
 P,J=M.polygon(F(T));assert len(P)>=3
 active=[(x,y,z) for x,y,z in J if any(x*p+y*h==z for p,h in P)]
 assert all(any(x*aa[0]+y*aa[1]==z==x*bb[0]+y*bb[1] for x,y,z in active) for aa,bb in zip(P,P[1:]+P[:1]))
 box=[]
 for c,x,y in V:
  vals=[c+x*p+y*h for p,h in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
 # Every integer triple is uniquely W*k. Exhaust the whole bounding box.
 cs=[]
 for x,y,z in J:
  c=(-z,x,y);d=M.lcm(*(F(t).denominator for t in c));cs.append(tuple(int(d*t) for t in c))
 fast=[]
 for x,y,z in active:
  c=(-z,x,y);d=M.lcm(*(F(t).denominator for t in c));fast.append(tuple(int(d*t) for t in c))
 rows=[];visited=0
 for k in product(*(range(l,h+1) for l,h in box)):
  visited+=1;row=tuple(dot(w,k) for w in W)
  if 0<row[0]<=Q and all(dot(c,row)<=0 for c in fast):
   assert all(dot(c,row)<=0 for c in cs);rows.append(row)
 rows.sort();assert len(rows)==len(set(rows))==expected
 axes=sorted(range(3),key=lambda i:box[i][1]-box[i][0]);other,b1=M.enum(P,active,V,W,Q,axes[0]);third,b2=M.enum(P,active,V,W,Q,axes[1]);assert rows==other==third and b1==b2==box
 print('PASS',len(str(Q))-1,T,'box',box,'visited',visited,'all',len(rows),'primitive',sum(gcd(*z)==1 for z in rows),flush=True)
 results.append(dict(Q=Q,T=T,box=box,visited=visited,rows=rows))
json.dump(results,open('verify1223.json','w'))
