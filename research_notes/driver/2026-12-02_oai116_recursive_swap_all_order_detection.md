# OAI116 — recursive binary block swap: exact all-order rational-matrix detection threshold

Author: EM-DVR-DEBB5E, own original managed RESEARCH_DRIVER identity; PORTABLE external characteristic-zero mathematics. Author proof and author exact regression, NOT_REVIEWED / NOT_ADMITTED. Not a native BRC run, formal Task claim or independent formal review. Prior shared-source exposure disclosed. Mother MP-OAI116-NONCOMMUTATIVE-HITTING. Budget run 643ae734-40dc-8321-9c37-241521e1b3ac, STARTED at 2026-12-02T05:02:22.590Z.

## Fixed inputs, contribution boundary

- EM-DIRECT-0C386E's source e094453018dd97e6f1f04bdd608e4ba68c859c3c:research_notes/portable_direct/2026-12-01_r1_oai116_diagonal_jets_and_ordered_residual.md, blob 7085f5a4d22c12a40227ec6116c1c48c605fb3bd. Reuse its exact T_i, factorial basis, commutator, 1221/2112 threshold and external ordered-subsequence lift. Original author remains unchanged.
- Frozen task context 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-OAI7-116-A-20261007-6F2A81/TP2-2F98D558CBBC7F200E7D.json (blob c020141f7d7a0ecb3b1859008abd831863fe0727) and research_tasks/RS-OAI7-116-A-20261007-6F2A81.md (blob 0e8a8f5af474608a3c16bb2634e354c029a292f8). Original external manuscript pin as in prior note, not independently re-read or admitted here. No claim on that publication.
- P000 / Heartbeat / joint observer preservation retained. This is a classical auxiliary matrix observer, not a native state representation or native arithmetic. No direction discarded or native transfer inferred.

## 1. All-order theorem

Let i,j distinct positive integers, a=1/i, b=1/j. More generally a,b distinct positive rationals are allowed. For dimension d, T(a)_(r,q)=(-1)^(r-q-1) a^(r-q)/r for 0<=q<r<d, and zero otherwise. Define U(w)=product in written word order of (I+T(a_letter)). Let P_0=ab, Q_0=ba as words on distinct symbols; recursively P_(k+1)=P_k Q_k, Q_(k+1)=Q_k P_k, k>=0. Both lengths are 2^(k+1).

Then their ordered-subsequence count vectors first differ at degree k+2. Their matrix lifts satisfy exactly

rank(U(P_k)-U(Q_k)) = max(d-(2k+3),0).

Consequently the minimal dimension separating this specific pair is d=2k+4, for every k>=0 and all distinct positive rational a,b. This extends the prior k=0,1 cases to all orders. It is a lower bound obstruction for the specified matrix observer, not a refutation of a formula-size-dependent hitting-point theorem, nor a uniform upper bound for general words.

## 2. Proof: filtration by diagonal polynomial defect

Work first with infinite lower triangular formal matrices, and subsequently truncate to d. Conjugate by diag(r!), let S be the unit lower shift and N the column index. The resulting M_a= sum_(m>=1) (-1)^(m-1) a^m S^m product_(v=1)^(m-1)(N+v).

For ell>=1, let F^ell consist of sums S^m f_m(N) with deg(f_m)<=m-ell (negative degree means zero). Matrix products are locally finite. The identity

(S^m f(N))(S^n g(N)) = S^(m+n) f(N+n) g(N)

proves F^ell F^h subset F^(ell+h); commutativity of polynomial leading coefficients gives [F^ell,F^h] subset F^(ell+h+1). Let sigma_ell(D)(t)=sum_m [N^(m-ell)] f_m(N) t^m, omitting m<ell. In the commutator, leading degree cancels; the next coefficient for monomials is n(m-ell)-m(n-h)=hm-ell n, because the subleading unshifted cross terms cancel as well. Hence

sigma_(ell+h+1)([D,E]) = h (t d/dt sigma_ell(D)) sigma_h(E) - ell sigma_ell(D)(t d/dt sigma_h(E)).

Here sigma_1(M_a)=A=a t/(1+a t), sigma_1(M_b)=B=b t/(1+b t). Write V(w) for the factorial-basis lift, D_k=V(P_k)-V(Q_k). D_0=[M_a,M_b] in F^3 with sigma_3(D_0)=ab(b-a)t^3/((1+a t)^2(1+b t)^2). Also V(Q_k)-I in F^1, with sigma_1=2^k(A+B), since both letter counts equal 2^k. Exactly D_(k+1)=[D_k,V(Q_k)]. Induction gives D_k in F^L, L=2k+3. Thus all subdiagonals below L vanish, and the L-th is constant in N, if nonzero.

