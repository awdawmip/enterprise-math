from run import *
from concurrent.futures import ThreadPoolExecutor
pss=[(1,1,1,1),(1,1,2),(1,3),(2,2),(4,)]
data=[((1,1,7),936,[752544,655920,115776,73008,11232],[1294664,1167744,213564,134898,21671]),((1,2,6),1728,[1782144,1283184,229824,115776,20736],[3064680,2284098,423950,213299,39617]),((1,3,5),1728,[1782144,1389312,212268,134784,20736],[3063548,2471183,391432,248315,39701]),((1,4,4),936,[965328,752544,124488,73008,9648],[1660311,1338237,229506,134162,18314]),((2,2,5),936,[1277640,752544,134784,54660,11232],[2196381,1340393,248563,101084,21552]),((2,3,4),1728,[2358720,1493856,229824,115776,19152],[4048288,2655950,424011,213614,36728]),((3,3,3),364,[496860,340704,42120,28392,4368],[852998,605698,77799,52377,8319]),((1,1,1,6),4368,[2808576,2700864,505440,340704,52416],[4775556,4749361,921071,619454,98983])]
src=(root/'advance58.py').read_text();exec(src[src.index('def verify('):src.index('ws=[];')])
assert hashlib.sha256(params.read_bytes()).hexdigest()=='1722b634a0918b7011fcfad6c6e0ef2585e91693e8103e0494a96edd3d2b19b4'
def one(item):
 pp,np,hi,ec,en=item
 ps=list(feasible(pp,(CAP-169*sum(pp)+len(pp))//13));ns=list(feasible(np,(CAP-169*sum(np)+len(np))//13));assert len(ns)==hi
 common=reps=0
 for n in ns:
  no=rep=1
  for a,m in Counter(pp).items():
   S={t for k,t in n if k==a};no*=comb(12-len(S)+m-1,m);rep*=comb(12-len(S-{1})+m-1,m)
  common+=len(ps)-no;reps+=rep
 lines=subprocess.check_output([str(root/'exact_fiber_shard'),str(params),'0',str(hi),*map(str,pp),'--',*map(str,np)],text=True).splitlines()
 a,b,domain,cf,nodes,leaves,nrep=map(int,lines[-1].split()[1:]);assert (a,b,domain,cf,nrep)==(len(ps),hi,len(ps)*hi,common,reps);assert (nodes,nrep)==(en,ec),(pp,np,nodes,nrep,en,ec)
 ws=[]
 for line in lines[:-1]:
  v=list(map(int,line.split()[1:]));pos=tuple(zip(pp,v[:len(pp)]));neg=tuple(zip(np,v[len(pp):len(pp)+len(np)]));z=v[len(pp)+len(np):];w=verify(pos,neg,z);assert w is not None
  assert not (Counter(pos)&Counter(neg)) # unique witness has no common atom, hence trivial fiber
  assert w['u']==[14,-5,-8,-6,-5,11,2,3,6,-5,-2,0] and w['masses']==[3119,3801] and w['norm_sq']==2158688 and w['radius_sq']==2257940
  assert not w['budget_valid'];ws.append(w)
 expected=int(pp==(1,1,1,1) and np==(1,1,7));assert leaves==len(ws)==expected
 return dict(pp=pp,np=np,range=[0,hi],domain=domain,common=cf,calls=nrep,nodes=nodes,representative_leaves=leaves,leaves=len(ws),valid=0,witnesses=ws)
items=[(pp,np,hi,cs[i],ns[i]) for np,hi,cs,ns in data for i,pp in enumerate(pss)]
with ThreadPoolExecutor(max_workers=4) as e: rows=list(e.map(one,items))
totals={k:sum(r[k] for r in rows) for k in ['domain','common','calls','nodes','representative_leaves','leaves','valid']};assert totals['calls']==24273036
out={'scope':'new targeted exact computation; not original driver recovery or runtime authentication','frozen_science':'d84bd940cfb093cdc60e569f15cad58772a51dca','rows':rows,'totals':totals,'hashes':{f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in ['run.py','advance58.py','exact_fiber_shard.cpp','params.txt','recheck.py','exact_fiber_shard']}}
(root/'recheck.json').write_text(json.dumps(out,indent=2)+'\n');print(totals)
