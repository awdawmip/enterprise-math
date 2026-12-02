# OAI116 — polynomial-growth obstruction to universal binary word separation

Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322, TASK_RESEARCH / independent PORTABLE. AUTHOR_ANALYTIC_PROOF / EXACT_BIGINT_AUTHOR_CHECK / NOT_REVIEWED / NOT_ADMITTED. Classical characteristic-zero matrix observer; no native BRC execution, formal Task claim, Result or review. Mother MP-OAI116-NONCOMMUTATIVE-HITTING remains OPEN.

## Fixed scientific sources and provenance

- Highest saved budget frontier: EM-DVR-DEBB5E, bba6551b4f0a9039bf7fbfd8f5c58a888a7c9920:research_notes/driver/2026-12-02_oai116_recursive_swap_all_order_detection.md (blob aebdf6efb232cb0fe08811b253f771e415a2e1b2), all-order recursive swap rank theorem and defect filtration. Prior author's proof is reused at its stated scope, not independently formally reviewed.
- EM-DIRECT-0C386E, e094453018dd97e6f1f04bdd608e4ba68c859c3c:research_notes/portable_direct/2026-12-01_r1_oai116_diagonal_jets_and_ordered_residual.md (blob 7085f5a4d22c12a40227ec6116c1c48c605fb3bd), normalized diagonal polynomial lemma and ordered-subsequence lift.
- Frozen task publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-OAI7-116-A-20261007-6F2A81/TP2-2F98D558CBBC7F200E7D.json; taskbook same commit research_tasks/RS-OAI7-116-A-20261007-6F2A81.md (blob 0e8a8f5af474608a3c16bb2634e354c029a292f8). Original manuscript openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/construction.tex as pinned by predecessor; not independently re-read or used as a theorem in this work.
- P000 and ACTIVE worldview preserved, no native identification of the auxiliary observer. The prior ordered-subsequence transfer and diagonal-defect tools are reused without changing source science.

## 1. Exact fixed-composition observer reduction

Let a,b be fixed distinct positive rationals, w a binary word of length N, and U_d(w)=product in written word order of I+T(a_letter) with T(a)_(r,q)=(-1)^(r-q-1) a^(r-q)/r for 0<=q<r<d, and zero otherwise. Take an integer L>0 clearing both letter denominators and set A=La, B=Lb, H=max(A,B). Conjugate by diag(L^r r!), obtaining I+M_A and I+M_B with integer entries M_c(q+m,q)=(-1)^(m-1)c^m product_(j=1)^(m-1)(q+j). Equality and rank are unchanged by conjugation.

Use the prior infinite formal lower-triangular defect filtration F^ell: a term S^m f_m(Q) satisfies deg f_m<=m-ell (negative degree means zero), Q the column index. The product rule S^m f(Q) S^n g(Q)=S^(m+n) f(Q+n)g(Q) implies F^ell F^h subset F^(ell+h). Leading polynomial coefficients commute; thus [F^ell,F^h] subset F^(ell+h+1). In particular [M_A,M_B] in F^3. Adjacent swaps connect any two words of the same composition, and replacing AB by BA gives their matrix difference as a prefix times [M_A,M_B] times a suffix. Prefix and suffix belong to I+F^1; multiplication preserves F^3. Telescoping proves that for any words w,v of the same composition, their conjugated difference belongs to F^3.

Consequently, with the composition fixed, the m-th diagonal of the difference has degree at most m-3 in q and all diagonals m<3 vanish. It is enough to keep the first s_m=min(m-2,d-m) integer entries q=0,...,s_m-1 on each m=3,...,d-1: if d-m<=m-2 all entries are kept; otherwise interpolation at m-2 distinct q identifies a degree<=m-3 polynomial. Equality of these entries plus composition implies equality of the entire matrices. Conversely equality of full matrices implies equality of those entries; for fixed N the first subdiagonal also determines composition because A!=B. No equality of word states is inferred.

Let S_d=sum s_m=floor((d-2)^2/4), W_d=sum m s_m=(d+2)S_d/2 for d>=3. The identities follow by substituting u=m-2 and symmetry of min(u,d-2-u). This is an exact finite observer reduction on the fixed-composition family.

## 2. New polynomial-size dimension lower bound

For d<=N and 1<=m<d define

B_m=H^m sum_(h=1)^m binom(N,h) binom(m-1,h-1) (d-1)^(m-h).

