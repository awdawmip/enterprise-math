"""Exact nullspace support cuts on frozen PREFIX-1224 cover; no numerical LP."""
import sys,json,math
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from hashlib import sha256
sys.set_int_max_str_digits(0)
from class1223 import inv,dot

def prim(v):
 d=math.lcm(*(F(x).denominator for x in v));w=[int(x*d) for x in v];g=math.gcd(*w)
 if not g:return None
 w=[x//g for x in w];return tuple(w if next(x for x in w if x)>0 else [-x for x in w])
def cross(x,y):return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
def setup(D):
 G=D['G'];m,e,C=[D[k] for k in ('m','e','cols')];N=inv([c[:12] for c in C]);P=[prim([-sum(C[j][k]*N[j][i] for j in range(12)) for i in range(12)]+[F(int(k==j)) for j in range(12,15)]) for k in range(12,15)];assert all(dot(n,c)==0 for n in P for c in C)
 ns=set()
 for x,y in combinations(zip(*P),2):
  z=cross(x,y);n=prim([sum(z[j]*P[j][k] for j in range(3)) for k in range(15)])
  if n:ns.add(n)
 ns=sorted(ns);assert all(dot(n,c)==0 for n in ns for c in C)
 J=json.load(open('fixture1141.json'));r,u,aj,am,dj,K,H0=[F(J[k]) for k in ('r0','u','aj','am','dj','K','H')];L=10**182;A=[-G*aj,-G*dj]+[0]*13;B=[0,G*am]+[0]*13;a=[-x*K/L**2 for x in A];b=[x*H0/L for x in B]
 return ns,[(dot(n,A),dot(n,B),dot(n,m),dot(n,a),dot(n,b),[abs(x)*y for x,y in zip(n,e)]) for n in ns]
def main():
 assert sha256(Path('grid1222.json').read_bytes()).hexdigest()=='fd5521a8ba21e1c60b78958241fbfcea8d3e7da01c0e7b57b801b5d1ffd2103e'
 assert sha256(Path('class1224.json').read_bytes()).hexdigest()=='68a65f48c7fc86bb7b06fe5c3d83bfd962e6c1c0927c1a62510b9d2f567f3e07'
 D=json.load(open('grid1222.json'));ns,cs=setup(D);print('nullspace facets',len(ns),flush=True)
 J=json.load(open('fixture1141.json'));r,u=F(J['r0']),F(J['u']);T=10**28
 rows=[x['row'] for x in json.load(open('class1224.json')) if x['kind']=='feasible'];assert len(rows)==341
 groups=[(0,1),(2,),tuple(range(2,15)),tuple(range(15)),(0,1,2),tuple(range(3,15))]
 vals=[]
 for q,p,h in rows:
  v=[]
  for x,y,m,a,b,w in cs:
   z=x*(F(p,q)-r)+y*(F(h,q)-u)-m
   z=max(s*z-F(max(0,s*a),T**2)-F(max(0,s*b),T) for s in (-1,1)); v.append(z)
  best=[]
  for S in groups:
   rr=[((z-sum(w[i] for i in range(15) if i not in S))/sum(w[i] for i in S),k) for k,(z,(*_,w)) in enumerate(zip(v,cs)) if sum(w[i] for i in S)>0]
   best.append(max(rr))
  vals.append(best)
 print('q0 threshold',[(S,float(x),k) for S,(x,k) in zip(groups,vals[0])],flush=True)
 for i,S in enumerate(groups):
  a=[x[i][0] for x in vals];print('group',S,'min',float(min(a)),'max',float(max(a)), 'positive',sum(x>0 for x in a),'half',sum(x>F(1,2) for x in a),'tenth',sum(x>F(1,10) for x in a),'hundredth',sum(x>F(1,100) for x in a),flush=True)
 json.dump({'T':T,'groups':groups,'normals':ns,'rows':rows,'thresholds':[[[str(x),k] for x,k in row] for row in vals]},open('quotient1225.json','w'))
if __name__=='__main__':main()
