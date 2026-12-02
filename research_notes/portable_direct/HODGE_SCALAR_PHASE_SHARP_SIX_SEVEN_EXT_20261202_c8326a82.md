# H0Q: optimal six-graph scalar phase packet, seven-graph joint basis, and exact cross-Ext geometry

2026-12-02. Author: ChatGPT portable TASK_RESEARCH, worker 6aca19ad73b48191855f3936035e18f4, platform run c8326a82-39a8-8320-94a9-2ed5773ded8c. Native RA unconfirmed. Independent non-overwriting author derivation, not an independent formal audit, Task claim, Result or Review. Mother HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY_MECHANISM. Classical external complex abelian geometry; P000 and the ACTIVE worldview are unchanged. No native BRC run or physical transfer claimed.

## Frozen inputs and scope

- Highest selected frontier: a69bd9694307c52f9dfec3741ab4a949e9e6c5bc:research_notes/driver/2026-12-02_hodge_rational_phase_packets_sharp_tangent_bee6ecf6.md, verified blob 8ba8b7278b85583600b7675383fac515d9ea5c1e. Its 15-term normalized packets (20 union) and arbitrary rational-graph sharp tangent dimension 3 are retained.
- Exact H0Q source ce89c4f13636335f2f9fa1e9331bc0c5d8d6e497:research_notes/portable_direct/2026-12-02_r6_hodge_h0q_fourteen_graph_character_filter_16dc1573.md (14/16 Gaussian-unit terms, dimension 2). Frozen publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-HODGE-H0Q-NONSPLIT-WEIL-INDEPENDENT-OBSTRUCTION-AUDIT/TP2-31692BDDB326C04B4D62.json, blob c5a779504703960c4713dff875d430c3a0493eab, is a scope locator, not a CLAIM. In particular no claim to fulfill the formal independent audit.
- Reserve 2cfd10f42ac0e581173eac8e1cba2d911daa755f; start b9cd2c82763263553427858837d326cf612d3980, both immutable ledger bytes verified; service score before 2, 75 available global accounts, 75 prior durable frontier candidate locators. Start 13:22:04.874Z. Owner read c8326a82-owner-read-valid SUCCEEDED, snapshot INV-7bdf6973f7ce849043d6cf5a642c04b9 as of 13:23:18.546578Z, total 552, RUNNING filter empty. No native mutation or role adoption. Prior own ledger run YIELDED, no active/recovery entry.
- P000 V5, X6/time, joint preservation, residual fidelity and account ACTIVE worldview read as current normative context; frozen classical q=3 and separately q=7 models are not repinned. Retain signed graph identities and coefficients, not unsigned counts.

## 1. Scalar-phase packet construction

Let E=C/Z[i], A0=E_x^3 times E_y^3, opposite K=Q(i) actions and polarization weights (1,1,1;1,1,q), q=3 or 7 (the latter only comparison). For u=c/d in Q(i), |u|=1, coprime Gaussian c,d, use the connected graph subtorus G_u parameterized by (x,y)=(d t,c t) for t in E^3. The word graph is rational-slope; y=u x is a tangent equation, not necessarily a single-valued map E->E. Bezout gives a Gaussian unimodular coordinate change completing the primitive pair (d,c). The kernel of (x,y)->d y-c x is exactly this subtorus. Its graph class has the product formula
  [G_u]=N(d)^3 product_{j=1}^3 (C_j+u U_j+bar u V_j),
with the same C_j,U_j,V_j as the frozen H0Q source. Indeed pull back the point class on each E by d y_j-c x_j and factor N(d); the three equations meet transversely. The tangent bundles of A0 and G_u are trivial, so GRR gives ch(O_Gu)=[G_u]. Write U=product U_j,V=product V_j. For a signed integer packet sum a_u [G_u], let w_u=a_u N(d)^3. The coefficient for an exponent triple e in {-1,0,1}^3 equals m_(e1+e2+e3), where m_k=sum w_u u^k. Thus m_-2,...,m_2=0 and m_3=C nonzero imply exact purity C U+bar C V. All 27 coefficients are accounted for; no unobserved residue is being treated as zero.