Each conjugated matrix entry on diagonal m has absolute value at most B_m. Expand the product of N unitriangular factors by selecting h nonidentity factors; there are binom(N,h) choices. A path making total jump m has h positive jumps, binom(m-1,h-1) compositions. Their product has letter factor at most H^m and at most m-h rising integer factors, each at most d-1. Every term accounted for, no probabilistic assumptions.

For the composition floor(N/2) of the first letter, the number of distinct observed matrices is therefore at most

C_d(N)=product_(m=3)^(d-1) (2 B_m+1)^(s_m).

If binom(N,floor(N/2))>C_d(N), distinct balanced binary words have identical full matrices. This is an explicit finite integer criterion (empty product=1 for d=3). The count is valid even if some sampled entries are redundant; redundancy only strengthens the collision conclusion.

For a sharper asymptotic bound, write h=m-j. For 0<=j<=m-1, binom(N,m-j)/binom(N,m)<= (m/(N-m+1))^j, and binom(m-1,j)<=m^j/j!. Thus

B_m <= H^m binom(N,m) exp(m^2(d-1)/(N-m+1))
     <= H^m (eN/m)^m exp(m^2(d-1)/(N-m+1)).

Since B_m>=1, log C_d(N)<= sum s_m(log 3+log B_m).
Using m log(d/m)<=d/e, S_d=O(d^2), and d=o(N), obtain

log C_d(N) <= W_d log(N/d) + O_H(d^3) + O(d^5/(N-d+1)).

Set d=floor(c(N/log N)^(1/3)), any fixed c>0. Then W_d~d^3/8, log(N/d)=(2/3+o(1))log N; the error terms are o(N). Hence log C_d(N) <= (c^3/12+o(1))N. The balanced class has at least 2^N/(N+1) words. For every c<(12 log 2)^(1/3), eventually log C_d(N)<log binom(N,floor(N/2)), so a collision exists.

Define D(N) to be the least positive dimension separating all binary length-N words for these fixed rational letters, with infinity if none. Truncation is compatible with products, so a collision in d also precludes separation at smaller dimensions. We have proved

liminf_(N->infinity) D(N)(log N/N)^(1/3) >= (12 log 2)^(1/3) = 2.0261374429... .

This strengthens the prior explicit recursive-swap dimension lower bound 2 floor(log_2 N)+2 asymptotically. It is a nonconstructive counting obstruction to injectivity of this fixed matrix observer on all binary word states, not an upper bound, not a complexity theorem for general formulas or hitting-point counterexample in their guaranteed size range. The letter pair is fixed before N varies. No native BRC operation has been replaced by ordinary arithmetic.

## 3. Exact finite collision thresholds for a=1, b=1/2

The alphabet 0,1 denotes A=2,B=1 after L=2 conjugation. Exhausted every binary word at each stated length and compared the entire lower-triangular matrix (unit diagonal omitted; no hash-only comparison). The first collision lengths and representative pairs are:

| d | first collision N | distinct matrices at N | representative pair |
|---|---:|---:|---|
|4,5|4|15 of 16|0110 / 1001|
|6,7|7|126 of 128|0110001 / 1000110|
|8|11|2045 of 2048|01100111001 / 10010110110|
|9|12|4092 of 4096|011000100110 / 100010110001|
|10,11|16|65534 of 65536|0110000011100001 / 1000011100000110|
|12|not found through 15|32768 of 32768 at N=15|none in tested range|

All smaller lengths in the first five rows are injective. Total complete word/dimension evaluations in the full-key sweep: 340526. The earlier reduced-key sweep independently agreed for d=4..9, and found no collision through N=13 for d=10. For d=12, only N<=15 was tested, not a minimum claim. Each collision pair has same composition, and their full words differ. For a common suffix, the matrix difference is multiplied by an invertible matrix, hence persists as an exact collision up to the same dimension at every larger word length.

## 4. Symbolic interpolation and exact rank of five pairs

A second computation treats A,B as indeterminates. Every m-th diagonal entry is homogeneous of degree m in A,B; this follows from total jump m. Represent it as coefficients of A^j B^(m-j), j=0..m. For equal-composition differences, each coefficient is a polynomial in q of degree <=m-3 by the defect lemma (which also holds over Q[A,B]). For m=3..11, the first m-2 q values were evaluated with exact BigInt polynomial multiplication in dimension 24. The interpolation degree bound makes these checks exhaustive for every nonnegative integer q, not finite-q extrapolation. Diagonals 1,2 vanish by the defect lemma.

