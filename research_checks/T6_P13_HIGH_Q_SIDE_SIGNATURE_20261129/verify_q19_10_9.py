from pathlib import Path
from collections import Counter
import numpy as np,json,hashlib
C=2331; Q=9; R=C-169*Q
atoms=[(b,b//13,13*(b%13)-1) for b in range(4,180) if b%13 and b//13<=Q]
def suffix(q0,cut):
    r0=C-169*q0; aa=[(b,b//13,13*(b%13)-1) for b in range(cut+1,180) if b%13 and b//13<=q0]
    d=np.zeros((len(aa)+1,q0+1,r0+1),dtype=np.int64);d[-1,0,0]=1
    for i in reversed(range(len(aa))):
        _,q,w=aa[i];d[i]=d[i+1]
        if q:
            for k in range(q,q0+1):d[i,k,w:]+=d[i,k-q,:-w]
        else:
            for r in range(w):d[i,:,r::w]=np.cumsum(d[i,:,r::w],axis=1)
    return d
D=suffix(Q,3);cum=D.cumsum(axis=2)
jobs=[];shallow=np.zeros(C+1,dtype=np.int64);sv=0
# Independent sorted multiset traversal; uses exact mass rather than reduced mass output.
def children(i,q,r,p):
    for j in range(i,len(atoms)):
        b,z,w=atoms[j]
        if z>q:break
        if w>r or (q>z and r-w<12):continue
        yield j,q-z,r-w,p+(b,)
def walk(job,depth):
    global sv
    i,q,r,p=job
    if depth==0:jobs.append(job);return
    sv+=1
    if q==0:shallow[C-r]+=1
    for j in children(*job):walk(j,depth-1)
walk((0,Q,R,()),3);assert len(jobs)==53925
work=[];refine=np.zeros(C+1,dtype=np.int64);rv=0
# Partition the entire depth-three frontier for this new split.
def split(job):
    global rv
    i,q,r,p=job;n=int(cum[i,q,r]);
    if n<=2000000:work.append((job,n));return
    rv+=1
    if q==0:refine[C-r]+=1
    for j in children(*job):split(j)
for j in jobs:split(j)
assert len(work)==69656
chunks=[];lo=0;w=0
for i,(_,n) in enumerate(work):
    if i>lo and w+n>50000000:chunks.append((lo,i,w));lo=i;w=0
    w+=n
chunks.append((lo,len(work),w));assert len(chunks)==15

def expected(roots):
    h=np.zeros(C+1,dtype=np.int64);v=0
    for i,q,r,p in roots:
        h[C-r:]+=D[i,q,:r+1]
        v+=int(cum[i,q,r])
        if q and r>=12:v+=int(cum[i,:q,r-12].sum())
    return h,v

def parse_hist(line):
    d=np.zeros(C+1,dtype=np.int64)
    for x in line.split()[1:]:k,v=map(int,x.split(':'));d[k]=v
    return d

def parse_stat(line):
    a=line.split();return a[0],int(a[1]),int(a[2]),{k:int(v) for k,v in zip(a[3::2],a[4::2])}
fields=['base','visits','quotient_pairs','window_pairs','budget_hits','full_matches'];tot=Counter();hist=np.zeros(C+1,dtype=np.int64);seen=set();regular=[];weighted=[]
D10=suffix(10,3); cum10=D10.cumsum(axis=2); A10=[(b,b//13,13*(b%13)-1) for b in range(4,180) if b%13 and b//13<=10];R10=C-169*10
build=np.zeros(C+1,dtype=np.int64);build[169*10:]=D10[0,10];assert build.sum()==186722182
# Independent exact-mass suffix DP integrates the rank interval, without enumerating leaves.
def range_hist(i,q,r,lo,hi,h):
    n=int(cum10[i,q,r]);assert 0<=lo<=hi<=n
    if lo==hi:return
    if lo==0 and hi==n:
        h[C-r:]+=D10[i,q,:r+1];return
    if q==0:
        if lo==0:h[C-r]+=1
        if hi==1:return
        lo=max(0,lo-1);hi-=1
    for j in range(i,len(A10)):
        _,z,w=A10[j]
        if z>q:break
        if w>r:continue
        n=int(cum10[j,q-z,r-w])
        if lo>=n:lo-=n;hi-=n;continue
        t=min(hi,n);range_hist(j,q-z,r-w,lo,t,h);lo=0;hi-=t
        if hi==0:return
    assert hi==0
bh=np.zeros(C+1,dtype=np.int64);build_seen=[];build_obs=[]
for file in ['build0_4.txt','build4_10.txt']:
    ls=Path(file).read_text().splitlines()
    for k,l in enumerate(ls):
        if not l.startswith('BUILD_SHARD '):continue
        _,sh,lo,hi,_,n,_,vis=l.split();sh,lo,hi,n,vis=map(int,(sh,lo,hi,n,vis));assert lo==sh*20000000 and hi==min(lo+20000000,186722182) and n==hi-lo
        h=np.zeros(C+1,dtype=np.int64);range_hist(0,10,R10,lo,hi,h);actual=parse_hist(ls[k+1]);assert np.array_equal(h,actual)
        bh+=actual;build_seen.append(sh);build_obs.append([sh,lo,hi,n,vis]);assert Path(f'run_{sh}.bin').stat().st_size==16*n
assert build_seen==list(range(10)) and np.array_equal(bh,build);assert Path('table.bin').stat().st_size==16*int(build.sum());assert Path('merge.txt').read_text()=='MERGED 186722182\n'

for file in ['search0_2.txt','search2_8.txt','search7_11.txt','search11_15.txt']:
    lines=Path(file).read_text().splitlines();assert not any(l.startswith('MATCH ') for l in lines)
    assert lines[0]=='TABLE_LOADED 186722182'
    if True:
        plans=[tuple(map(int,l.split()[1:])) for l in lines if l.startswith('PLAN ')];assert plans==[(i,*ch) for i,ch in enumerate(chunks)]
    for k,l in enumerate(lines):
        if not l.startswith(('SHALLOW ','REFINE_PREFIX ','CHUNK ','WEIGHTED_CHUNK ')):continue
        kind,a,b,z=parse_stat(l);actual=parse_hist(lines[k+1]);
        if kind=='SHALLOW':h,v=shallow,sv
        elif kind=='REFINE_PREFIX':h,v=refine,rv
        elif kind=='CHUNK':
            h,v=expected(jobs[a:b]);regular.append((a,b))
        else:
            assert b==a+1;lo,hi,n=chunks[a];h,v=expected(j for j,_ in work[lo:hi]);assert n==h.sum();weighted.append(a)
        assert np.array_equal(actual,h),(file,kind,a,b)
        assert z['base']==int(h.sum()) and z['visits']==v,(file,kind,a,b,z['visits'],v)
        assert z['budget_hits']==z['full_matches']==0
        key=(kind,a,b)
        if key not in seen:tot.update(z);hist+=actual;seen.add(key)
        else:assert kind in ('SHALLOW','REFINE_PREFIX')
assert not regular;assert sorted(weighted)==list(range(15))
full=np.zeros(C+1,dtype=np.int64);full[169*Q:]=D[0,Q];assert np.array_equal(hist,full)
# Reconstruct all three free multiplicity fibers, compare independent direct DP.
restored=full.copy()
for w in (12,25,38):
    for m in range(169*Q+w,C+1):restored[m]+=restored[m-w]
direct=suffix(Q,0);assert np.array_equal(restored[169*Q:],direct[0,Q]);
result={'scope':{'p':13,'v':1,'budget':C,'split':[10,9]},'depth3_jobs':len(jobs),'ordinary_chunks':len(regular),'weighted_chunks':len(weighted),'weighted_subroots':len(work),'shallow_visits':sv,'refine_visits':rv,'total':dict(tot),'base_mass_coefficients':int(np.count_nonzero(hist)),'full_mass_coefficients':int(np.count_nonzero(restored)),'full_side9':int(restored.sum()),'base_side10':int(build.sum()),'full_side10':int(suffix(10,0)[0,10].sum()),'observed_base_side9':int(hist.sum()),'build_shards':build_obs,'build_mass_coefficients':int(np.count_nonzero(build)),'base_hist':{str(i):int(v) for i,v in enumerate(hist) if v},'sha256':{f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in ['high_q.cpp','q19_10_9_sharded.cpp','build0_4.txt','build4_10.txt','merge.txt','search0_2.txt','search2_8.txt','search7_11.txt','search11_15.txt','table.sha256','verify_q19_10_9.py']}}
Path('q19_10_9_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('base_hist','sha256')},indent=2))
