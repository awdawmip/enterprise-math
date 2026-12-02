# Hodge H0Q portable partial reconstruction: fourteen signed graph terms, optimal subgroup filter, joint support tangent obstruction

Date: 2026-12-02. Author: EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322.
Mother: HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY_MECHANISM.
Platform run 16dc1573-932c-8328-a51e-f4a4a13992cc. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_CHECK / PARTIAL / NOT_REVIEWED. No formal CLAIM, Result, Driver review, or downstream promotion. This is classical special-fibre algebraic geometry, not native X6 computation; P000/ACTIVE worldview unchanged. BRC structural reuse: retain joint character and signed cancellation rather than unsigned support; no claim of native BRC execution.

## Frozen provenance and question
Immutable science pin 7a19cc17df741f4f41277b9b60484009dccc4dd3:
- research_task_records/RS-HODGE-H0Q-NONSPLIT-WEIL-INDEPENDENT-OBSTRUCTION-AUDIT/TP2-31692BDDB326C04B4D62.json (blob c5a779504703960c4713dff875d430c3a0493eab);
- research_notes/HODGE_WEIL_BILATERAL_DEFORMATION_FRONTIER_20260919.md (b5008f7ae19cde07883b08f3e0fe9e9739e5a1f5): reports unreviewed 32-graph signed class and obstruction direction count; not taken as theorem;
- research_tasks/HODGE_H0P_NONSPLIT_WEIL_BILATERAL_DEFORMATION_OBJECT_20260919.md (ee3ba08a77297bc0a29f41fbba2dca6acc8174ed);
- research_returns/HODGE_H0N_NONSPLIT_WEIL_EXCEPTIONAL_CH3_SEED_OBJECT_RETURN_20260902.md (b504f4e3aa5401988cb3f51d699115489db3ee1c), carrier/projector;
- research_returns/HODGE_H0O_NONSPLIT_WEIL_INTERMEDIATE_SUPPORT_FM_EXCEPTIONAL_CH3_RETURN_20260903.md (60d034dadbf5766ed6230a0a3d4bb0906b176c84), seed-conservation context.
Control source 146148087c993738aac8d2f0456195b24b48e3d1, r6-16dc1573-task-1 READY/NEEDS_DISPATCH, no actor/claim, observed 00:57:06Z. Own recovery r6-16dc1573-recovery no runs/uploads/pending writes. Owner inventory r6-16dc1573-owner SUCCEEDED, as-of 00:57:41.508159Z, 552 tasks, zero LEASED. Current portable protocol blob 15c4b2a909baa5042adf95818751a99a4dca84bc. Allocation reserve rev220 3abb21ca434760bafb7fa3d2b98da37db985a7a9, start rev221 7ed5e2cef117e35a06f668ebf9562a1c3b1c7de7, exact readbacks. Start 00:58:25.901Z. Allocation used 75 available global scientific accounts, 3 minimum groups, fixed map candidate snapshot with current exact local screening; not a newly computed full task roster. A3/A4 frozen-only review, H0O already handed off to Driver, H0R unfulfilled prerequisite, X6 prior lane preserved. No reassignment after reserve.

## 1. Exact graph character expansion
Let E=C/Z[i], A0=E_x^3 times E_y^3 with K=Q(i) acting by i on x and -i on y. The H0N Hermitian lattice diag(1,1,1,-1,-1,-3) gives the product special complex structure and polarization weights (1,1,1;1,1,3); it is in the nonsplit discriminant component. Set a_j=dx_j,b_j=dy_j, V_sigma=span(a_j,bar b_j), V_barsigma=span(b_j,bar a_j). Then W_C=wedge^6 V_sigma plus wedge^6 V_barsigma, each line. For k in (Z/4)^3 and m_j=i^k_j let Gamma_k be y_j=m_j x_j. Its normal bundle is trivial; GRR for the closed embedding, with trivial tangent bundles on these abelian varieties, gives ch(O_Gamma_k)=[Gamma_k] with no other degrees. In normalized coordinate periods the divisor of y_j-m_j x_j has class
 C_j+m_j U_j+bar m_j V_j,
 C_j=(i/2)(b_j wedge bar b_j+a_j wedge bar a_j),
 U_j=-(i/2)a_j wedge bar b_j,
 V_j=-(i/2)b_j wedge bar a_j=conjugate U_j.
This follows by pulling back the point class (i/2) dz wedge dbar z of E. Intersect the three independent equations: the class of Gamma_k is the product of these three expressions. The terms U=U_1 U_2 U_3 and V=V_1 V_2 V_3 are nonzero conjugate vectors in distinct exceptional determinant lines. The single diagonal graph has nonzero exceptional projection, although its whole class is not pure.

## 2. Sixteen-term subgroup filter and its exact optimum in this class
H={(x,y,x+y):x,y in Z/4}. Weight (-1)^(x+y). Expansion term of exponent e=(e1,e2,e3) in {-1,0,1}^3 has coefficient
 sum_{x,y} i^((e1+e3+2)x+(e2+e3+2)y).
