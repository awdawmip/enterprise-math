from run import *
from itertools import combinations_with_replacement,product
from collections import Counter
import time
pp=tuple(map(int,sys.argv[1].split(','))); np=tuple(map(int,sys.argv[4].split(',')))
lo,hi=map(int,sys.argv[2:4])
ps=list(feasible(pp,(CAP-169*sum(pp)+len(pp))//13)); ns=list(feasible(np,(CAP-169*sum(np)+len(np))//13))
assert count_dp(pp,(CAP-169*sum(pp)+len(pp))//13)[1]==len(ps) and count_dp(np,(CAP-169*sum(np)+len(np))//13)[1]==len(ns)
sl=ns[lo:hi]; common=0; reps=0
for n in sl:
 for a,m in Counter(pp).items():
  pass
 total_no=1; total_rep=1
 for a,m in Counter(pp).items():
  S={t for k,t in n if k==a};total_no*=comb(12-len(S)+m-1,m);total_rep*=comb(12-len(S-{1})+m-1,m)
 common+=len(ps)-total_no;reps+=total_rep
t0=time.monotonic(); lines=subprocess.check_output([str(root/'exact_fiber_shard'),str(params),str(lo),str(hi),*map(str,pp),'--',*map(str,np)],text=True).splitlines(); elapsed=time.monotonic()-t0
assert lines[-1].startswith('R ');a,b,search,cf,nodes,leaves,nrep=map(int,lines[-1].split()[1:]);assert (a,b,search,cf,nrep)==(len(ps),len(sl),len(ps)*len(sl),common,reps) and len(lines)==leaves+1

def verify(pos,neg,z):
 u0=[sum(z[j]*Urows[j][t] for j in range(N)) for t in range(N)];assert all(x%B==0 for x in u0);u=[x//B for x in u0]
 cp=sum(P*(P*q+r)-1 for q,r in pos);cn=sum(P*(P*q+r)-1 for q,r in neg)
 if max(cp,cn)>CAP:return None
 norm=sum((w*x)**2 for w,x in zip(W,u));radius=(CAP-cp)**2+(CAP-cn)**2
 if norm>radius:return None
 residues=[(sum(x*h for x,h in zip(u,H[k-1]))-sum(pow(P*q+r,-k,P**k) for q,r in neg)+sum(pow(P*q+r,-k,P**k) for q,r in pos))%(P**k) for k in range(1,7)];assert residues==[0]*6
 c=[(sum(C[a][j] for a in neg)-sum(C[a][j] for a in pos))%B for j in range(N)];assert all((a-b)%B==0 for a,b in zip(z,c))
 masses=[cp+sum(w*max(0,x) for w,x in zip(W,u)),cn+sum(w*max(0,-x) for w,x in zip(W,u))]
 return dict(pos=pos,neg=neg,z=z,u=u,residues=residues,norm_sq=norm,radius_sq=radius,masses=masses,budget_valid=max(masses)<=CAP)
ws=[];seen=set();rw=[]
for line in lines[:-1]:
 assert line.startswith('W ');v=list(map(int,line.split()[1:])); pos=tuple(zip(pp,v[:len(pp)]));neg=tuple(zip(np,v[len(pp):len(pp)+len(np)]));z=v[len(pp)+len(np):];assert len(z)==N and neg in sl
 w=verify(pos,neg,z);assert w is not None
 p,n=Counter(pos),Counter(neg);j=p&n;assert all(t==1 for a,t in j);pd=p-j;nd=n-j;k=0
 orders=sorted(Counter({a:m for (a,t),m in j.items()}).items())
 for assignment in product(*(combinations_with_replacement(range(1,13),m) for a,m in orders)):
  common_atoms=Counter((a,t) for (a,m),ts in zip(orders,assignment) for t in ts); newp=tuple(sorted((pd+common_atoms).elements()));newn=tuple(sorted((nd+common_atoms).elements()));w2=verify(newp,newn,z)
  if w2 is None:continue
  key=(newp,newn,tuple(z));assert key not in seen;seen.add(key);ws.append(w2);k+=1
 assert k>=1;rw.append(dict(pos=pos,neg=neg,u=w['u'],fiber_size=k))
row=dict(schema='T6_P13_Q13_BRC_SHARD_AUTHOR_EXACT_V1',frozen_science='d84bd940cfb093cdc60e569f15cad58772a51dca',p=P,valuation=1,q=13,split=[sum(pp),sum(np)],budget=CAP,pos_pattern=pp,neg_pattern=np,negative_roster_count=len(ns),negative_roster_range=[lo,hi],search_domain=search,common_feasible=common,representative_search=reps,nodes=nodes,representative_leaves=leaves,leaves=len(ws),valid=sum(w['budget_valid'] for w in ws),witnesses=ws,rep_witness=rw,gs_min_sq=str(dmin),coset_denominator=B,initializer_source_blob='cc284a4ebb9e3ba7dddfbcb0abbae8e227aaf46f',initializer_prefix_sha256=hashlib.sha256((root/'run.py').read_bytes()).hexdigest(),kernel_blob='89e0f5aea7f6efcfd79dc32f29b84fa510f5d95e',kernel_seconds=round(elapsed,3),status='AUTHOR_EXACT_EXECUTED / UNREVIEWED / NOT_ADMITTED')
path=root/f'split58_neg{"_".join(map(str,np))}_pos{"_".join(map(str,pp))}_shard_{lo}_{hi}.json';path.write_text(json.dumps(row,separators=(',',':'))+'\n');print(path, {k:v for k,v in row.items() if k not in ['witnesses','rep_witness']},flush=True)
