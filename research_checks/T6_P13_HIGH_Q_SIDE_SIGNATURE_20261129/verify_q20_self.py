from pathlib import Path
from bisect import bisect_left
from itertools import combinations,combinations_with_replacement
p=Path(__file__).parent
# Exhaustive small cyclic-window test with repeated coordinates and wrap.
for L in range(3,13):
    for W in range(0,(L-1)//2+1):
        for n in range(6):
            for a in combinations_with_replacement(range(L),n):
                got=[]
                for i,x in enumerate(a):
                    for j in range(i+1,n):
                        if a[j]-x>W: break
                        got.append((i,j))
                    if x<=W:
                        got.extend((i,j) for j in range(bisect_left(a,L+x-W,i+1),n))
                exp=[(i,j) for i,j in combinations(range(n),2) if min(a[j]-a[i],L-(a[j]-a[i]))<=W]
                assert sorted(got)==exp
print('cyclic-window exhaustive small-modulus test passed')
q=10; cap=2331-169*q
d=[[0]*(cap+1) for _ in range(q+1)];d[0][0]=1
for b in range(4,180):
    i,t=divmod(b,13)
    if not t:continue
    w=13*t-1
    for j in range(i,q+1):
        for m in range(w,cap+1):d[j][m]+=d[j-i][m-w]
hist={169*q+m:n for m,n in enumerate(d[q]) if n}
lines=(p/'q20_10.txt').read_text().splitlines()
actual={int(a):int(b) for a,b in (x.split(':') for x in lines[1].split()[1:])}
assert hist==actual and sum(hist.values())==186722182
assert lines[2]=='SELF Q 10 distinct_base_pairs 6678603130 cyclic_window_pairs 26734199 budget_hits 0 full_matches 0'
print('Q10 base',sum(hist.values()),'mass coefficients',len(hist),'exact match')