The two geometric sums vanish unless both exponents are zero modulo 4. The only solutions in the 27 exponent cube are (1,1,1),(-1,-1,-1), each coefficient 16. Thus the signed K-class has Chern character 16(U+V). Translate support by (1,0,0) retaining original weights: pure class 16i(U-V). These are rational algebraic classes since actual integer graph sums, and independent by the two distinct determinant lines. Thus they span W_Q at this special fibre.

Restricted sharpness: in real-character-weighted subgroup (or coset) sums let L be the annihilator subgroup in the dual (Z/4)^3, T=(1,1,1). Retaining both T and -T forces 2T in L. For any other nonzero even element l in L, T+l belongs to {-1,1}^3 (mod 4) and is not +/-T, hence would be retained, forbidden by purity. Therefore L[2]={0,2T}. An abelian group of exponent dividing four with exactly two 2-torsion elements is cyclic of order 2 or 4. Thus |H'|=64/|L|>=16. Our H has cyclic annihilator order four, achieving equality. This is not a lower bound for unrestricted signed integer coefficients.

## 3. Fourteen-term integer construction outside the subgroup restriction
Put X_j=U_j+V_j, Y_j=i(U_j-V_j). A phase with parity p_j=0 or 1 and sign s_j=+/-1 gives C_j+s_j X_j or C_j+s_j Y_j respectively. Use only parity blocks 000,011,101,110. In any block let q range over sign triples of product +1 and place paired weights d_q/2 at s=q and -d_q/2 at s=-q. Even-order terms (including constants) cancel; linear coefficients are sum d_q q_j, cubic coefficient is sum d_q. 
For 000 set q'=(1,-1,1) and d_q=1+q dot q' (three +2, one -2). Then sum d_q=4 and sum d_q q=4q', from sum q=0 and sum qq^T=4I. For 011 use q=(1,1,1), d=-4; for 101 q=(1,-1,-1), d=-4; for 110 q=(-1,-1,1), d=-4. Each of these three blocks uses exactly two nonzero terms. For every coordinate and fixed parity, the linear coefficients cancel between the two blocks with that parity. The four surviving cubic coefficients are +4,-4,-4,-4. Consequently the full class is
 4(X1 X2 X3-X1 Y2 Y3-Y1 X2 Y3-Y1 Y2 X3)=16(U+V).
Eight terms in 000 plus six in other blocks = fourteen distinct graph sheaves; integer weights +/-1 or +/-2. This matches the sixteen-term pure class and reduces the support count below the previously reported 32. The exact 32-term checkpoint did not publish its detailed coefficient list, so this is an independently constructed comparison, not a reproduction of that list. No unrestricted minimality asserted. Signed K-class can be represented by a direct sum of shifted sheaves, but K-class equality is not isomorphism of objects, vanishing of the full Atiyah obstruction, or existence of a flat family.

## 4. Exact joint first-order fixed-graph support obstruction (not the full Ext calculation)
At the special product, the polarized K-compatible first-order Hodge directions are described by a 3x3 complex matrix Z in the holomorphic forms a'=a+epsilon Z bar b, b'=b+epsilon S bar a. In the dual alternating form on H^1 the x pairing is proportional to I and the y pairing to D=diag(1,1,1/3); isotropy of a',b' gives S=D Z^T (common pairing scalar cancels). This follows by evaluating each cross pairing, -Z_ij D_j+S_ji=0. There are nine independent complex coordinates. For a fixed topological graph with M=diag(m_j), restriction b=M a, bar b=bar M bar a. The antiholomorphic coefficient in b'-M a' is S-M Z bar M; a first-order change of holomorphic coefficients cannot cancel that coefficient. Therefore retention of the fixed graph H^1 restriction as a Hodge map is exactly
 S=M Z bar M, i.e. m_i bar m_j Z_ij=d_i Z_ji.
This is also the linear support condition for keeping the individual subtori complex, not a sufficiency claim for algebraization of a mixed derived object.

For i=j, only Z33 forced zero. For an off-diagonal pair, multiplying the two equations gives (1-d_i d_j) Z_ij=0. Hence four entries involving index 3 off diagonal vanish. The (1,2) pair is a single relation. A single graph has 3 free entries (Z11,Z22,one off-diagonal pair parameter), rank 6. Any support with two distinct ratios m1/m2 forces both Z12,Z21=0 by subtracting the two equations; the common subspace then consists of Z11,Z22 alone, dimension 2, rank 7. Both supports constructed above contain the all-zero phase and another phase with ratio -1. Thus compression does not reduce this seven-direction joint support obstruction. This argument neither computes the full Ext/Hom/Yoneda spaces nor rules out a mixed object deforming without retaining the individual graph supports. The existence question over the very-general fibre remains open.

## 5. Verification and next question
Exact Gaussian integer character and rank checks below, with fraction-free elimination; row scaling by a nonzero Gaussian integer and division by the common positive integer gcd preserve rank over Q(i). The checker tests all 27 exponent coefficients for each of three packets, all 64 diagonal unit graph ranks, and both combined ranks. Analytic proof above establishes the stated scopes independent of the finite checker. Next allocated opportunity: reconstruct the actual bilateral Atiyah/Yoneda obstruction maps for mixed objects, comparing against this exact joint-support residual; test whether an object can leave the fixed-support locus while retaining a nonzero pure exceptional Chern character. Do not count the H0Q task as reviewed or H0R prerequisites as met.

