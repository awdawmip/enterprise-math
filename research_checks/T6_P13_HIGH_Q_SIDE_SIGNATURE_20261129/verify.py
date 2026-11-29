from pathlib import Path
from hashlib import sha256
import json
P,CAP=13,2331
lines=Path('output.txt').read_text().splitlines()
result=[]
for j,q in enumerate((13,12)):
    fields=lines[2*j].split(); assert fields[:2]==['Q',str(q)]
    observed=dict(zip(fields[2::2],map(int,fields[3::2])))
    hist={int(a):int(b) for a,b in (x.split(':') for x in lines[2*j+1].split()[1:])}
    rem=CAP-169*q
    # Coefficient of prod_b (1-X^floor(b/13)Y^(13*(b mod 13)-1))^-1.
    dp=[[0]*(rem+1) for _ in range(q+1)]; dp[0][0]=1
    for b in range(1,180):
        if b%P==0: continue
        i,w=divmod(b,P);w=P*w-1
        if i>q or w>rem: continue
        for s in range(i,q+1):
            for m in range(w,rem+1):dp[s][m]+=dp[s-i][m-w]
    expected={169*q+m:n for m,n in enumerate(dp[q]) if n}
    assert hist==expected
    assert sum(hist.values())==observed['states']
    assert observed['pairs']==observed['equal_count']==observed['unequal']==0
    result.append(dict(q_side=q,observations=observed,mass_histogram=hist,coefficient_check='exact_equal'))
assert result[0]['observations']['keys13']==result[0]['observations']['states']
assert result[1]['observations']['keys13']==result[0]['observations']['keys13']
out=dict(schema='T6_P13_HIGH_Q_SIDE_SIGNATURE_AUTHOR_EXACT_V1',frozen_science='d84bd940cfb093cdc60e569f15cad58772a51dca',p=P,budget=CAP,valuation=1,total_q_exclusions=[25,26],side_atoms='a=13*b,1<=b<=179,13 does not divide b; mass a-1',signature='sum b^-k mod 13^k, k=1..6',results=result,source_sha256=sha256(Path('high_q.cpp').read_bytes()).hexdigest(),output_sha256=sha256(Path('output.txt').read_bytes()).hexdigest(),status='AUTHOR_EXACT_EXECUTED / UNREVIEWED / NOT_ADMITTED')
Path('certificate.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('verified exact mass histograms',[(a['q_side'],a['observations']['states']) for a in result]);print(out['source_sha256'],out['output_sha256'])