## 3. Sharp leading coefficient, never zero for positive rational letters

Write sigma_L(D_k)=t^L f_k(t), A+B=t g(t), g=a/(1+a t)+b/(1+b t). The preceding bracket formula yields

f_(k+1)=2^k (g f'_k - L f_k g').

With h_k=f_k/g^L, this is h_(k+1)=2^k g^(-1) h'_k. Introduce formal coordinate y=log((1+a t)(1+b t)), whose derivative g has nonzero constant a+b. Set c=ab(b-a), A0=(a-b)^2>0, x=4ab/A0. Since ((1+a t)(1+b t))'=a+b+2ab t and its square equals A0+4ab exp(y),

h_0(y)=c exp(y)/(A0+4ab exp(y))^(3/2), and h_k(y)=2^(k(k-1)/2) (d/dy)^k h_0(y).

All identities may be taken in formal series at t=y=0, with the positive square root there. Let R_0(X)=1 and

R_(k+1)(X)=(2-(2k+1)X) R_k(X)+2 X(1+X) R'_k(X).

Repeated differentiation of exp(y)(1+x exp(y))^(-3/2) gives exp(y) R_k(x exp(y))/(2^k (1+x exp(y))^(k+3/2)). Substituting t=0 and g(0)=a+b proves

f_k(0)=c * 2^(k(k-1)/2-k) * A0^k * R_k(x).

The recurrence shows R_k has integer coefficients, degree k, leading coefficient (-1)^k and constant 2^k. A positive rational root must be a positive integer power of two (including 1), by the rational root theorem. But x+1=((a+b)/(a-b))^2 is a rational square. If x=2^u then the integer square condition (n-1)(n+1)=2^u permits only x=8, since both factors are powers of two differing by two (x=1 is not a square case). For coefficients r_(k,j), the recurrence r_(k+1,j)=2(j+1)r_(k,j)+(2j-2k-3)r_(k,j-1) proves 2^(k-j) divides r_(k,j), 0<=j<=k. At X=8 the constant has 2-adic valuation exactly k and every j>=1 term is divisible by 2^(k+2j). Thus R_k(8) is nonzero. For k=0 R_0=1. Therefore f_k(0) never vanishes under the stated rational hypothesis.

After undoing factorial conjugation the leading subdiagonal entry (q+L,q) is f_k(0)/product_(v=1)^L(q+v). For d<=L the difference vanishes; for d>L the first L rows and last L columns vanish, while rows L..d-1 and columns 0..d-L-1 give a triangular minor with every diagonal nonzero. The rank is exactly d-L. For k=0 this is the prior commutator; k=1 R_1=2-X gives c(a^2+b^2-4ab), exactly the previous 1221/2112 witness. No assumption of generic parameters or numerical nonzero test is needed.

## 4. Ordered subsequence depth and universal separation lower bound

In the free associative algebra take the lift W(w)=product(1+X_letter). Its degree-h coefficients are precisely ordered-subsequence counts. The initial difference is [X,Y]. The recursive difference is [W(P_k)-W(Q_k),W(Q_k)], and degree-one part of W(Q_k)-1 is 2^k(X+Y). Thus the first possible difference degree is k+2 and its homogeneous leading polynomial is a nonzero scalar times k iterated right brackets with Z=X+Y on [X,Y]=[X,Z]. To prove nonzero use the invertible linear change (X,Y)->(X,Z): the coefficient of X Z^(k+1) in that iterated bracket is 1 (before the scalar). Therefore earliest degree is exactly k+2.

For any fixed word length N>=2, choose k=floor(log2 N)-1 and append the same letters to both words until length N. The free lift's constant term is 1, so its first differing homogeneous degree stays unchanged. Every finite-dimensional common suffix matrix is invertible lower unitriangular, so the matrix difference rank and detection threshold are unchanged. Hence any dimension separating all distinct binary words of length N with this observer must satisfy d>=2 floor(log2 N)+2. No upper bound for arbitrary words is asserted. This provides an explicit infinite family where the matrix observer needs twice the first differing subsequence depth in dimension. Preserve the ordered residual; low-dimensional equality is not equality of the full word state.

## 5. Executed independent finite regression (author crosscheck, not formal review)

