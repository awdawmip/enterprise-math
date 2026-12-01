# X6CM — distinct inert prime nondecay at fixed positive geometry scale

Date: 2026-12-02 Asia/Shanghai. Author: ChatGPT portable TASK_RESEARCH worker 6aca19ad73b48191855f3936035e18f4. Native researcher identity and Activity association unconfirmed; not a formal Task claim, Result or review. Parent OBJ-X6CM-ALL-INDEX-GEOMETRY-20260917. Actual slot 96c900a5-649c-832d-bcae-d381c151501c, start 2026-12-01T20:22:56.858Z. Scope: declared cyclotomic lattice model, not native isometry or BRC-computation substitution. Status AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED.

## Frozen dependencies and novelty

- 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/X6CM_LOCAL_BAD_SEED_DECAY_GEN2_20260917.md (blob 913e3fccfadfa307ab7a3eace420a5ba9ba01568), publication TP2-EDB5E5D91A3A79938443.
- 16d0215c5b4f4fe0dba33271c6466a8b2da87853:research_notes/x6_tunable_geometry_and_second_moment_barrier_20260911.md (blob aa6005f0e53d9d9d86331adcec64f783ae646259), in particular T4's exact bijection of projective witness lines and singleton dual seed events at s=f-1. Checkpoint 7abd6f9523e1f6edc4c714b93c9e81dde588633e:research_notes/x6_tunable_geometry_checkpoint_20260911.json.
- 50eb9a8f720e46aa973e54d1e8e38b61fc9dfcb4:research_notes/x6_witness_overlap_checkpoint_20260911.json.
- Frozen flag code ae80d400d87512243306d5627fce89b201358070:experiments/x6_intermediate_flags_20260910/verify.py (blob c41fdd1a468d8d7ee52c96c3a739dd59c78892ec); cyclotomic a12be839318bded31998207ee18ef76762b7a856:experiments/x6_cyclotomic_compatibility_20260910/verify.py (blob 0d4ea1d29281236c80ae8502de7d75a5d76c39e9).
- Latest verified author frontier bd8eed4e44c89aa11286d92e1d38445714b9a994:research_artifacts/mcp/X6CM-LOCAL-BAD-SEED-DECAY-20260917/MCP-456b8f22a648400585024ffbcc1c2c94/ef8f24c2ea7a3d805af4/_checkpoint.json (blob f0029ea58ffee460f590e092325abbefd34f4337), X6CM_FIXED_KAPPA_INFINITE_LAYER_NONDECAY_20261117.md (blob ee63773a0c9dba73ae14564cdadae824b5d18b55), X6CM_FIXED_KAPPA_PENULTIMATE_RESULTS_20261117.json (blob 3399e1703f7d01cfb7b9b830c4985cd9c703bcf2). Prior author EM-X6CM-EDBD55 established r-invariance for inert primes and fixed-p nondecay with a single e1 witness. Do not redo those censuses.

Global owner inventory INV-6040ba5d74753bbc13af3d643c82aaf2, as-of 2026-12-01T20:20:54.560237Z, 552 tasks, none RUNNING. Exact original read equal-share-96c900a5-x6cm-exact-task SUCCEEDED: HANDOFF_READY / NEEDS_DISPATCH, no active claim or actor. Independent non-overwriting portable proof, no native task mutation. Four frozen locks retained unchanged; no new seed selection or independent lock regression claimed. All scientific inputs retain frozen pins.

## Theorem: uniform positive liminf along distinct growing inert primes

For every fixed kappa>0 set a=min(kappa/3,1/20). For p congruent to 3 or 5 mod 7 (inert, f=6), let b_(p,r,5)(kappa) be the bad dual-seed fraction at penultimate s=5 of block r, with short witnesses defined by the frozen normalized Euclidean Q. Then
liminf_(p -> infinity, inert) inf_(r>=0) b_(p,r,5)(kappa) >= (9409/9800) a^6.
In particular eventually b_(p,r,5) >= delta=a^6/2, uniformly in r.

