from fractions import Fraction as F
import json,sys
sys.set_int_max_str_digits(0)
load=lambda p:json.load(open(p))
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
D=load('grid1188.json');O=load('grid1185.json');E=load('search1187.json');H0=load('fixture1141.json');G=D['G'];L=10**166
assert G==10**184 and O["G"]==10**178 and E['L']==L and E['Q']==10**109
m,e,C=[D[k] for k in ('m','e','cols')];assert len(m)==len(e)==15 and len(C)==12 and all(len(c)==15 for c in C)
assert all(abs(m[i]-10**6*O["m"][i])+sum(abs(c[i]-10**6*oc[i]) for c,oc in zip(C,O['cols']))+e[i]<=10**6*O["e"][i] for i in range(15))
K,H,aj,am,dj,r,u=[F(H0[k]) for k in ('K','H','aj','am','dj','r0','u')]
A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13
U=C+[[e[i] if i==j else 0 for i in range(15)] for j in range(15)];a=[-x*K/L**2 for x in A];b=[x*H/L for x in B]
S=U+[[x/2 for x in a],[x/2 for x in b]];piv=[5,0,3,15,16,4,1,19,20,28,22,23,2,25,26]
# Solve transpose of pivot matrix times n = e_11.
R=[[F(x) for x in S[j]]+[F(i==11)] for i,j in enumerate(piv)]
for j in range(15):
 k=next(i for i in range(j,15) if R[i][j]);R[j],R[k]=R[k],R[j];s=R[j][j];R[j]=[x/s for x in R[j]]
 for i in range(15):
  if i!=j:
   s=R[i][j];R[i]=[x-s*y for x,y in zip(R[i],R[j])]
n=[row[-1] for row in R];assert all(dot(n,S[j])==int(i==11) for i,j in enumerate(piv));assert dot(n,A) or dot(n,B)
support=sum(abs(dot(n,c)) for c in S);assert support>0
ratios=[]
for q,p,h in E['records']:
 v=[x*(F(p,q)-r)+y*(F(h,q)-u)-z-aa/2-bb/2 for x,y,z,aa,bb in zip(A,B,m,a,b)]
 ratio=abs(dot(n,v))/support;assert ratio>3;ratios.append(ratio)
assert len(ratios)==28
print('one exact direction: 28/28 PASS; minimum ratio',float(min(ratios)),'index',ratios.index(min(ratios)))

# Wider list coverage is checked separately by coverage1188.py.
wide=load('search1187_3e109.json')['records']; x,y=dot(n,A),dot(n,B); offset=x*r+y*u+dot(n,m)+dot(n,a)/2+dot(n,b)/2
rr=[abs(x*F(p,q)+y*F(h,q)-offset)/support for q,p,h in wide]
left=[i for i,v in enumerate(rr) if v<=1];assert len(wide)==1052 and not left and min(rr)>F(133,100);print('wider list',len(wide),'excluded',len(wide)-len(left),'remaining',len(left),'minimum ratio',float(min(rr)))
json.dump(dict(normal=list(map(str,n)),support=str(support),ratios=list(map(str,ratios)),wide_count=len(wide),wide_survivor_indices=left,wide_min=str(min(rr))),open('compact1188.json','w'))
