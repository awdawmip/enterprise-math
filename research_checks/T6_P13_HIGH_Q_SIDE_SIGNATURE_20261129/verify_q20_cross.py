from pathlib import Path
p=Path(__file__).parent

def hist(q,cut):
    cap=2331-169*q
    d=[[0]*(cap+1) for _ in range(q+1)];d[0][0]=1
    for b in range(cut+1,180):
        i,t=divmod(b,13)
        if not t:continue
        w=13*t-1
        for j in range(i,q+1):
            for m in range(w,cap+1):d[j][m]+=d[j-i][m-w]
    return {169*q+m:n for m,n in enumerate(d[q]) if n}
for a in [11,12,13]:
    lines=(p/f'q20_{a}.txt').read_text().splitlines()
    for q,prefix in [(a,'BUILD_HIST'),(20-a,'STREAM_HIST')]:
        actual={int(a):int(b) for a,b in (s.split(':') for s in next(x for x in lines if x.startswith(prefix)).split()[1:])}
        base=hist(q,3); full=hist(q,0); assert actual==base
        rec=base.copy()
        for w in (12,25,38):
            for m in range(169*q+w,2332):
                n=rec.get(m-w,0)
                if n:rec[m]=rec.get(m,0)+n
        assert rec==full
        print('Q',q,'base',sum(base.values()),'full',sum(full.values()),'base_coeffs',len(base),'full_coeffs',len(full))