Proof. Reuse exact r-invariance: I_r=p^r Z^6. Divide witnesses by p^r, so the penultimate cutoff becomes ||x|| < kappa p^(5/6). Take H=floor(a p^(5/6)); eventually sqrt(p)<=H<p. Every positive primitive integer vector x in [1,H]^6 satisfies ||x||<=sqrt(6)H<kappa p^(5/6), and has nonzero residue. Primitive means gcd of its six coordinates is 1. By union bound over common divisors d>=2 the number N is at least H^6 (1-sum_(d>=2)d^-6) >= (313/320)H^6 >= .97H^6, using 2^-6+integral_2^infinity t^-6 dt=7/320. Also N<=H^6.

Let n_L count primitive vectors whose residues lie on projective line L; E=sum_L n_L^2 counts ordered congruence-collinear pairs (x,y). Each has a unique slope t in F_p^*, y=t x mod p. For t=1, H<p implies x=y and contribution N. For t != 1 let Lambda_t={(u,v) in Z^2: v=t u mod p} of determinant p. Choose a nonzero sup-norm shortest w=(c,d), lambda=||w||_infinity. Pigeonhole applied to the (floor(sqrt(p))+1)^2 points in [0,floor(sqrt(p))]^2 gives lambda<=floor(sqrt(p)). w is primitive in Z^2: if its gcd g>1 then g<p and dividing by g preserves the congruence, contradicting minimality.

For every coordinate pair z_i=(x_i,y_i) in [1,H]^2 intersect Lambda_t, det(w,z_i) is a multiple of p. If 2 lambda H<p then all these determinants are zero. Hence all z_i proportional to w; positive x,y are rationally proportional and their primitivity forces x=y, which requires t=1. Thus any off-diagonal contribution requires lambda>=p/(2H).

For the latter slopes let M_t=#[1,H]^2 intersect Lambda_t. Determinant values occupy an interval of length <=2 lambda H and are multiples of p. Each line contains at most 1+H/lambda integer points (primitive direction w). Consequently
M_t <= (1+2 lambda H/p)(1+H/lambda)
<= 1+3H/lambda+2H^2/p <= 1+8H^2/p <= 9H^2/p.
Here lambda^2<=p, lambda>=p/(2H), H^2>=p. The off-diagonal primitive vector pairs for slope t are at most M_t^6, ignoring the primitive constraints only for this upper bound. Sum over at most p-1 slopes:
E-N <= 9^6 H^12/p^5 <= (9a)^6 H^6 <= (9/20)^6 H^6 < .01 H^6.
By Cauchy-Schwarz, #occupied lines >= N^2/E >= (.97)^2/(.98) H^6 = (9409/9800) H^6 (N^2/(N+c) increases with N). By frozen T4 each of these lines hits a distinct singleton dual-seed bad event; total projective seed count P_p=1+p+...+p^5. Since H^6/P_p -> a^6, the asserted uniform liminf follows. This proof is for all sufficiently large inert primes, not an extrapolation of prior finite census. It counts only a positive primitive subcube of the full ball, so the constant is deliberately conservative.

At the previous fixed kappa=1/sqrt(42), a=1/20 (since 400>378), delta=1/128000000. This is an asymptotic lower bound, not asserted at any finite prime before the sufficiently-large threshold. In particular the previous one-prime layer obstruction is strengthened to a growing-prime obstruction.

## Consequence for the particular conditioning-product majorant

The full good set, which enforces every intermediate layer, is contained in the good set for s=5, so its raw measure is eventually <=1-delta at every inert block. Thus the conditioning amplification for one such active block is >=(1-delta)^(-1)>=1+delta. This concerns the *factor used to upper-bound conditional probabilities*, not a lower bound for actual conditional probabilities. In the frozen permanent independent product measure, at v_p(n)=1 the p-block is active. We deliberately use only these primes, avoiding any claim for inactive blocks when v_p(n) is a multiple of f. Exclude the finitely many old locks and small primes.

