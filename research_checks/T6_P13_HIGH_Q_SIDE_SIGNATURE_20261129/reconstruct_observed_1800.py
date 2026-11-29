from pathlib import Path
import hashlib,json,numpy as np
C=2331
A=[(b//13,13*(b%13)-1) for b in range(4,180) if b%13]
def suffix(Q):
    R=C-169*Q
    D=np.zeros((len(A)+1,Q+1,R+1),dtype=np.int64);D[-1,0,0]=1
    for i in range(len(A)-1,-1,-1):
        q,w=A[i];d=D[i];d[:]=D[i+1]
        if q:
            for j in range(q,Q+1):d[j,w:]+=d[j-q,:-w]
        else:
            for j in range(w):d[:,j::w]=np.cumsum(d[:,j::w],axis=1)
    return D
D=suffix(10);d=D[0,10].copy();assert int(d.sum())==186722182;del D
lh='LEFT_HIST'+''.join(f' {1690+i}:{int(n)}' for i,n in enumerate(d) if n)
D=suffix(8);Q=8;R=C-169*Q;assert int(D[0,Q].sum())==1615733203
for record in json.loads(Path('observed_1800.json').read_text()):
    lo,hi=record['scope'];rh=np.zeros(C+1,dtype=np.int64)
    def rec(i,q,r,rank):
        a=D[i,q,:r+1];n=int(a.sum())
        if not n or rank>=hi or rank+n<=lo:return
        if lo<=rank and rank+n<=hi:
            rh[C-r:C+1]+=a;return
        if q==0:
            if lo<=rank<hi:rh[C-r]+=1
            rank+=1
        for j in range(i,len(A)):
            v,w=A[j]
            if v>q:break
            if w>r:continue
            k=int(D[j,q-v,:r-w+1].sum())
            if k and rank+k>lo and rank<hi:rec(j,q-v,r-w,rank)
            rank+=k
            if rank>=hi:break
    rec(0,Q,R,0);assert int(rh.sum())==hi-lo
    rhline='RIGHT_HIST'+''.join(f' {i}:{int(n)}' for i,n in enumerate(rh) if n)
    data=('\n'.join([record['rank_line'],record['right_line'],rhline,record['left_line'],lh,record['terminal']])+'\n').encode()
    assert hashlib.sha256(data).hexdigest()==record['stdout_sha256']
    p=Path(record['filename']);assert not p.exists() or p.read_bytes()==data
    p.write_bytes(data);print(record['filename'],len(data),record['stdout_sha256'],'MATCH')
