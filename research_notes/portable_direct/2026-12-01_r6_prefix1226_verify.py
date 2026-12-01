"""Exact replay of PREFIX-1226 using frozen PREFIX-1223 archive and published 1225 scripts.
Place quotient1225.py and regrid1225.py from the cited Source commits in that directory.
Run regrid1225.py once, then run this verifier. No LP, LLL or new moments.
"""
from quotient1225 import *
import advance1209 as M
from math import ceil,floor,lcm,gcd
from itertools import product
D=json.load(open('grid1225.json'));assert sha256(Path('grid1225.json').read_bytes()).hexdigest()=='b8ede1f80f71e91547d23ca0b5b30ff0ffc1a794c42f1e78e93b704371733a4d'
ns,cs=setup(D);assert len(ns)==91
J=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H0=[F(J[k]) for k in ('r0','u','aj','am','dj','K','H')]
G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)]
L=10**182;A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;a=[-x*K/L**2 for x in A];b=[x*H0/L for x in B]
piv=[1,0,14,15,16,4,3,2,20,21,22,5,24,25,26];I=inv([U[j] for j in piv]);assert all(dot(row,U[j])==int(i==k) for i,row in enumerate(I) for k,j in enumerate(piv))
V=[[123017355130520266786024912937936995237927753384753791575678441144427993,-159291361162877005766870072372875307738598990648083404057130947371779186,33207199149077180742532981999043954105944127371854343541618855113378989],[-92466500897948664601427866164113716701781597122899285261272613682490646,119290035292843540974846053820593556224181020946511904725325117508473361,-24864747951187542287606389916741330274871127189531229976860489235995945],[92289080784734781027139446804752214614889620580238517383324902576918703,-119104938766082257714209555322245618543776021494027947991620414617120574,24826508919724872035596953445698244430197613201576614652807701683099536]]
W=inv(list(zip(*V)));assert all(x.denominator==1 for row in W for x in row);W=[list(map(int,row)) for row in W];assert all(dot(v,w)==int(i==j) for i,v in enumerate(V) for j,w in enumerate(zip(*W)))
ws=[[0,0,0,0,99796830866,0,0,0,0,0,0,0,377702473616,0,0],[0,0,0,0,-165170949054,0,0,0,0,0,443699932689,0,-310380895746,0,0]]
M.Jall=[]
def add(n0):
 for sg in (1,-1):
  n=[sg*x for x in n0];x,y=dot(n,A),dot(n,B);M.Jall.append((x,y,x*r+y*u+dot(n,m)+sum(abs(dot(n,c)) for c in U),max(0,dot(n,a)),max(0,dot(n,b))))
for n in ns:add(n)
for w in ws:add(prim([dot(w,c) for c in zip(*I)]))
assert len(M.Jall)==186
for Q,T,expected,expected_prim in [(10**138,10**28,0,0),(10**139,10**30,80,70),(10**139,0,77,67)]:
 P,J=M.polygon(F(T));assert len(P)>=3
 box=[]
 for c,x,y in V:
  vals=[c+x*p+y*h for p,h in P];box.append((ceil(Q*min(0,*vals)),floor(Q*max(0,*vals))))
 cs=[]
 for x,y,z in J:
  c=(-z,x,y);d=lcm(*(F(t).denominator for t in c));cs.append(tuple(int(d*t) for t in c))
 rows=[]
 for k in product(*(range(l,h+1) for l,h in box)):
  row=tuple(dot(w,k) for w in W)
  if 0<row[0]<=Q and all(dot(c,row)<=0 for c in cs):rows.append(row)
 rows.sort();primitive=[row for row in rows if gcd(*row)==1]
 assert len(rows)==expected and len(primitive)==expected_prim
 if Path('extend1226.json').exists():
  saved=next(x for x in json.load(open('extend1226.json')) if x['Q']==Q and x['T']==T);assert saved['rows']==[list(row) for row in primitive] and saved['box']==[list(x) for x in box]
 print('PASS',len(str(Q))-1,T,box,len(rows),len(primitive),primitive[0][0] if primitive else None,flush=True)