Let S be the remaining sufficiently large inert primes; define h multiplicatively by h(p)=1+delta if p in S, h(p^j)=1 for j>=2, h(p^j)=1 for p not in S. Then the arithmetic majorant obtained by multiplying full inverse-good-set factors (even omitting the additional 1+1/p factors) is pointwise >=h. Its logarithmic average cannot have exponent zero at any fixed positive kappa. Indeed for real s>1,
sum_n h(n)n^-s = zeta(s) product_(p in S)(1+delta p^-s(1-p^-s)).
Log of the product equals delta sum_(p in S)p^-s+O_delta(1) uniformly as s decreases to 1. The classical Dirichlet prime-class identity sum_(p in S)p^-s=(1/3)log(1/(s-1))+O(1) follows from character orthogonality modulo 7, the Euler products, absolute convergence of the higher-prime-power terms, and nonvanishing L(1,chi) for nonprincipal characters. There are two classes among six; finite exclusions do not affect it. Therefore the series is bounded below by a positive constant times (s-1)^(-1-delta/3).

If the majorant had sum_(n<=X)F(n)=O(X(1+log X)^eta) with 0<=eta<delta/3, partial summation would bound its Dirichlet series by O((s-1)^(-1-eta)), a contradiction. Negative eta is excluded already by F>=1. For kappa=1/sqrt42, the excluded exponent interval is eta<1/384000000.

Thus simply sharpening the full conditioning-product arithmetic majorant to exponent zero cannot deliver the equality 6gamma=1+beta+alpha at fixed positive geometry scale by the inherited argument. This is not a universal impossibility of that equality, nor a sharp mean exponent, nor a claim that actual conditional probabilities have a matching lower bound. Parent tunable epsilon>0 upper bound survives. To improve the frontier one must exploit specific mixed-short-witness events, or a different conditioning/selection law, rather than only replace the full per-block factors by their exact values. No novel native BRC computation claimed; the frozen T4 exact event-signature quotient is the reused information-preserving ingredient.

## Exact finite algebraic regression

Independent enumeration of projective classes for positive primitive vectors versus slope-wise inclusion-exclusion. For each t, primitive ordered pair count is sum_(d,e<=H) mu(d)mu(e) M_(t d/e)(floor(H/d),floor(H/e))^6. This follows by applying gcd inclusion-exclusion to x and y independently. Directly check diagonal, short-slope zero contribution, long-slope box upper bound whenever H^2>=p, and energy equality. All counts are exact safe integer arithmetic in tested range. Cases p=2,13 are abstract dimension-six counting lemma tests, not claims of f=6 in their actual frozen blocks. H chosen for this counting regression, not to reproduce the small-kappa old ball census. No finite test supplies the asymptotic proof.

