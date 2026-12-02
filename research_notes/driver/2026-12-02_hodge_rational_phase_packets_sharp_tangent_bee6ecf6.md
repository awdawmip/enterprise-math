# Sharp fixed-graph tangent bound and rational-phase pure Weil packets
2026-12-02. Author: EM-DVR-DEBB5E, existing RA-F4BCAF5C06964965C91555CF, own informed Driver lane, PORTABLE; author derivation and exact arithmetic checks, not independent decisive review or native Result. Mother HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY_MECHANISM. Classical external complex abelian geometry; P000 unchanged, no claim of native BRC calculation. This extends, not overwrites, the restricted Gaussian-unit results; no formal task claim, promotion, or mother closure.

## Source and precise delta
- Selected frozen frontier: 4865ff715dd9a07762281aa1d59d9f483b0c2e78:research_notes/driver/2026-12-02_portfolio_e37119/hodge.md, blob 58b1eea59931931c3f3777ef7ae13538c96de4c7. Prior Codex portfolio author's arbitrary rational graph norm obstruction and common tangent dimension 2 for pure packets of the four Gaussian units are retained.
- Exact H0Q source: ce89c4f13636335f2f9fa1e9331bc0c5d8d6e497:research_notes/portable_direct/2026-12-02_r6_hodge_h0q_fourteen_graph_character_filter_16dc1573.md, blob ae5da608e8219a6a0b44cc1799fa6dafa1d82d62, EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322, graph classes and joint support computation. Its 14/16-term Gaussian-unit packets have common tangent 2; their claims stay intact. Here allowing rational unit phases improves dimension to the sharp bound 3, at 15 terms per basis class.
- H0M frozen q=3 remains distinct from q=7 comparison. No use of withdrawn split-eightfold algebraicity claim. Prior context disclosed; this is not an independent audit of our own earlier Hodge work.
- Allocation reserve commit 1ac3087f2bed212e75c8023801fdeee7ca36fc7f rev419; start 4e3bca034cfdc13956843c629b4dafc4922a36a6 rev421, both exact readback. Science started 11:01:30.929Z. Existing H0O flow request FAILED DRIVER_FLOW_CURRENT_PUBLICATION_REQUIRED; no replay or formal mutation. Portable work does not alter that disposition.

## 1. Sharp dimension theorem for every rational graph
Use E=C/Z[i], A0=E_x^3 x E_y^3, opposite K=Q(i) actions and polarization weights (1,1,1;1,1,q), q positive integer. D=diag(1,1,1/q). A polarized K-compatible first-order change has a'=a+epsilon Z bar b, b'=b+epsilon D Z^t bar a, with Z in M_3(C). A fixed rational graph b=B a, B in M_3(Q(i)), has first-order support/Hodge condition
    D Z^t = B Z bar B.
This is the precise source equation, not the entire derived-object deformation obstruction. No invertibility assumption on B is needed.

Set F=D^(-1/2)B and Z=W D^(-1/2). The equation becomes W^t=F W bar F. Write an ordinary classical singular value decomposition F=U Sigma V*, with U,V unitary and Sigma=diag(sigma_i)>=0. Substitute W=V Y U^t. Since U^t bar U=I, the equation is exactly
    Y^t=Sigma Y Sigma.
For each i the diagonal coordinate is free iff sigma_i=1. For each i<j the two equations are Y_ji=sigma_i sigma_j Y_ij and Y_ij=sigma_i sigma_j Y_ji. They leave one free complex coordinate iff sigma_i sigma_j=1, and zero otherwise (including singular values zero). Hence, with H=B*D^(-1)B,
    dim_C T_B = #{i:sigma_i=1} + #{i<j:sigma_i sigma_j=1}
              = nullity(H-I) + nullity(wedge^2 H-I).
The latter gives two 3x3 exact rational Gaussian matrices instead of a 9x9 system. The exterior-square matrix uses ordinary 2x2 minors in the pair basis (12,13,23). No floating SVD is required for the exact certificate.

