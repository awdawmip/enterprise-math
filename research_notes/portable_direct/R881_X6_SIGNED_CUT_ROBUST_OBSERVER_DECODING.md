# R881 - Signed-cut robust recovery of joint triple coordinate observers

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED. Informed portable coordinate-observer research; no shared Task or native force/BRC execution. Own session recovery confirms EM-DIRECT-82A007, RA-708BCC309CE076D8BB599B91, no own runs, execution_authorized=false. Prior owner read r3-20261129-r880-running-read SUCCEEDED, empty RUNNING filter as of 2026-11-29T01:20:47.461792Z. New r3-20261129-r881-running-read RUNNING at the last observation before this save; do not infer empty current ownership from admission.

Sources: global canonical entry pair verified at c3ad9aef4f3946bf69450ffb870e7e525fdbdb7f, global P000 V4, ACTIVE worldview, applicable research and portable protocols. Frozen scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json (V5), definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md sections 5-8, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md sections 3,6-8. R880 immutable source 4c1a180a2f6e2d752586c5dc3d226b4ffde879b0:research_notes/portable_direct/R880_TRIAD_RELATIVE_MEDIAN_RESIDUAL_BINARY_LIFT.md (blob e52c5efb3fd629329f68467319486f5faac593da). Reuse its exact range/half-pairwise identity, not the conditional R876 oracle. No repin. The previously missing generated startup is not used as a replacement for the actual frozen definitions.

## 1. Exact signed cut identity and adversarial recovery

Let V be a finite coordinate index set with at least two vertices, T an indexed family of triples of distinct indices, each with positive rational weight w_f. This includes repeated observations as distinct factors. Each target t_f is an integer triple in the same ordered axes as f. For x in Z^V, define Q(x_f,t_f)=range(x_f-t_f), R880's quotient metric on triples modulo common integer translation. F(x)=sum over retained f of w_f Q(x_f,t_f). In X6 the genuine native state is raw signed coordinates relative to the same chosen Cell anchor; the quotient is only the relative coordinate readout, not a force or path state. Erased triples have weight zero. Fix one absolute anchor coordinate if full coordinate recovery is desired. For general V the setup is an auxiliary coordinate assembly.

Partition retained indexed triples into G (good) and B (arbitrary corrupt). Let sigma_f=+w_f on G, -w_f on B, 0 on erasures. For nontrivial cut U, write c(U)=sum of sigma_f over triples meeting both U and its complement, and gamma=min over nonempty proper U of c(U). Then for any integer e, exactly

 sum_f sigma_f range(e_f) = sum_{l=min(e)}^{max(e)-1} c({v:e_v>l}).

Proof: a triple crosses precisely the integer levels strictly below its maximum and at least its minimum. Sum finite signed contributions in either order. Each nontrivial level cut contributes at least gamma, hence the signed sum >= gamma range(e). The inequality is sharp for the indicator of a minimizing cut. No positivity of sigma is assumed.

Let x* be the true raw coordinate. Let eta=sum_{f in G} w_f Q(x*_f,t_f). The triangle inequality gives, for y=x*+e, good factor difference >= w_f Q(y_f,x*_f)-2 w_f Q(x*_f,t_f), while a bad factor difference >= -w_f Q(y_f,x*_f), regardless of corrupt values. Summing proves

 F(y)-F(x*) >= gamma range(e) - 2 eta.

If gamma>0, every epsilon-optimal y (F(y)<=inf F+epsilon) obeys range(y-x*) <= (2 eta+epsilon)/gamma. In the integer model round this bound down. If the anchor is exact, e_a=0, so max |e_i| <= floor((2 eta+epsilon)/gamma). With an anchor error at most delta, add delta to this last bound. Thus an exact anchor plus 2 eta+epsilon<gamma recovers the full integer raw coordinate. The noise is measured in the declared range metric, not native force units. A common diagonal is not recoverable without independent absolute information.

For eta=0, gamma>0 is necessary AND sufficient for uniform unique recovery modulo the diagonal by minimizing F over the unrestricted integer coordinate lattice (or with one exact anchored coordinate). Necessity: pick a minimizing cut U and e=1_U (or e=1_U-1_U(a) times the all-ones vector to preserve the anchor). Set all good targets to x*_f, bad targets to (x*+e)_f. Then F(x*+e)-F(x*)=c(U)<=0. If negative x* is not a minimizer; if zero it cannot be a unique minimizer. This is sharp for this estimator, not a statement about a decoder that is told the support of the corruptions. For finite domains the positive certificate is sufficient; necessity requires the indicated alternative to be in the domain. Keeping the individual triple identities and targets is essential; aggregate residual alone cannot identify the corrupt support.

## 2. Sharp X6 tolerance and pattern-dependent recovery