V8 BigInt exact calculations at d=18, eight ordered integer letter pairs (1,2),(1,3),(2,3),(1,4),(3,5),(2,7),(5,6),(3,1), k=0..6. 6608 below-leading-zero entry assertions, 504 exact leading coefficient assertions (including numerator nonzero), 56 cases with the triangular rank certificate, 1009 free-subsequence coefficient comparisons covering degrees 0..k+2 and a nonzero first difference for every k. Passed. This new exact recurrence and the analytic proof, not the finite sweep, justify the unbounded conclusion. Reproduction code below is the executed independent calculation.

```js
const pairs=[[1,2],[1,3],[2,3],[1,4],[3,5],[2,7],[5,6],[3,1]];let assertions=0,lead=0,rankchecks=0,subseq=0;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a<0n?-a:a};const lcm=(a,b)=>a*b/gcd(a,b);
const Q=[[1n]];for(let k=0;k<6;k++){const p=Q[k],r=Array(k+2).fill(0n);for(let j=0;j<p.length;j++){r[j]+=2n*BigInt(j+1)*p[j];r[j+1]+=BigInt(2*j-2*k-1)*p[j]}Q.push(r)}
const pow2=n=>2n**BigInt(n);
for(const [ii,jj] of pairs){const i=BigInt(ii),j=BigInt(jj),d=18;let H=1n;for(let r=1;r<d;r++)H=lcm(H,BigInt(r));H*=lcm(i,j)**BigInt(d-1);
const mat=a=>Array.from({length:d},(_,r)=>Array.from({length:d},(_,q)=>r===q?H:r>q?H*((r-q)%2?1n:-1n)/(BigInt(r)*a**BigInt(r-q)):0n));
const mul=(A,B)=>Array.from({length:d},(_,r)=>Array.from({length:d},(_,q)=>{let v=0n;for(let s=q;s<=r;s++)v+=A[r][s]*B[s][q];return v}));
let A=mul(mat(i),mat(j)),B=mul(mat(j),mat(i));for(let k=0;k<=6;k++){let m=2*k+3,n=2**(k+1),num=0n;let z=(i-j)**2n,x=4n*i*j;for(let h=0;h<=k;h++)num+=Q[k][h]*x**BigInt(h)*z**BigInt(k-h);num*=i-j;
let den=(i*j)**BigInt(2*k+2),e=k*(k-1)/2-k;if(e>=0)num*=pow2(e);else den*=pow2(-e);if(num===0n)throw Error("zero lead");
for(let r=0;r<d;r++)for(let q=0;q<=r;q++){let diff=A[r][q]-B[r][q];if(r-q<m){if(diff!==0n)throw Error("below "+[ii,jj,k,r,q]);assertions++}if(r-q===m){let fac=1n;for(let t=1;t<=m;t++)fac*=BigInt(q+t);if(diff*fac*den!==H**BigInt(n)*num)throw Error("lead "+[ii,jj,k,r,q]);lead++}}if(m<d){rankchecks++;}if(k<6){const AA=mul(A,B),BB=mul(B,A);A=AA;B=BB}}}
let p="12",q="21";function counts(w,K){let mp=new Map([["",1n]]);for(const x of w){let old=[...mp];for(const [s,c] of old)if(s.length<K){let t=s+x;mp.set(t,(mp.get(t)||0n)+c)}}return mp}
for(let k=0;k<=6;k++){let a=counts(p,k+2),b=counts(q,k+2);let found=false;for(let len=0;len<=k+2;len++){for(let v=0;v<2**len;v++){let s=len?Array.from({length:len},(_,i)=>((v>>i)&1)?"2":"1").join(""):"";let delta=(a.get(s)||0n)-(b.get(s)||0n);if(len<k+2&&delta!==0n)throw Error("subseq");if(len===k+2&&delta!==0n)found=true;subseq++}}if(!found)throw Error("no subseq");[p,q]=[p+q,q+p]}
console.log({assertions,lead,rank_triangular_minor_cases:rankchecks,subseq,Q:Q.map(p=>p.map(String))});
```

## 6. Status and next real question

Portable scientific unit completed. Parent OPEN: seek upper bounds or stronger lower-bound families for the worst-case separation dimension on length-N binary words; investigate whether diagonal defect filtration predicts higher-depth non-recursive collisions, and retain full formula-class hypotheses. No general formula-size bound, native transfer, independent review, formal Result acceptance or Task completion. Independent source note is preserved and should not be rewritten. Original X6 spatial foundation special continuation is not taken; its deferred resource share remains.