If q is NOT a Q(i)-norm, three unit singular values would force det H=q N(det B)=1, impossible; the same forbids exactly one unit and a reciprocal pair of the other two. If exactly two singular values are 1, dimension is 3. If exactly one is 1, dimension is 1. If none is 1, at most two of the three pairs are reciprocal (three would force all singular values 1). Thus dim T_B<=3, with equality iff exactly two singular values equal 1. B=I attains equality. For singular B the determinant argument still holds (det H=0); the dimension formula applies unchanged. Every nonempty graph packet's common fixed-support tangent is contained in any constituent's T_B, so dimension <=3 for nonsplit q. In split/norm q, dimension <=6, attained by diag(1,1,t) with N(t)=1/q, when H=I. For q=3,7, the nonnorm claim follows from odd valuation at the respective inert prime. For q=5 take t=(1+2i)/5.

All dimensions 0,1,2,3 occur even for invertible B in q=3,7. B=2I, diag(1,2,2), I give 0,1,3. For 2 use block diag(M,1/q), M=[[a,-bar b],[b,bar a]], with N(a)+N(b)=q: for 3 use (a,b)=(1+i,1); for 7 use (2+i,1+i). Then H=diag(q,q,1/q), two reciprocal pairs, no unit. This also shows the off-diagonal branch of the formula is essential.

## 2. Explicit pure Weil packet with sharp common dimension 3
The source H0Q uses C_j=(i/2)(b_j wedge bar b_j+a_j wedge bar a_j), U_j=-(i/2)a_j wedge bar b_j, V_j=conjugate U_j, and pure lines U=U1 U2 U3 and V=V1 V2 V3. For a rational Gaussian phase m with N(m)=1, its normalized elliptic graph class still equals C_j+m U_j+bar m V_j: pull back the point class by f(x,y)=d y-c x with m=c/d and divide by N(d). If c,d coprime Gaussian integers, the kernel is connected by Bezout (the map is split surjective); it is exactly the graph subtorus. For m=(3+4i)/5=(2+i)/(2-i) the denominator norm is 5 and c,d are coprime. For the other four phases denominators are units. Hence all normalized graph products are rational algebraic cycle classes; actual integral classes differ by a factor 25 for the last u row and factor 1 otherwise.

Use graphs B=diag(u,u,v), with
    u in [1,-1,i,-i,(3+4i)/5],
    v in [1,i,-1].
Give their NORMALIZED product classes the following signed integer weights (rows u, columns v):
    -6   24  -18
     9   -6   -3
   -24   36  -12
    -4   -4    8
    25  -50   25
Equivalently an actual integral cycle is obtained by multiplying the first four rows by 25 and leaving the last row unchanged, giving 25 times the normalized packet. All 15 terms are nonzero.

Proof of purity: write p=(1/4,1/4,-1/4,-1/4,0), r=(-1/2,1/8,-3/4,1/12,25/24), p'=(1/2,0,-1/2), r'=(-1/2,1,-1/2). For the u grid the Laurent moments of p vanish in degrees -1,0,1 and equal 1 in degrees +/-2; those of r vanish in -1,0,1 and equal +/-i in degrees +/-2. For the v grid p' moments are 1 at +/-1 and 0 at 0, while r' moments are +/-i at +/-1 and 0 at 0. These follow directly by substitution, in particular ((3+4i)/5)^2=(-7+24i)/25. The displayed weight matrix equals 48(pp'^t-rr'^t). Thus its Laurent moment at (k,l) is 96 when (k,l)=(2,1) or (-2,-1), zero for all other k=-2..2,l=-1..1. In the three-factor expansion k=e1+e2, l=e3, where each e_j belongs to {-1,0,1}. Only (e1,e2,e3)=(1,1,1),(-1,-1,-1) survive, each coefficient 96. The packet is exactly 96(U+V). Translating all v by i gives 96i(U-V); both classes rational algebraic, independent since U,V lie on distinct determinant lines. The union of the two 15-term supports has 20 distinct graphs.

