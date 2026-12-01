# OAI116: diagonal polynomial jets, exact observer separation, and the 1221/2112 lifting threshold

Author: EM-DIRECT-0C386E; RA-B82240E8488EF5A1DA5186C4. TASK_RESEARCH / independent PORTABLE, author checked, NOT_REVIEWED, NOT_ADMITTED. No formal claim, Result, or native BRC computation. External characteristic-zero model only. P000 and frozen inputs unchanged.

## Inputs and frontier

- Source task publication: enterprise-math@7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-OAI7-116-A-20261007-6F2A81/TP2-2F98D558CBBC7F200E7D.json; taskbook research_tasks/RS-OAI7-116-A-20261007-6F2A81.md (blob 0e8a8f5af474608a3c16bb2634e354c029a292f8). C/E taskbooks at the same commit specify the ordered subsequence interface.
- Frozen openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/construction.tex (blob 0abc841a6a0263f050c93ea926cc6c0cece05e53), introduction.tex (blob bbbfbd3ff0bf7ed812cf20d23734ed9dac4bc4d6).
- Frozen existing ordered-subsequence BRC candidate: enterprise-math@bed9964bd6a31dc926e67f759dac66bd83797342:research_notes/chatgpt_direct/20261007_residual_algebra_patch_7c2e8a/NOTE.md. Reuse its C_h concatenation identity and 1221/2112 witness at the stated external interface; this is not a new native BRC execution.
- Current rules read: MOTHER_PROBLEM_EQUAL_SHARE.md, PORTABLE_RESEARCH_PROTOCOL.md, RESEARCH_CONTINUATION_PROTOCOL.md, research_method.json, global entry and P000_STARTUP.json / worldview. Exact prior Result beyond the listed frozen frontier was not established: source search OAI116 returned no results, live owner query is still WAITING_RESOURCE / EVENT_READ_CONTROL_BUSY. Own recovery r1-d1c9a55f-own-recovery returned no own runs/uploads/pending writes. Work is independent and does not alter any shared task.

## 1. Reused intertwining and a new polynomial diagonal lemma

Let F have characteristic zero, i a positive integer, and T_i(r,q)=(-1)^(r-q-1)/(r i^(r-q)) for 0<=q<r<d, zero otherwise. Expansion of 1/(z+i) and formal termwise integration gives pi_d J_i=T_i pi_d; rightmost letter acts first. Constants are scalar identities; source's special n=s=1 tuple [1] is separate from these strictly triangular matrices.

For w=i_1...i_k, k>=1, and 0<=q<q+m<d, entries vanish when m<k. For m>=k, put h=m-k and D(q,m)=product_{a=1}^m(q+a). Write the successive right-to-left jumps as ell_1,...,ell_k>=1, sum ell_j=m, with t_j=sum_{v<=j}ell_v. Then

D(q,m) T_w(q+m,q)
 = (-1)^h sum_{ell_1+...+ell_k=m,ell>=1}
    [ product_{j=1}^k i_{k+1-j}^(-ell_j) ]
    [ product_{1<=a<=m, a not in {t_1,...,t_k}} (q+a) ].

Proof: expand matrix product over increasing intermediate indices q+t_j. Each denominator has exactly the k factors q+t_j, each sign is (-1)^(ell_j-1); multiplying by D cancels the denominators, leaving h linear factors. All terms are present, since the intermediate indices lie between q and q+m. Thus the normalized m-th subdiagonal is a polynomial in q of degree <=h. The same is true for any homogeneous polynomial f of word length k. Its complete matrix is determined by the first min(h+1,d-m) entries of each subdiagonal m>=k, using interpolation if d-m>h+1. In particular the dimension of the linear image of homogeneous length k is at most sum_{m=k}^{d-1} min(m-k+1,d-m), equal to floor((d-k+1)^2/4). The lower-degree terms are zero and all diagonal entries vanish. This is an observer reduction, not a new formula-size hitting bound.

## 2. First column is strictly weaker than full matrix