Take six phases 1,-1,i,-i,(3+4i)/5,(3-4i)/5. Integer graph coefficients a=(120,-30,80,80,-1,-1) give normalized w=(120,-30,80,80,-125,-125), because the last denominators have norm 5. Direct moments: m0=m1=m2=0 (conjugate symmetry covers negative degrees); m3=384. Hence an actual integral six-graph packet has ch=384(U+V). No denominator-clearing enlargement of the listed coefficients is needed. Multiplying all phases by i produces a packet for -384i(U-V), with the same graph count and denominator norms.

## 2. Sharp support theorem and arbitrary seven-node basis

In the scalar family a nonzero pure packet must annihilate the five consecutive Laurent moments k=-2,-1,0,1,2. For n<=5 distinct phases, the first n of these equations form an invertible Vandermonde matrix after column rescaling by u_j^-2; hence every coefficient is zero. Thus at least six distinct graphs are required, and the example attains the lower bound. For six distinct phases the same matrix has complex rank 5 and its real kernel is at most 1-dimensional. More explicitly let P(z)=product(z-u_j). For m3=C the unique possible weights are w_j=C u_j^2/P'(u_j) by Lagrange interpolation of monomials of degrees 0 through 5. Conjugating P' on the unit circle gives conjugate(P'(u_j))=-P'(u_j)/(u_j^4 product_h u_h); hence these weights are real iff C=-bar C product_h u_h. A six-node set allows exactly one real target direction (a rational one if u_j are Gaussian rational, by solving the real rational linear equations).

For any seven distinct Gaussian rational unit phases the full moments m_-3,...,m_3 are an invertible 7 by 7 Laurent Vandermonde system over Q(i). For prescribed C in Q(i) and its conjugate at -3, zeros at -2,...,2, uniqueness and complex conjugation of the equations imply the solution is real, hence rational. It realizes every rational pure target on a common seven-node support, clearing denominators to obtain integral signed cycles. At least seven nodes are required for a two-dimensional rational basis by the preceding rank argument.

The same lower bounds hold in the larger repeated-first-two-phase family B=diag(u,u,v), |u|=|v|=1, with rational real coefficients (actual normalized weights). Let n be the number of distinct u phases and write row totals t_j=sum_v w_(u_j,v), row first moments s_j=sum_v w_(u_j,v)v. Purity is the Laurent coefficient condition for k=-2..2,l=-1..1: only (2,1),(-2,-1) nonzero. Thus sum u_j^k t_j=0 for all five k, and sum u_j^k s_j=0 for k=-2,-1,0,1, with nonzero k=2. If n<=4 the latter Vandermonde forces s_j=0, impossible. If n=5 the former forces every t_j=0; each occupied row must contain at least two nonzero weights, so at least ten terms. Therefore a packet of at most six terms necessarily uses six distinct u (one per row). On a fixed six-node support, the row-total Vandermonde rank 5 allows at most one real dimension of coefficients, so two independent pure classes need union size at least seven. This proves exact 6/7 lower bounds within the repeated-phase family, not for arbitrary non-diagonal rational graphs or all possible algebraic cycles.

## 3. Explicit common seven-graph integral basis

Use phase list 1,i,-i,(3+4i)/5,(3-4i)/5,(5+12i)/13,(5-12i)/13. Last two fractions are (3+2i)/(3-2i) and its conjugate, with coprime numerator/denominator of norm 13. Similarly norm 5 for the preceding pair. The two Gaussian unit pairs and 1 have norm-one denominators. The integer coefficients (not merely normalized coefficients) are:
- R=(-2730,1456,1456,52,52,-3,-3), with m3=-2688.
- I=(0,-728,728,-13,13,1,-1), with m3=-1344 i.
For R solve three real constraints at k=0,1,2 on four conjugation-symmetric group weights; for I solve the imaginary constraints at k=1,2 on three antisymmetric pair weights. The signed maximal minors give a nonzero kernel vector; divide its integer gcd. The exact code below computes those minors and all moments. The basis classes are -2688(U+V), -1344i(U-V). The second packet uses six graphs, the first seven; their union is seven. Both span the same rational exceptional space at the special fibre as the previous 15-term packets. Reduction 15->6/7 and 20->7 counts distinct graph terms, not coefficient multiplicity, bit complexity or deformation cost.

For every scalar graph B=u I the frozen support equation D Z^t=B Z bar B reduces to D Z^t=Z (D=diag(1,1,1/q)). For q>1 all third-row/column entries vanish and the upper 2x2 block is symmetric; every graph has the identical common tangent of complex dimension 3. The prior sharp arbitrary-rational-graph upper bound applies to nonsplit q=3,7. Thus compression achieves the sharp fixed-support tangent, but E33 remains excluded. All calculations are on the special fibre; no very-general algebraicity result.

## 4. Cross-Ext theorem for distinct scalar graph phases

For G_u,G_v with u=c/d, v=e/f distinct primitive Gaussian rational unit phases, the maps E^3->G_u,G_v are isomorphisms by Bezout. Their intersection equals the kernel of the isogeny (t,s)->(d t-f s,c t-e s) on E^6. It is transverse because the determinant d*(-e)-(-f)*c=cf-de is nonzero; the tangents are complementary complex 3-planes in the external classical complex ambient (not a native plane claim). For each of three independent E^2 coordinate pairs, the index of this Gaussian integer matrix on the period lattice is N(cf-de). Thus intersection cardinality is N(cf-de)^3, with reduced multiplicity one over C.

A local Koszul resolution of O_Gu by its three regular equations, applied to O_Gv, has dual cohomology only in degree 3 at a transverse intersection; the top group has length one there. Outside the finite intersection the sheaf Ext vanishes. The local-to-global spectral sequence has no higher cohomology on this finite reduced support, proving
  Ext^k_A0(O_Gu,O_Gv)=0 for k!=3, dim_C Ext^3=N(cf-de)^3.
For a self graph use the Gaussian unimodular coordinate change A0 ≅ E^3 × E^3 with G_u the first factor times {0}. Kunneth gives Ext^k(O_Gu,O_Gu) ≅ sum_{a+b=k} H^a(E^3,O) tensor Ext^b_{E^3}(O_0,O_0). The two factors have binomial dimensions binom(3,a), binom(3,b) by torus cohomology and a local regular Koszul resolution. Thus dim Ext^k=binom(6,k). In particular self Ext^1=6, Ext^2=15.

For a literal signed packet represented by direct sums of copies O_Gu[s_u], where s_u=0 for a positive coefficient and s_u=1 for a negative coefficient, cross Ext^1 between distinct supports is zero: it equals unshifted Ext^{1+s_v-s_u}, a degree in {0,1,2}. There are therefore no degree-one cross-support extension directions between these summands on this special fibre. Cross Ext^2 can occur when s_v-s_u=1; its dimension is the above intersection count. This does NOT eliminate derived objects using other shifts, different sheaves, correspondences or higher structures; it also does not calculate the entire Atiyah/Kodaira-Spencer obstruction. For the literal direct-sum object, the diagonal obstruction components cannot cancel by summing the signed Chern characters: the Atiyah class and its contraction with Kodaira-Spencer are natural and additive on direct sums, so inclusion/projection recovers each summand component. This last observation uses the ordinary first-order Atiyah obstruction formula, not a computed full mixed-object deformation. The actual transverse derived-object construction remains open.

## 5. Exact executed evidence

All 81 full exponent-cube coefficients for three actual integral packets checked with BigInt, zero mismatch. Seven Gaussian fraction bindings and 21 distinct unordered graph pairs checked; the pair dimensions are obtained from the proved intersection formula, not independent Ext software. Computation uses exact Gaussian integer arithmetic and signed maximal minors, no numerical SVD, native dynamics or floating approximations.

Executed output:
```json
{
  "packets": [
    {
      "name": "six",
      "actual": [
        "120",
        "-30",
        "80",
        "80",
        "-1",
        "-1"
      ],
      "normalized": [
        "120",
        "-30",
        "80",
        "80",
        "-125",
        "-125"
      ],
      "target": [
        "384",
        "0"
      ],
      "support": 6
    },
    {
      "name": "sevenReal",
      "actual": [
        "-2730",
        "1456",
        "1456",
        "52",
        "52",
        "-3",
        "-3"
      ],
      "normalized": [
        "-2730",
        "1456",
        "1456",
        "6500",
        "6500",
        "-6591",
        "-6591"
      ],
      "target": [
        "-2688",
        "0"
      ],
      "support": 7
    },
    {
      "name": "sevenImag",
      "actual": [
        "0",
        "-728",
        "728",
        "-13",
        "13",
        "1",
        "-1"
      ],
      "normalized": [
        "0",
        "-728",
        "728",
        "-1625",
        "1625",
        "2197",
        "-2197"
      ],
      "target": [
        "0",
        "-1344"
      ],
      "support": 6
    }
  ],
  "checks": 81,
  "phaseChecks": 7,
  "pairs": [
    {
      "j": 0,
      "k": 1,
      "detNorm": "2",
      "length": "8"
    },
    {
      "j": 0,
      "k": 2,
      "detNorm": "2",
      "length": "8"
    },
    {
      "j": 0,
      "k": 3,
      "detNorm": "4",
      "length": "64"
    },
    {
      "j": 0,
      "k": 4,
      "detNorm": "4",
      "length": "64"
    },
    {
      "j": 0,
      "k": 5,
      "detNorm": "16",
      "length": "4096"
    },
    {
      "j": 0,
      "k": 6,
      "detNorm": "16",
      "length": "4096"
    },
    {
      "j": 1,
      "k": 2,
      "detNorm": "4",
      "length": "64"
    },
    {
      "j": 1,
      "k": 3,
      "detNorm": "2",
      "length": "8"
    },
    {
      "j": 1,
      "k": 4,
      "detNorm": "18",
      "length": "5832"
    },
    {
      "j": 1,
      "k": 5,
      "detNorm": "2",
      "length": "8"
    },
    {
      "j": 1,
      "k": 6,
      "detNorm": "50",
      "length": "125000"
    },
    {
      "j": 2,
      "k": 3,
      "detNorm": "18",
      "length": "5832"
    },
    {
      "j": 2,
      "k": 4,
      "detNorm": "2",
      "length": "8"
    },
    {
      "j": 2,
      "k": 5,
      "detNorm": "50",
      "length": "125000"
    },
    {
      "j": 2,
      "k": 6,
      "detNorm": "2",
      "length": "8"
    },
    {
      "j": 3,
      "k": 4,
      "detNorm": "64",
      "length": "262144"
    },
    {
      "j": 3,
      "k": 5,
      "detNorm": "4",
      "length": "64"
    },
    {
      "j": 3,
      "k": 6,
      "detNorm": "196",
      "length": "7529536"
    },
    {
      "j": 4,
      "k": 5,
      "detNorm": "196",
      "length": "7529536"
    },
    {
      "j": 4,
      "k": 6,
      "detNorm": "4",
      "length": "64"
    },
    {
      "j": 5,
      "k": 6,
      "detNorm": "576",
      "length": "191102976"
    }
  ]
}
```

Reproducer, no IO (evaluate the function body and return):
```javascript

const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}, mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], add=(a,b)=>[a[0]+b[0],a[1]+b[1]],pow=(a,k)=>{let z=[1n,0n],b=k<0?[a[0],-a[1]]:a;for(let j=0;j<Math.abs(k);j++)z=mul(z,b);return z},sc=(a,b)=>a.map(x=>x*b);
const det=M=>M.length===0?1n:M[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(M.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const kernel=M=>{let w=M[0].map((_,j)=>(j%2?-1n:1n)*det(M.map(r=>r.filter((_,k)=>k!==j))));let d=w.reduce(gcd,0n);return w.map(x=>x/d)};
const seven=[[1n,0n,1n],[0n,1n,1n],[0n,-1n,1n],[3n,4n,5n],[3n,-4n,5n],[5n,12n,13n],[5n,-12n,13n]];
const six=[[1n,0n,1n],[-1n,0n,1n],[0n,1n,1n],[0n,-1n,1n],[3n,4n,5n],[3n,-4n,5n]];
const act=(z,k)=>sc(pow(z,k),z[2]**BigInt(3-Math.abs(k)));
const idx=[0,1,3,5], real=kernel([0,1,2].map(k=>idx.map((j,i)=>act(seven[j],k)[0]*(i===0?1n:2n))));
const imag=kernel([1,2].map(k=>idx.slice(1).map(j=>2n*act(seven[j],k)[1])));
const R=[real[0],real[1],real[1],real[2],real[2],real[3],real[3]],I=[0n,imag[0],-imag[0],imag[1],-imag[1],imag[2],-imag[2]],S=[120n,-30n,80n,80n,-1n,-1n];
const moment=(z,w,k)=>z.reduce((a,v,j)=>add(a,sc(act(v,k),w[j])),[0n,0n]);
let checks=0; const packets=[];
for(const [name,z,w] of [["six",six,S],["sevenReal",seven,R],["sevenImag",seven,I]]){
 const C=moment(z,w,3);if(C[0]===0n&&C[1]===0n)throw Error("zero target");
 for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(let c=-1;c<=1;c++){const k=a+b+c,t=moment(z,w,k),v=k===3?C:k===-3?[C[0],-C[1]]:[0n,0n];if(t[0]!==v[0]||t[1]!==v[1])throw Error(name+" coefficient");checks++}
 packets.push({name,actual:w.map(String),normalized:w.map((x,j)=>String(x*z[j][2]**3n)),target:C.map(String),support:w.filter(x=>x!==0n).length});
}
if(moment(seven,R,3)[1]!==0n||moment(seven,I,3)[0]!==0n)throw Error("independence");
const unit=[1n,0n], frac=[[[1n,0n],unit],[[0n,1n],unit],[[0n,-1n],unit],[[2n,1n],[2n,-1n]],[[2n,-1n],[2n,1n]],[[3n,2n],[3n,-2n]],[[3n,-2n],[3n,2n]]];
const norm=z=>z[0]**2n+z[1]**2n,conj=z=>[z[0],-z[1]],sub=(a,b)=>add(a,sc(b,-1n));
let phaseChecks=0;const pairs=[];
for(let j=0;j<7;j++){const [c,d]=frac[j],p=mul(c,conj(d));if(p[0]!==seven[j][0]||p[1]!==seven[j][1]||norm(d)!==seven[j][2]||norm(c)!==norm(d))throw Error("phase");phaseChecks++}
for(let j=0;j<7;j++)for(let k=j+1;k<7;k++){const [c,d]=frac[j],[e,f]=frac[k],n=norm(sub(mul(c,f),mul(e,d)));if(n===0n)throw Error("not transverse");pairs.push({j,k,detNorm:String(n),length:String(n**3n)})}
return {packets,checks,phaseChecks,pairs};
```

## Next
Seek an object whose actual cross-degree-one directions and Atiyah obstruction may leave the common Sym_2 fixed-support locus: changing only signed scalar-phase graph weights or taking the direct-sum realization with shifts 0/1 cannot supply the missing cross Ext^1. Investigate other complexes or intermediate-support correspondences without conflating signed Chern class equality with object deformation. Preserve the frozen nonsplit component and H0Q independence boundary. No formal task, Result, review, theorem admission or Hodge conjecture closure.

Status: AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / PARTIAL / NOT_REVIEWED; Activity association unconfirmed.