For all 20 triples of six axes, the number crossing a cut of size s is 20-C(s,3)-C(6-s,3), i.e. 10,16,18 for s=1,2,3 (symmetric under complement). This also follows from R880's gap coefficients. With unit weights, t arbitrary corrupted triples and s erased triples, every signed cut has margin at least 10-2t-s. Thus 2t+s<10 suffices for exact recovery with noiseless good observations. The worst-case threshold is sharp whenever 2t+s>=10 and the budgets are upper bounds: use up to ten triples incident to a single coordinate, assigning enough bad and erased triples to that cut to make its margin nonpositive. In particular any four corruptions are correctable; five can defeat uniform uniqueness. The exact certificate is c(U)>0 for every cut, which can tolerate substantially more than four for particular supports.

Without erasure, at most eight corruptions can satisfy the certificate: every singleton cut crosses ten triples and hence has at most four bad ones. Summing six singleton bad degrees counts each bad triple three times, so 3t<=24. Eight is attainable: choose the four triples {1,6,j}, j=2,3,4,5, together with the four triples wholly inside {2,3,4,5}. Each coordinate occurs in exactly four bad triples; each pair belongs to at least one bad triple (pairs inside the four-set occur twice, and pairs connecting it to 1 or 6 occur once). For singleton cuts c=10-8=2. For a two-vertex cut with bad degrees 4+4, its bad crossing count is 8 minus the pair codegree, <=7; c>=16-14=2. For a three-vertex cut at most eight bad triples cross, c>=18-16=2. Complement symmetry covers all cuts. Thus gamma=2. This example is a certificate for a fixed unknown-to-the-estimator corruption support, not a guarantee against every eight-corruption pattern.

Equivalently, the code consisting of all joint relative coordinate tuples has minimum Hamming distance ten between distinct diagonal classes: for nonconstant e pick any nontrivial level cut, whose crossing triples differ; the singleton indicator attains ten. This yields the same worst-case correction/erasure threshold by the usual triangle argument. The signed-cut theorem additionally characterizes the exact uniform robustness of the metric objective for each fixed pattern and gives a quantitative noisy bound.

## 3. An unrestricted integer decoder not requiring the R876 FPT oracle

For integer targets and positive rational retained weights, use R880: 2F(x)=sum_f w_f sum_{i<j in f} |x_i-x_j-(t_{fi}-t_{fj})|. With one fixed integer anchor per connected component of the pair graph, minimize over real coordinates by a linear program with nonnegative slacks u_{fij} >= +/- (x_i-x_j-(t_{fi}-t_{fj})), and objective sum w_f u_{fij}. The optimum exists: in an anchored connected component any finite objective sublevel bounds all edge differences and hence all coordinates via paths; singleton components are fixed. This rational LP has polynomial input size and can be solved in polynomial bit complexity by standard rational linear programming.

For any real solution x, use one shared theta uniformly distributed on [0,1) and set y_i=floor(x_i+theta). Anchors remain fixed. For each i,j, y_i-y_j lies in the two neighboring integers bracketing x_i-x_j, and E(y_i-y_j)=x_i-x_j because E floor(a+theta)=a. For integer t the function |s-t| is affine on that closed unit interval (no internal integer kink). Hence E |y_i-y_j-t|=|x_i-x_j-t|, and E F(y)=F(x). The at most |V|+1 intervals between fractional breakpoints enumerate all possible rounded vectors, so one has no larger objective. If x is a real optimum, all positive-length rounding intervals attain that optimum, and a rational breakpoint scan yields an exact integer optimizer. This works for arbitrary retained observations, without small K or R876/R877. It is an optimizer for the free-coordinate relative residual objective, not a solver for arbitrary finite nonconvex domains, arbitrary unary costs, exact counts, force incidence, or ordered path provenance. Anchor depth restores the raw coordinate and thereby the frozen native component metric and shortest-path multiplicity formula as symbolic functions; the actual ordered path and time/branch history remain separate data.

## 4. Exact computational checks and provenance

The following standalone JavaScript was executed twice (second run at publication). Enumerate every bitmask of the 20 indexed triples and every nontrivial cut up to complement (31 cuts, select representatives 1..31 using six bits). A mask is classified safe iff every signed margin is positive; this computes the entire finite support classification by the proved criterion, not observed recovery percentages on arbitrary corrupted numerical data. Fixed seed 8812026, 3000 signed/noisy/erased auxiliary cases check coarea, gamma bound and triangle estimate; 45000 exact pair rounding identities use rational coordinates with denominator 8 and all eight equal-probability integer rounding offsets. All tested arithmetic is exact within JS safe integer range. No native dynamics or LP implementation was run. The analytic proof supplies the LP and rounding conclusion; tests check its key scalar identity.