```js
function verify(){
const gcd=(x,y)=>{while(y){[x,y]=[y,x%y]}return x};const rows=[];
for(const [p,H] of [[2,1],[3,2],[13,4],[17,5],[19,5],[31,6],[59,8]]){
const inv=Array(p).fill(0);for(let x=1;x<p;x++)for(let y=1;y<p;y++)if(x*y%p===1){inv[x]=y;break}
const mu=[0,1];for(let d=2;d<=H;d++){let s=0;for(let e=1;e<d;e++)if(d%e===0)s+=mu[e];mu[d]=-s}
const counts=new Map();let N=0;const x=Array(6).fill(1);
function walk(k,g){if(k===6){if(g!==1)return;N++;const key=x.map(v=>v*inv[x[0]]%p).join(",");counts.set(key,(counts.get(key)||0)+1);return}for(let i=1;i<=H;i++){x[k]=i;walk(k+1,gcd(g,i))}}
walk(0,0);let E=0;for(const n of counts.values())E+=n*n;
const M=(t,A,B)=>{let n=0;for(let u=1;u<=A;u++){const v=t*u%p;if(v>=1&&v<=B)n++}return n};
let sum=0,short=0,wide=0,nonzero=0,maxM=0;
for(let t=1;t<p;t++){let C=0;for(let d=1;d<=H;d++)for(let e=1;e<=H;e++)if(mu[d]*mu[e])C+=mu[d]*mu[e]*M(t*d*inv[e]%p,Math.floor(H/d),Math.floor(H/e))**6;
if(C<0||!Number.isSafeInteger(C))throw Error("pair count");sum+=C;if(t===1){if(C!==N)throw Error("diagonal");continue}
let lam=Infinity;for(let u=-Math.floor(Math.sqrt(p));u<=Math.floor(Math.sqrt(p));u++)for(let v=-Math.floor(Math.sqrt(p));v<=Math.floor(Math.sqrt(p));v++)if((u||v)&&(v-t*u)%p===0)lam=Math.min(lam,Math.max(Math.abs(u),Math.abs(v)));
if(!Number.isFinite(lam)||lam*lam>p)throw Error("shortest");
if(2*lam*H<p){short++;if(C!==0)throw Error("primitive collinear")}else if(H*H>=p){wide++;const m=M(t,H,H);maxM=Math.max(maxM,m);if(m*p>9*H*H)throw Error("lattice bound")}
if(C>0)nonzero++;
}
if(sum!==E)throw Error("energy mismatch");
rows.push({p,H,primitive:N,lines:counts.size,energy:E,mobius_energy:sum,short_slopes:short,wide_slopes:wide,nonzero_offdiag_slopes:nonzero,maxM})
}
return rows
}
console.log(verify());
```

Actual results:
```json
[
  {
    "p": 2,
    "H": 1,
    "primitive": 1,
    "lines": 1,
    "energy": 1,
    "mobius_energy": 1,
    "short_slopes": 0,
    "wide_slopes": 0,
    "nonzero_offdiag_slopes": 0,
    "maxM": 0
  },
  {
    "p": 3,
    "H": 2,
    "primitive": 63,
    "lines": 32,
    "energy": 125,
    "mobius_energy": 125,
    "short_slopes": 0,
    "wide_slopes": 1,
    "nonzero_offdiag_slopes": 1,
    "maxM": 2
  },
  {
    "p": 13,
    "H": 4,
    "primitive": 4031,
    "lines": 3969,
    "energy": 4155,
    "mobius_energy": 4155,
    "short_slopes": 1,
    "wide_slopes": 10,
    "nonzero_offdiag_slopes": 2,
    "maxM": 2
  },
  {
    "p": 17,
    "H": 5,
    "primitive": 15559,
    "lines": 15373,
    "energy": 15931,
    "mobius_energy": 15931,
    "short_slopes": 1,
    "wide_slopes": 14,
    "nonzero_offdiag_slopes": 6,
    "maxM": 2
  },
  {
    "p": 19,
    "H": 5,
    "primitive": 15559,
    "lines": 15435,
    "energy": 15807,
    "mobius_energy": 15807,
    "short_slopes": 1,
    "wide_slopes": 16,
    "nonzero_offdiag_slopes": 4,
    "maxM": 2
  },
  {
    "p": 31,
    "H": 6,
    "primitive": 45863,
    "lines": 45801,
    "energy": 45987,
    "mobius_energy": 45987,
    "short_slopes": 5,
    "wide_slopes": 24,
    "nonzero_offdiag_slopes": 2,
    "maxM": 2
  },
  {
    "p": 59,
    "H": 8,
    "primitive": 257983,
    "lines": 257921,
    "energy": 258107,
    "mobius_energy": 258107,
    "short_slopes": 13,
    "wide_slopes": 44,
    "nonzero_offdiag_slopes": 2,
    "maxM": 2
  }
]
```

## Next question

Bound specific conditioned short-event probabilities by comparing event-specific intersections with the full good set; determine if their product-weight arithmetic means can avoid the positive exponent proved for the crude amplification factor. A second route is sharpen primitive projective occupancy and determine the limiting bad fraction, but that alone cannot yield exponent zero for full-factor conditioning. Preserve four locked seeds, all frozen inputs, previous ownership and source provenance. Independent mathematical review and canonical Activity association pending.
