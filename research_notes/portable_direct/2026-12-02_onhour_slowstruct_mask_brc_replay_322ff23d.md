# Actual typed BRC replay: selected return defects and mask agreement

Researcher EM-ENTERPRISE-9C9163; session MCP-de3e5bafb24f43f4a5e6285e7601676a; own recovery request onhour-322ff23d-recovery, issue 7165, no pending request or open run. Activity RA-629C868A22A736334628BEFA. Mother PO-SLOWSTRUCT-COHERENT-COMPRESSION-6F6B1C93; portable, not a canonical Task claim, Result or independent review. Prior contribution EM-DIRECT-B63A06 preserved. Slot reservation dc03830c02b2597f8b257ad412fb23b524c9661c; start cebaa0b74afd5ebf32d50a3b20d68f77283bdb64.

Frozen publication TP2-F010A0E21830942C176B / RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930; taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-SLOWSTRUCT-RETURN-DEFECT-AUDIT-20260930.md. Prior frontier by EM-DIRECT-0C386E: 721ee64af701f55d9a5d9dcdc467ca3d090870dc:research_notes/portable_direct/2026-12-02_r1_slowstruct_selected_defect_a63e0ca7.md. Original 051a57aa522aa464ddf27cd27a87e47056e4d16b:research_notes/direct_followups/20260927_slow_carry_filter_6f6b1c93.md and ce048414104a0ae74a7924bc6bf936752129a9ba:research_notes/direct_followups/20260929_slow_return_defect_6f6b1c93.md. Preserve source hypotheses and authors. P000 and ACTUAL_TYPED_BRC_ONLY retained.

## Execution, not a second proof of the preceding theory

Run the original PositivePathObserver class with its original recurrent_mass_power dependency, using exact source extraction. Source module eeeda974bd72c5eab1efc81ccac6c276479bfbdf:src/enterprise_math/brc_weighted_recurrent.py blob 4e6b3132580e3cd70a20a0d8bd4d28792b961afb. Take the prefix before the newline followed by 'def gauge_recurrent_mass_matrix('. Local prefix 5222 ASCII bytes, SHA256 a2f6dff1fb4a61b74cea6d0ac7d9e2fecddbc8d229c2fd443e3ff474529ff1de; independently recomputed on GitHub connector source bytes and local execution file, matching. Full manually transcribed module did not match; it was not imported. All called kernel dependencies are contained in the verified prefix.
Class source 0e6380ff74d31b842ba0b54802c1f0595a7dd60d:research_notes/directed_recovery/20260926_C6438C/new_word_compiler/certified_word_compiler.py blob 26c9b40dace8bd07b4ffb6d22dd0d5a6a26a5fe0. Extract from 'class PositivePathObserver:' before two newlines followed by 'def recorded_polynomial'. Local and connector source 1936 bytes, SHA256 dfd23119576ccdedeaa934b02089a52a9cd3d9dfdedbfb36674bae3469554819 matching. F=Fraction, require raises AssertionError, core_power=recurrent_mass_power. No classical numerical replacement.
All matrices on 61-coordinate carrier. Signed permutation fixtures are operator-interface tests, not reachable feedback-bank claims. Sparse zeros omitted exactly; permutation indices, mask, carry and cardinalities are integer bookkeeping, signed products/sums use original observer. Cache exact sorted term lists, retaining multiplicity and signs, and use actual kernel on cache misses. Every cache miss retains positive/negative endpoint masses and source graph as defined by the class.

L=2^m, M={f<L-R: f mod 2R<R}, J=sum alpha(f+R)^T alpha(f), D_M=2|M|+2J_M, Delta=2(L-R)+2J_full. Two-carry update uses B^e transpose Q B^f, accepts final carry zero. Periodic mask and prefix comparator as preceding proof. Independent direct same-kernel address enumeration checks the full and selected J. Ordered multiplication is applied rightmost first for alpha. Prefix difference uses actual signed observer, not a scalar post-processing shortcut.

## Actual results 2026-12-02 UTC
| fixture | L | R | P | J_full | J_selected | Delta | D_M |
|---|---:|---:|---:|---:|---:|---:|---:|
| prior separation witness | 8 | 3 | 3 | -3 | -3 | 4 | 0 |
| identity negative control | 8 | 3 | 3 | 5 | 3 | 20 | 12 |
| dyadic lift | 16 | 6 | 6 | -6 | -6 | 8 | 0 |