Actual output:
```json
{
  "patterns": 1048576,
  "cut_masks": 31,
  "cut_sizes": [
    10,
    16,
    18
  ],
  "safe": [
    1,
    20,
    190,
    1140,
    4845,
    13992,
    22920,
    13980,
    495,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0
  ],
  "margins": {
    "2": 48510,
    "4": 8307,
    "6": 735,
    "8": 30,
    "10": 1
  },
  "best": 8,
  "example": [
    [
      1,
      2,
      6
    ],
    [
      1,
      3,
      6
    ],
    [
      1,
      4,
      6
    ],
    [
      1,
      5,
      6
    ],
    [
      2,
      3,
      4
    ],
    [
      2,
      3,
      5
    ],
    [
      2,
      4,
      5
    ],
    [
      3,
      4,
      5
    ]
  ],
  "example_mask": 77640,
  "noise_checks": 3000,
  "rounding_checks": 45000
}
```

Reproduce:
```js
function experiment(){
const n=6,T=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)T.push([i,j,k]);
const pc=new Uint8Array(1<<20);for(let m=1;m<pc.length;m++)pc[m]=pc[m>>1]+(m&1);
const C=[];for(let s=1;s<32;s++){let mask=0;T.forEach((t,i)=>{let c=t.filter(v=>(s>>v)&1).length;if(c&&c<3)mask|=1<<i});C.push(mask)}
let safe=Array(21).fill(0),margins={},best=0,ex=0;
for(let m=0;m<(1<<20);m++){let gamma=99;for(let c of C)gamma=Math.min(gamma,pc[c]-2*pc[c&m]);if(gamma>0){let k=pc[m];safe[k]++;margins[gamma]=(margins[gamma]??0)+1;if(k>best){best=k;ex=m}}}
let Q=(a,b)=>{let e=a.map((v,i)=>v-b[i]);return Math.max(...e)-Math.min(...e)};
let seed=8812026,rand=m=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%m},checks=0,roundchecks=0;
for(let run=0;run<3000;run++){let m=rand(1<<20),er=rand(1<<20)&~m,weights=T.map((_,i)=>((er>>i)&1)?0:((m>>i)&1)?-1:1),gamma=Math.min(...C.map(c=>weights.reduce((a,w,i)=>a+(((c>>i)&1)?w:0),0)));let x=Array.from({length:n},()=>rand(9)-4),y=Array.from({length:n},()=>rand(9)-4),e=y.map((v,i)=>v-x[i]),range=Math.max(...e)-Math.min(...e),v=0,eta=0,signed=0,co=0;
for(let i=0;i<T.length;i++){let t=T[i],a=t.map(j=>x[j]),b=t.map(j=>y[j]),z=a.map(v=>v+rand(9)-4);if(weights[i]===0)continue;v+=Q(b,z)-Q(a,z);if(weights[i]>0)eta+=Q(a,z);signed+=weights[i]*Q(a,b)}
for(let l=Math.min(...e);l<Math.max(...e);l++)for(let i=0;i<T.length;i++){let k=T[i].filter(j=>e[j]>l).length;if(k>0&&k<3)co+=weights[i]}
if(co!==signed||signed<gamma*range||v<signed-2*eta)throw Error("cut inequality");checks++;
let p=Array.from({length:n},()=>rand(81)-40);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let t=rand(11)-5,sum=0;for(let r=0;r<8;r++)sum+=Math.abs(Math.floor((p[i]+r)/8)-Math.floor((p[j]+r)/8)-t);if(sum!==Math.abs(p[i]-p[j]-8*t))throw Error("rounding");roundchecks++}
}
return {patterns:1<<20,cut_masks:C.length,cut_sizes:[...new Set(C.map(c=>pc[c]))].sort((a,b)=>a-b),safe,margins,best,example:T.filter((_,i)=>(ex>>i)&1).map(t=>t.map(i=>i+1)),example_mask:ex,noise_checks:checks,rounding_checks:roundchecks}
}
console.log(JSON.stringify(experiment()));
```

The full support classification is local to six axes and 20 distinct coordinate selections (not 20 realized FCC carrier charts). No independent review or novelty claim for standard coarea, robust graph recovery or LP rounding principles; the application and exact X6 pattern counts are the new local result.

Next: examine the actual typed Port/BRC observer and its path-provenance fibers. For coordinate observers, extend the signed-cut certificate to a changing slice schedule with shared time/anchor consistency and explicit depth measurements; retain original history until future-operation factorization is proved. For finite nonconvex domains, separate the conditional R876 oracle and exact counting problem from the unrestricted decoder here. Do not infer TRIADIC_CLOSURE_E from the relative coordinate map.