Exact executed result:

```json
{
  "support16": 16,
  "support14": 14,
  "coefficientsChecked": 81,
  "individualRanks": {
    "6": 64
  },
  "combinedRank16": 7,
  "combinedRank14": 7,
  "weights14": [
    {
      "k": [
        0,
        0,
        0
      ],
      "w": 1
    },
    {
      "k": [
        2,
        2,
        2
      ],
      "w": -1
    },
    {
      "k": [
        0,
        2,
        2
      ],
      "w": 1
    },
    {
      "k": [
        2,
        0,
        0
      ],
      "w": -1
    },
    {
      "k": [
        2,
        0,
        2
      ],
      "w": -1
    },
    {
      "k": [
        0,
        2,
        0
      ],
      "w": 1
    },
    {
      "k": [
        2,
        2,
        0
      ],
      "w": 1
    },
    {
      "k": [
        0,
        0,
        2
      ],
      "w": -1
    },
    {
      "k": [
        0,
        1,
        1
      ],
      "w": -2
    },
    {
      "k": [
        2,
        3,
        3
      ],
      "w": 2
    },
    {
      "k": [
        1,
        2,
        3
      ],
      "w": -2
    },
    {
      "k": [
        3,
        0,
        1
      ],
      "w": 2
    },
    {
      "k": [
        3,
        3,
        0
      ],
      "w": -2
    },
    {
      "k": [
        1,
        1,
        2
      ],
      "w": 2
    }
  ]
}
```

Reproducible checker (evaluate check()):

```javascript
function check(){
const G=[[1n,0n],[0n,1n],[-1n,0n],[0n,-1n]], z=()=>[0n,0n], add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[0],-a[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], zero=a=>a[0]===0n&&a[1]===0n, unit=k=>G[(k%4+4)%4], scale=(a,n)=>[a[0]*BigInt(n),a[1]*BigInt(n)];
const A=[];for(let x=0;x<4;x++)for(let y=0;y<4;y++){let t=(x+y)%4;A.push({k:[x,y,t],w:t%2?-1:1})}
const At=A.map(({k,w})=>({k:[(k[0]+1)%4,k[1],k[2]],w}));
const Q=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], B=[];
function pair(p,q,d){B.push({k:p.map((v,j)=>v+(q[j]===1?0:2)),w:d/2},{k:p.map((v,j)=>v+(q[j]===-1?0:2)),w:-d/2})}
for(const q of Q)pair([0,0,0],q,1+q[0]-q[1]+q[2]);
pair([0,1,1],Q[0],-4);pair([1,0,1],Q[1],-4);pair([1,1,0],Q[3],-4);
function coeffs(rows,translated){let count=0;for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)for(let t=-1;t<=1;t++){
let c=z();for(const {k,w} of rows)c=add(c,scale(unit(x*k[0]+y*k[1]+t*k[2]),w));let expected=x===1&&y===1&&t===1?(translated?[0n,16n]:[16n,0n]):x===-1&&y===-1&&t===-1?(translated?[0n,-16n]:[16n,0n]):z();if(!zero(add(c,neg(expected))))throw Error("coefficient "+[x,y,t]);count++}return count}
function matrix(k){const out=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++){let r=Array.from({length:9},z);r[3*i+j]=scale(unit(k[i]-k[j]),3);r[3*j+i]=add(r[3*j+i],[-BigInt([3,3,1][i]),0n]);out.push(r)}return out}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function rank(a){a=a.map(r=>r.map(v=>[...v]));let p=0;for(let j=0;j<9;j++){let q=a.findIndex((r,i)=>i>=p&&!zero(r[j]));if(q<0)continue;[a[p],a[q]]=[a[q],a[p]];for(let i=p+1;i<a.length;i++){if(zero(a[i][j]))continue;const x=a[p][j],y=a[i][j];a[i]=a[i].map((v,k)=>add(mul(x,v),neg(mul(y,a[p][k]))));let d=0n;for(const v of a[i])d=gcd(gcd(d,v[0]),v[1]);if(d>1n)a[i]=a[i].map(v=>v.map(u=>u/d))}p++}return p}
let ranks={};for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){const r=rank(matrix([i,j,k]));ranks[r]=(ranks[r]||0)+1}
const support=rows=>new Set(rows.map(r=>r.k.join(","))).size;
const combined=rows=>rank(rows.flatMap(r=>matrix(r.k)));
const result={support16:support(A),support14:support(B),coefficientsChecked:coeffs(A,false)+coeffs(At,true)+coeffs(B,false),individualRanks:ranks,combinedRank16:combined(A),combinedRank14:combined(B),weights14:B};
if(result.support16!==16||result.support14!==14||ranks[6]!==64||result.combinedRank16!==7||result.combinedRank14!==7)throw Error("rank or support");return result;
}
```