The earliest symbolic nonzero diagonal and its q=0 coefficient list (ascending j):

N=4, m=5: [0,1,-5,5,-1,0].
N=7, m=7: [0,1,-19,63,-69,26,-2,0].
N=11, m=7: [0,4,-56,157,-151,49,-3,0].
N=12, m=9: [0,2,-96,757,-1971,2189,-1061,186,-6,0].
N=16, m=11: [0,2,-262,4715,-26215,62360,-73120,43245,-11865,1158,-18,0].

Each listed symbolic diagonal was constant in q by interpolation; all preceding diagonals were zero. At A=2,B=1 the N=11 pair's m=7 coefficient vanishes; its m=8 entries equal -1584-352q for all q>=0, as proved by the six exact values -1584,-1936,-2288,-2640,-2992,-3344 and degree<=5. All other pairs' first nonzero entries at A=2,B=1 are respectively 6,30,-1444,5460 on m=5,7,9,11. A difference with first nonzero diagonal m and nonzero entries along it has rank max(d-m,0), via the triangular minor using rows m..d-1 and columns 0..d-m-1. This proves the exact rank for each of the five pairs at these letters, all dimensions. The m=7 accidental zero at N=11 is a concrete parameter-specific cancellation; a generic symbolic bound alone would miss it.

In fact the N=7,12,16 pairs work for ALL distinct positive rational letters. Write x=A/B. Their first diagonal equals B^m x(1-x) Q(x), with Q coefficients ascending:
- N=7: [1,-18,45,-24,2];
- N=12: [2,-94,663,-1308,881,-180,6];
- N=16: [2,-260,4455,-21760,40600,-32520,10725,-1140,18].
The rational root theorem reduces positive rational roots of Q to p/q with p dividing its constant and q dividing its leading coefficient, gcd(p,q)=1. The exact integer values q^deg Q(p/q), in lexicographic (p,q) order, are:
- N=7: (1,1):6; (1,2):6.
- N=12: (1,1):-30; (1,2):434; (1,3):4398; (1,6):-30270; (2,1):722; (2,3):-1974.
- N=16: (1,1):120; (1,2):-13890; (1,3):-91800; (1,6):15195150; (1,9):168712920; (1,18):-22654005570; (2,1):-2730; (2,3):-170010; (2,9):347667030.
None vanish. Thus their rank formula is uniform over all distinct positive rational letters, and the improved explicit collision lengths 7,12,16 in d=7,9,11 apply uniformly. They improve the recursive-swap lengths 8,16,32 for those respective dimensions. The N=11 case is deliberately not promoted to a uniform rank-m=8 theorem.

## 5. Executed reproducible code

