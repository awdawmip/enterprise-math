"""Joint false-positive budget for the 8 single-return classes. Stdlib."""
import json
import runpy
from bisect import bisect_left
from pathlib import Path

lib=runpy.run_path(str(Path(__file__).with_name('finite.py')))
A,D,S,binomial,parity=(lib[k] for k in ('A','D','S','binomial','parity'))
CAP=2000


def false_positive(a,n,null):
    # Under the candidate the number of misses has probability a/D <= 1/2.
    # The optimistic fractional left threshold from finite.py is necessary.
    alt=binomial(n,a)
    e=n*(n+1)
    target=7*alt[-1]*(S//8)-S*e
    k=bisect_left(alt,(target+S-1)//S)
    t=(target-alt[k-1]*S)//(alt[k]-alt[k-1])
    assert 0<=t<=S
    return (S*null[k-1]+t*(null[k]-null[k-1]))//(null[-1]+e)


def main():
    groups={k:[] for k in range(1,5)}
    for r in range(1,9):
        order=16-r
        bits=4-(r&-r).bit_length()+1
        p=[parity(m,A[order-1]) for m in range(1,16)]
        assert all(2*x==D for m,x in enumerate(p,1) if m.bit_length()!=bits)
        groups[bits].append(min(min(p),D-max(p)))
    vals={k:[] for k in groups}
    for n in range(CAP+1):
        null=binomial(n,D//2)
        for k in groups:
            vals[k].append(sum(false_positive(a,n,null) for a in groups[k]))
    dp={0:(0,[])}
    for k in groups:
        nxt={}
        for n in range(CAP+1):
            c,i=min((v[0]+vals[k][n-t],t) for t,v in dp.items() if t<=n)
            nxt[n]=(c,dp[i][1]+[n-i])
        dp=nxt
    first=min(n for n in dp if 8*dp[n][0]<=S)
    assert first>0 and 8*min(dp[n][0] for n in range(first))>S
    return dict(necessary=first,scale=S,last_excluded=dp[first-1],
                first_not_excluded=dp[first],checked_to=CAP)


if __name__=='__main__':
    print(json.dumps(main(),separators=(',',':')))