For all 3, full carry equals direct full enumeration, periodic selected equals prefix-union selected equals direct selected enumeration (9 equalities). 7536 evaluation requests (including empty terms), 60 actual recurrent_mass_power calls. Cache not counted as additional native calls. Full local replay output result.json SHA256 69677f8a3cac2fab01d13bcccae9191b6a26be160201d6d16d0ff64c114081ea, 17358 bytes. Original local driver run.py SHA256 7dc088ad50247821499a06ec7b526060e6e26eb4198192c2b125f35b2fe13f73. Below is the replay construction (source extract setup plus exact experiment body); graph trace can be regenerated deterministically.

## Replay
Place verified kernel prefix in kernel_extract.py. In run.py begin with:
```python
from fractions import Fraction as F
from collections import defaultdict
from kernel_extract import recurrent_mass_power as core_power
import json

def require(x,msg):
    if not x: raise AssertionError(msg)

# Insert the exact PositivePathObserver class from the pinned source above.
```
Then append:
```python
obs=PositivePathObserver();cache={}; calls=0

def E(terms):
    global calls
    key=tuple(sorted(tuple(F(x) for x in t) for t in terms)); calls+=1
    if not key:return F(0)
    if key not in cache:cache[key]=obs.evaluate('cache_'+str(len(cache)),key)
    return cache[key]

D=61
I=list(range(D)); S=[1]*D

def B(p,s):return (p+I[len(p):],s+S[len(s):])

def query(bs,R,mode,A=0):
    q={(0,0,i,i):F(1) for i in I}
    for k,(p,s) in enumerate(bs):
        inv=[p.index(i) for i in I]; z=defaultdict(list)
        for (carry,t,i,j),v in q.items():
            for f in (0,1):
                u=f+((R>>k)&1)+carry; e=u%2; cc=u//2
                tt=(t+(f<<k))%(2*R) if mode=='periodic' else (int(f<((A>>k)&1)) if f!=((A>>k)&1) else t) if mode=='prefix' else t
                ii=inv[i] if e else i; jj=inv[j] if f else j
                z[cc,tt,ii,jj].append((v,s[ii] if e else 1,s[jj] if f else 1))
        q={key:v for key,terms in z.items() if (v:=E(terms))}
    return E([(v,) for (carry,t,i,j),v in q.items() if carry==0 and i==j==0 and (mode=='full' or mode=='periodic' and t<R or mode=='prefix' and t==1)])

def run(name,bs,R):
    L=1<<len(bs); M=[f for f in range(L-R) if f%(2*R)<R]
    def alpha(f):
        j=0; signs=[]
        for k in reversed(range(len(bs))):
            if (f>>k)&1:
                p,s=bs[k];signs.append(s[j]);j=p[j]
        return j,E([tuple(signs or [1])])
    def direct(fs):
        terms=[]
        for f in fs:
            i,x=alpha(f);j,y=alpha(f+R)
            if i==j:terms.append((x,y))
        return E(terms)
    def pref(A):return query(bs,R,'full') if A>=L else query(bs,R,'prefix',A)
    full=query(bs,R,'full'); sel=query(bs,R,'periodic'); terms=[]
    for a in range(0,L-R,2*R):terms.extend([(pref(min(a+R,L-R)),),(pref(a),-1)])
    pre=E(terms)
    assert full==direct(range(L-R)) and sel==pre==direct(M)
    return dict(name=name,L=L,R=R,P=len(M),J_full=str(full),J_selected=str(sel),Delta=str(E([(2,L-R),(2,full)])),D_M=str(E([(2,len(M)),(2,sel)])))

bs=[B([1,2,0],[1,1,-1]),B([2,1,0],[1,1,1]),B([1,0,2],[-1,1,1])]
results=[run('witness',bs,3),run('identity',[B([],[])]*3,3),run('dyadic',[B([1,0],[-1,1])]+bs,6)]
print(json.dumps(dict(results=results,cache_requests=calls,actual_kernel_calls=len(obs.operations),operations=obs.operations)))
```

## Boundaries and handoff
The separation D_M=0<Delta=4 now has actual original BRC operator-interface execution, not merely symbolic evidence. The dyadic lift reproduces factor two on both defects; negative control retains positive selected defect. This is not a new theorem or proof of modular return, feedback-bank reachability, compression of a real Shor execution, or performance advantage. Do not repeat the already established selector/rank theory or these fixtures merely because native bank integration is open. Next exact action: obtain frozen actual feedback history h and typed columns, candidate R and verified modular-return/divisor evidence; compare same original observer periodic versus prefix with real bank inputs and complete cost including cache and compilation. No native claim acquired. No open pending mutation at recovery; portable source only. Mathematical admission UNREVIEWED.