For every constituent, F=diag(u,u,sqrt(q)v), singular values (1,1,sqrt(q)). Directly, the entries meeting index 3 vanish for q>1: Z33 forced zero and each off-diagonal pair meeting 3 has 1-d_i d_3 !=0. The upper 2x2 equation is Z^t=Z since both phases equal u and N(u)=1. Therefore ALL the constituents of BOTH packets share the identical 3-complex-dimensional tangent
    {Z : upper 2x2 block symmetric, all third row/column zero}.
This attains the arbitrary rational-graph upper bound for nonsplit q=3,7. It is strictly larger than the dimension-2 bound for pure packets restricted to the four Gaussian units. The old theorem was correct on its restricted domain; it is not valid to extend that bound to arbitrary Gaussian rational unit phases. This provides an explicit positive boundary case without changing the nonsplit H0M input. In particular the earlier obstruction at E33 survives: neither packet retains it. This is a tangent-space result on fixed support and a special-fiber algebraic class. It does not construct an object with vanishing full Atiyah obstruction in nine directions, a deformation over the very-general fiber, a formal Hodge result, or an unconditional Hodge conjecture proof. Actual mixed derived-object deformations could leave all these individual graph supports; they remain open. No minimal packet-size assertion.

## 3. Executed exact validation
3200 Gaussian rational matrices (400 for each q=1,2,3,5,7,11,13,15; include diagonal and singular strata), exact Gaussian-integer elimination on the 9x9 operator versus two 3x3 kernels: 0 discrepancies. Deterministic LCG initial state 827461. Nonnorm q=3,7,11,15 largest sampled dimension 3. Explicit q=3,7 examples dimensions [0,1,2,3] and split q=5 dimension 6. Two packet checks: all 54 exponent coefficients exact, zero discrepancies. Scaled by 25 to clear the only possible denominators, four nonzero coefficients were 2400,2400,-2400i,2400i, on the respective conjugate lines. These finite checks are supplementary; the theorem and construction above prove the claimed scope.