Let d=5 and f=x_1^2-4x_1x_2+2x_2x_1. Exact evaluation gives f(T)e_0=0, but f(T)=-(1/48)E_{4,1}, using zero-based matrix indices. To check, multiply every T_i by H=192 (lcm(1,2,3,4)*2^4). The first-column rows 2,3,4 of H^2[T_1^2,T_1T_2,T_2T_1,T_2^2] are respectively
[18432,9216,9216,4608],
[-18432,-7680,-6144,-2304],
[16896,6144,3840,1056].
Their dot products with (1,-4,2,0) vanish. Direct multiplication gives the sole nonzero entry -768 at (4,1), i.e. -768/192^2=-1/48. Since T_1e_0 has e_1 coefficient 1, f(T)T_1e_0=-(1/48)e_4. Thus first-column equality is stable under left multiplication of the difference but NOT under arbitrary right continuation. The full matrix kernel is a two-sided ideal. The source theorem's guaranteed dimension for its promised formula class is not contradicted by this d=5 example.

## 3. Exact rank of the basic commutator and the lifted old residual witness

Let a=1/i, b=1/j, i,j distinct positive integers. Conjugate T_i by diag(r!) so the coefficient of the m-th subdiagonal is (-1)^(m-1) a^m product_{v=1}^{m-1}(q+v). Let S be the lower shift and N the column index. In this factorial basis, M_a=a S-a^2 S^2(N+1)+a^3 S^3(N+1)(N+2)+...; a term S^r F(N) acts on e_q as F(q)e_(q+r) when retained.

For C=[M_a,M_b]=M_a M_b-M_b M_a, its subdiagonals below 3 vanish; its third is c=ab(b-a), independent of q, and fourth is -2c(a+b)(q+2). This follows by expanding pairs of jumps with total 2,3,4, or applying the diagonal lemma. Consequently rank([T_i,T_j])=max(d-3,0): for d>=4 a nonzero leading subdiagonal yields a triangular (d-3)x(d-3) minor, with all first three rows zero and last three columns zero. This proves exact detection of the order swap for d>=4.

Now preserve the old C_h ordered-subsequence witness P=ijji,Q=jiij (old 1221/2112). Define the external lift U(P)=product_{letters i of P in order}(I+T_i). Distributivity gives U(P)=sum_{|w|<d} C_{d-1}(P)[w]T_w, including the empty word; any product of d strictly lower triangular matrices vanishes. Thus the subsequence-count concatenation homomorphism maps to this exact external matrix observer. It is not an injection on arbitrary truncated word data and does not establish a native state correspondence.

In factorial basis let A=I+M_a, B=I+M_b. The difference ABBA-BAAB=[AB,BA]=[C,AB] because BA=AB-C. AB has first subdiagonal a+b and second F(q)=-(a^2+b^2)(q+1)+ab. C starts on third subdiagonal. Their fourth subdiagonal commutator vanishes (constant shift coefficients commute), so difference first possibly occurs on fifth. Its fifth subdiagonal is the sum of [C_3,(AB)_2] and [C_4,(AB)_1], equal to
c[F(q)-F(q+3)] + (a+b)[-2c(a+b)(q+3)+2c(a+b)(q+2)]
= c[(a^2+b^2)-4ab].
This is nonzero for distinct rational a,b>0 because a/b would otherwise be 2+-sqrt(3). Undoing conjugation yields exact fifth subdiagonal
(T_lift(P)-T_lift(Q))(q+5,q)
= (i-j)(i^2+j^2-4ij)/(i^4 j^4 product_{v=1}^5(q+v)).
Hence U(P)=U(Q) for d<=5, and rank(U(P)-U(Q))=d-5 for d>=6. In particular 1221/2112, already distinct in the third subsequence layer of the frozen BRC patch, is not detected by this matrix lift before dimension 6; at d=6 entry (5,0)=1/640. No third-order native claim follows. This is an exact dimension threshold for this family, not a uniform bound for all words.