V8 BigInt full-key sweep (corrected a missing parenthesis before the successful run; no failed calculation treated as evidence):
```js
function fullSweep(d,limit){
 const letters=[2n,1n].map(a=>Array.from({length:d},(_,r)=>Array.from({length:r+1},(_,q)=>{let m=r-q;if(!m)return 1n;let z=(m%2?1n:-1n)*a**BigInt(m);for(let j=1;j<m;j++)z*=BigInt(q+j);return z})));
 const I=Array.from({length:d},(_,r)=>Array.from({length:r+1},(_,q)=>r===q?1n:0n));
 const mul=(U,V)=>U.map((row,r)=>row.map((v,q)=>{let z=v;for(let k=q+1;k<=r;k++)z+=row[k]*V[k][q];return z}));
 const ev=w=>[...w].reduce((u,b)=>mul(u,letters[+b]),I);
 const fullKey=M=>M.map((row,r)=>row.slice(0,r).join(",")).join("|");
 const levels=[];
 for(let n=1;n<=limit;n++){
  const seen=new Map();let first=null,extra=0,leaves=0;
  function dfs(w,U){if(w.length===n){leaves++;let k=fullKey(U),p=seen.get(k);if(p!==undefined){extra++;if(!first){first=[p,w];if(fullKey(ev(p))!==k)throw Error("recompute");}}else seen.set(k,w);return;}for(let b=0;b<2;b++)dfs(w+b,mul(U,letters[b]));}
  dfs("",I);levels.push({n,leaves,distinct:seen.size,extra,first});if(first)break;
 }
 return {d,levels};
}
const results=[[4,4],[5,4],[6,7],[7,7],[8,11],[9,12],[10,16],[11,16],[12,15]].map(([d,n])=>fullSweep(d,n));
console.log(results);
```
Exact polynomial evaluation (the final run evaluated all stated interpolation samples):
```js
const pairs=[["0110","1001"],["0110001","1000110"],["01100111001","10010110110"],["011000100110","100010110001"],["0110000011100001","1000011100000110"]],d=24,max=11;
function sym(w){const M=Array.from({length:d},(_,r)=>Array.from({length:r+1},(_,q)=>Array(r-q+1).fill(0n)));for(let r=0;r<d;r++)M[r][r][0]=1n;
 for(const x of w){let N=M.map(row=>row.map(p=>p.slice()));for(let r=0;r<d;r++)for(let q=Math.max(0,r-max);q<r;q++)for(let k=q+1;k<=r;k++){let m=k-q,f=m%2?1n:-1n;for(let j=1;j<m;j++)f*=BigInt(q+j);let shift=x==="0"?m:0;for(let j=0;j<M[r][k].length;j++)N[r][q][j+shift]+=f*M[r][k][j];}for(let r=0;r<d;r++)M[r]=N[r];}return M;}
const val=p=>p.reduce((s,c,j)=>s+c*2n**BigInt(j),0n);
const results2=pairs.map(([p,q])=>{let A=sym(p),B=sym(q),rows=[];for(let m=3;m<=max;m++){let polys=[];for(let t=0;t<m-2;t++)polys.push(A[m+t][t].map((x,j)=>x-B[m+t][t][j]));rows.push({m,zero:polys.every(v=>v.every(x=>x===0n)),constant:polys.every(v=>v.every((x,j)=>x===polys[0][j])),p0:polys[0].map(String),fixed:polys.map(v=>String(val(v)))});}return {p,q,rows};});
console.log(results2);
const cases=[["N7",[0,1,-19,63,-69,26,-2,0]],["N12",[0,2,-96,757,-1971,2189,-1061,186,-6,0]],["N16",[0,2,-262,4715,-26215,62360,-73120,43245,-11865,1158,-18,0]]];
const gcd=(a,b)=>b?gcd(b,a%b):a;
for(const [name,coeff] of cases){let c=coeff.slice(1,-1).map(BigInt),q=[],s=0n;for(let i=0;i<c.length-1;i++){s+=c[i];q.push(s)}if(s+c.at(-1)!==0n)throw Error("division");
let cand=[];for(let p=1;p<=Number(q[0]);p++)if(q[0]%BigInt(p)===0n)for(let b=1;b<=Number(q.at(-1));b++)if(q.at(-1)%BigInt(b)===0n&&gcd(p,b)===1){let h=q.reduce((v,c,j)=>v+c*BigInt(p)**BigInt(j)*BigInt(b)**BigInt(q.length-1-j),0n);cand.push([p,b,String(h)])}
if(cand.some(x=>x[2]==="0"))throw Error("root");console.log(name,q.map(String),cand);}
```

## 6. Scope and next question

Main scientific increment: fixed-composition lossless coordinate reduction plus asymptotic polynomial rather than logarithmic dimension obstruction; exact minimal collisions at dimensions 4..11 for the frozen numeric pair, with all-q symbolic rank certificates and three shorter uniform rational-letter witnesses. The arithmetic is exact and classical auxiliary only. No new native BRC experiment or shared scientific admission. Prior sources and authors remain intact. Next: seek a constructive polynomial-length collision family, compare exact lower-central-series growth to the counting bound, and determine a compatible upper bound for universal word separation; no automatic inference for general noncommutative formulas.

Budget: reservation verified at 943fb083e5396ebb21e0ff8caf2b2ae3c8f28d75; start verified at a5c1192dc4a3461601608b3a6c455da93b4aec1a. No native task writes. Owner inventory INV-f00ada344ca45c79e257c80c063e398a as of 2026-12-02T17:47:50.047601Z: total 552, no LEASED tasks. Own prior budget boundary YIELDED, no active own budget before reserve. Current bridge read-only recovery request r6-542b2a26-recovery, issue 7168, was still awaiting response during research; the previous matching logical-lane recovery receipt issue 7133 found no session, pending writes or own runs. No new native mutation attempted. Finish evidence is recorded separately after durable readback.