Executable no-IO JavaScript reproducer (BigInt, no floating arithmetic in rank/moments):
```javascript
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],sc=(a,s)=>[a[0]*s,a[1]*s],zero=a=>a[0]===0n&&a[1]===0n,abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
const normRow=row=>{let g=0n;for(const a of row)for(const x of a)g=gcd(g,x);return g>1n?row.map(a=>[a[0]/g,a[1]/g]):row};
function rank(a){a=a.map(row=>row.map(z=>z.slice()));let r=0;for(let j=0;j<a[0].length&&r<a.length;j++){let i=r;while(i<a.length&&zero(a[i][j]))i++;if(i===a.length)continue;[a[r],a[i]]=[a[i],a[r]];for(let k=r+1;k<a.length;k++){const z=a[k][j];if(!zero(z))a[k]=normRow(a[k].map((v,l)=>sub(mul(a[r][j],v),mul(z,a[r][l]))));}r++}return r}
const real=n=>[BigInt(n),0n],mat=fn=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>fn(i,j))),diag=a=>mat((i,j)=>real(i===j?a[i]:0)),pairs=[[0,1],[0,2],[1,2]];
function dims(B,h,q){h=BigInt(h);q=BigInt(q);const h2=h*h;const A=Array.from({length:9},(_,r)=>Array.from({length:9},(_,c)=>{const i=Math.floor(r/3),j=r%3,u=Math.floor(c/3),v=c%3;return sub(real(i===v&&j===u?(i===2?1n:q)*h2:0n),sc(mul(B[i][u],conj(B[v][j])),q));}));const G=mat((i,j)=>[0,1,2].reduce((a,k)=>add(a,sc(mul(conj(B[k][i]),B[k][j]),k===2?q:1n)),real(0)));const G1=mat((i,j)=>sub(G[i][j],real(i===j?h2:0n)));const W=mat((i,j)=>{let [u,v]=pairs[i],[s,t]=pairs[j];return sub(sub(mul(G[u][s],G[v][t]),mul(G[u][t],G[v][s])),real(i===j?h2*h2:0n))});return [9-rank(A),3-rank(G1),3-rank(W)]}
let count=0,bad=0,max=0,hist={};let s=827461;const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s};
for(const q of [1,2,3,5,7,11,13,15])for(let n=0;n<400;n++){const h=1+rand()%4,B=mat((i,j)=>{if(n%4===0&&i!==j)return real(0);if(n%4===1&&j===2)return real(0);return [BigInt(rand()%7)-3n,BigInt(rand()%7)-3n]});const d=dims(B,h,q);count++;if(d[0]!==d[1]+d[2])bad++;if([3,7,11,15].includes(q))max=Math.max(max,d[0]);hist[q]??={};hist[q][d[0]]=(hist[q][d[0]]??0)+1;}
let special=[];for(const [q,a,b] of [[3,[1n,1n],[1n,0n]],[7,[2n,1n],[1n,1n]]]){const B=mat((i,j)=>real(0));B[0][0]=sc(a,BigInt(q));B[0][1]=sc(neg(conj(b)),BigInt(q));B[1][0]=sc(b,BigInt(q));B[1][1]=sc(conj(a),BigInt(q));B[2][2]=real(1);special.push({q,zero:dims(diag([2,2,2]),1,q),one:dims(diag([1,2,2]),1,q),two:dims(B,q,q),three:dims(diag([1,1,1]),1,q)})}
const B5=diag([5,5,0]);B5[2][2]=[1n,2n];
const U=[[1n,0n,1n],[-1n,0n,1n],[0n,1n,1n],[0n,-1n,1n],[3n,4n,5n]],V=[[1n,0n,1n],[0n,1n,1n],[-1n,0n,1n]],W=[[-6n,24n,-18n],[9n,-6n,-3n],[-24n,36n,-12n],[-4n,-4n,8n],[25n,-50n,25n]];
const pow=(z,e)=>{let w=[1n,0n],a=e<0?conj(z):z;for(let i=0;i<Math.abs(e);i++)w=mul(w,a);return w};
let packetBad=0,packetCount=0,nonzero=[];
for(let translate=0;translate<2;translate++)for(let e1=-1;e1<=1;e1++)for(let e2=-1;e2<=1;e2++)for(let e3=-1;e3<=1;e3++){
 let r=[0n,0n];for(let j=0;j<5;j++)for(let k=0;k<3;k++){const a=U[j],b=translate?mul(V[k],[0n,1n]):V[k],p=e1+e2;r=add(r,sc(mul(pow(a,p),pow(b,e3)),W[j][k]*(25n/a[2]**BigInt(Math.abs(p)))));}
 let expect=e1===e2&&e2===e3&&e1!==0?(translate?[0n,2400n*BigInt(e1)]:[2400n,0n]):[0n,0n];if(r[0]!==expect[0]||r[1]!==expect[1])packetBad++;if(!zero(r))nonzero.push({translate,e:[e1,e2,e3],scaled:r.map(String)});packetCount++;
}
const result={count,bad,max,hist,special,q5:dims(B5,5,5),packetCount,packetBad,nonzero}; if(bad||packetBad)throw Error(JSON.stringify(result)); JSON.stringify(result);
```

## 4. Next scoped mathematical question
At a later allocated opportunity, determine whether a mixed derived object constructed from the rational-phase graph packet admits transverse deformation beyond Sym_2, in particular E33, by computing its actual Atiyah/Kodaira-Spencer and extension obstruction, rather than retaining individual supports. Compare the three-dimensional locus with the original two-dimensional unit locus. Native formal review/reference can cite this exact scoped source only after present publication/DA and contribution-independence checks. This note does not reopen or close H0O/H0P/H0Q, or grant H0R prerequisites. No new native follow-up or owner change is claimed.