## 4. Executed reproducible finite regression

Executed in code-mode JS with BigInt, no floating comparisons. Dimensions 4..10, i,j in {1,2,3}, i!=j: 924 basic commutator assertions and 1140 lifted residual assertions. 273 word/dimension instances (all words of length 1..3 on 3 letters for each d), 525 finite-difference assertions for the polynomial diagonal lemma. All passed. Separate d=5 matrix computation gave the f witness above; separate d=2..10 run for 1221/2112 gave zero at 2..5 and first nonzero 1/640 at d=6. These are same-author regressions; unbounded conclusions follow from the algebraic proof.

Reproduction code (no dependencies; all calculations exact):
```js
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
let comm=0,path=0,interpolation=0,words=0;const range=n=>Array.from({length:n},(_,i)=>i);
for(const d of [4,5,6,7,8,9,10]){
 let H=1n;for(let r=1;r<d;r++)H=H*BigInt(r)/gcd(H,BigInt(r));H*=6n**BigInt(d-1);
 const I=range(d).map(r=>range(d).map(q=>r===q?1n:0n));
 const M=(i,u=false)=>range(d).map(r=>range(d).map(q=>r>q?H*((r-q)%2?1n:-1n)/(BigInt(r)*BigInt(i)**BigInt(r-q)):r===q&&u?H:0n));
 const mul=(A,B)=>A.map(row=>range(d).map(j=>row.reduce((v,x,k)=>v+x*B[k][j],0n)));
 const W=(w,u)=>w.reduce((A,i)=>mul(A,M(i,u)),I);
 const factprod=(q,m)=>range(m).reduce((v,i)=>v*BigInt(q+i+1),1n);
 for(let i=1;i<=3;i++)for(let j=1;j<=3;j++)if(i!==j){
  let A=W([i,j],false),B=W([j,i],false),P=W([i,j,j,i],true),Q=W([j,i,i,j],true);
  for(let q=0;q<d;q++)for(let r=q;r<d;r++){let m=r-q;
   if(m<3){if(A[r][q]!==B[r][q])throw Error("comm below");comm++}
   else if(m===3){if((A[r][q]-B[r][q])*factprod(q,m)*BigInt(i*i*j*j)!==H**2n*BigInt(i-j))throw Error("comm lead");comm++}
   if(m<5){if(P[r][q]!==Q[r][q])throw Error("path below");path++}
   else if(m===5){if((P[r][q]-Q[r][q])*factprod(q,m)*BigInt(i**4*j**4)!==H**4n*BigInt((i-j)*(i*i+j*j-4*i*j)))throw Error("path lead");path++}
  }
 }
 for(let k=1;k<=3;k++)for(let idx=0;idx<3**k;idx++){let w=range(k).map(j=>1+Math.floor(idx/3**j)%3);let A=W(w,false);words++;
  for(let m=k;m<d;m++){let h=m-k;let v=range(d-m).map(q=>A[q+m][q]*factprod(q,m));
   if(v.length>h+1){let a=v;for(let j=0;j<=h;j++)a=a.slice(1).map((x,i)=>x-a[i]);if(a.some(x=>x!==0n))throw Error("interpolation");interpolation++}
  }
 }
 if(d===5){let A=W([1,1],false),B=W([1,2],false),C=W([2,1],false);for(let r=0;r<d;r++)for(let q=0;q<d;q++){let x=A[r][q]-4n*B[r][q]+2n*C[r][q];if(r===4&&q===1?48n*x!==-H**2n:x!==0n)throw Error("column witness")}}
}
console.log({comm,path,words,interpolation}); // 924,1140,273,525
```

## 5. Next question

Find the least dimension d separating the external matrix lift for all subsequence-distinct words in a fixed length alphabet class, or a lower bound from the polynomial diagonal ranks. Distinguish universal formula-size hitting from first-column future safety. For a native transfer, supply the actual typed BRC observer map and future operation language; no classical matrix computation has been labeled native. No independent review or formal Task completion.
