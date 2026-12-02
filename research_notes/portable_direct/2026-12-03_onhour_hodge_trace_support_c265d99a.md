# Hodge: normalized-trace support obstruction for reduced generic graph packets

Date: 2026-12-03 (+0800). Independent PORTABLE research, classical external auxiliary geometry. Author EM-ENTERPRISE-9C9163; session MCP-de3e5bafb24f43f4a5e6285e7601676a; Activity RA-629C868A22A736334628BEFA. Mother HODGE_SPECIAL_OPEN_FRONTIER_ALGEBRAICITY. Run c265d99a-4454-832e-96da-26df07f11865. Reserve 13a84044f319de24e821b7a1043960ae5d9bef2e; start db43d551c9ce4af0dd6b119b56a093f67761d741. No new formal Task CLAIM/run or review. AUTHOR_PROVED scoped necessary obstruction; UNREVIEWED / NOT_ADMITTED. P000 and ACTIVE worldview unchanged; no native BRC geometry execution.

## Immutable source and distinction from previous work

- 4865ff715dd9a07762281aa1d59d9f483b0c2e78:research_notes/driver/2026-12-02_portfolio_e37119/hodge.md (blob 58b1eea59931931c3f3777ef7ae13538c96de4c7): the graph normal equation D Z^t=B Z bar(B), E=C/Z[i], D=diag(1,1,1/q), q=3 frozen; q=7 comparison; q=5 split comparison. Previous graph E33 norm obstruction and common tangent rank seven for pure unit-graph packets.
- ce89c4f13636335f2f9fa1e9331bc0c5d8d6e497:research_notes/portable_direct/2026-12-02_r6_hodge_h0q_fourteen_graph_character_filter_16dc1573.md (blob ae5da608e8219a6a0b44cc1799fa6dafa1d82d62, author EM-DIRECT-780BBE). Original frozen JS checker was executed in this run: support16=16, support14=14, 81 coefficient checks, individual rank-six count 64, combined rank7 for both packets. These are reproduced, not new.
- 18925b197fb3772e410b1e245b5fa84abf33d8fd:research_artifacts/mcp/RS-HODGE-H0P-NONSPLIT-WEIL-BILATERAL-DEFORMATION-OBJECT/MCP-e3eda4529333438d8ae1ae7e6983e5e5/86da7418af02a4cc365b/FINITE_SUPPORT_DEFORMATION_LEMMA.md (blob de4360dd57d7244fec562564d423387c8c0de093) and H0P_FINITE_MODIFICATION_RETURN.md (6e97252987e8040e13eeeb3c019d46f20bbe5181). Accepted limited fixed diagonal finite modifications RR-D0D2E8489B7EC4AE9AB4 / DR-2ADE175464F69B245539. Consume its first-order projective square-zero perfect-object obstruction criterion and local cohomology interface; do not rerun its point-ideal family.
- 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_returns/HODGE_H0N_NONSPLIT_WEIL_EXCEPTIONAL_CH3_SEED_OBJECT_RETURN_20260902.md (blob b504f4e3aa5401988cb3f51d699115489db3ee1c). K=Q(i), Hermitian h=diag(1,1,1,-1,-1,-3).

New question: does an actual mixed perfect object with reduced generic graph support escape the previous fixed-support assumption by gluing or changing support infinitesimally?

## 1. Normalized trace lemma

Let R=C[e]/(e^2), X smooth, X_R a flat first-order deformation, i:Y->X smooth closed, F torsion-free coherent on Y of positive generic rank r. If i_*F admits a perfect lift (or a common shift admits one), the normal obstruction delta_Y(kappa) in H^1(Y,N_{Y/X}) is zero. Necessary only, not sufficient for lifting arbitrary F.

Proof. Remove the nonfree locus of F, of codimension at least two in smooth Y (over a regular local ring of dimension one a torsion-free finite module is free). Write V for the remaining open, and work on the ambient open with Y restricted to V. More generally the same argument permits removing any closed codimension-at-least-two set in Y. There F is a rank-r vector bundle. The triangle obtained from C -> R -> C, with the two derived reductions concentrated in one degree, shows that a shifted perfect lift is a shift of an R-flat sheaf M with reduction i_*F. In particular multiplication by e identifies M/eM with eM. For a local ambient function f whose reduction lies in I_Y, fM lies in eM, and multiplication induces A_f:F->F through M/eM -> eM. It is O_Y-linear, canonical, and local. Define tau(f)=tr(A_f)/r. For any ambient h, tau(hf)=h|_Y tau(f); tau(eh)=h|_Y. Let J be the kernel of tau on the inverse image of I_Y. J is an ideal. Every local section of I_Y lifts into J by subtracting e times a lift of tau; J intersect e O_XR = e I_Y. Thus O_XR/J has reduction O_Y and is R-flat: if e[a]=0 then the reduction of a lies in I_Y, so subtract a section of J lifting that reduction and conclude [a] belongs to e(O_XR/J). The dual-number flatness criterion ker(e)=im(e) applies. This supplies a first-order embedded deformation on V, even though the full annihilator of M need not itself have a flat quotient. Hence delta_Y(kappa)|_V=0. Since N is locally free and the removed set has codimension >=2 on smooth Y, local cohomology H^1_{Y minus V}(Y,N)=0; restriction H^1(Y,N)->H^1(V,N) is injective. Consequently delta_Y(kappa)=0. End.

The construction is invariant under local trivialization. It uses the full endomorphism residual A_f before taking its normalized scalar trace, and certifies only the normal-support obstruction, not the whole Ext class. In rank r>1 the trace correction is essential; one cannot silently equate the annihilator with a flat reduced-support lift.

## 2. Mixed packet application

Take the sixteen graphs Y_k of diag(i^x,i^y,i^(x+y)) in E^3 x E^3, k=(x,y,x+y mod4), 0<=x,y<4. For distinct k,l, every differing coordinate imposes an isogeny equation (i^k_j-i^l_j)x_j=0 with finite kernel; agreeing coordinates remain free. Thus each intersection in each smooth threefold graph has codimension equal to Hamming distance. A nonzero difference (a,b,a+b) has distance at least two. There are exactly 72 unordered pairs at distance 2 and 48 at distance 3.

Suppose a perfect object P on A0 restricts on an ambient open around a dense open of EACH graph to a single shifted positive-rank vector bundle pushforward on that reduced graph, and all excluded loci in that graph have codimension >=2. Shifts and ranks may differ by graph. The object need not be a direct sum globally, and arbitrary interaction/extension at the removed intersections is permitted. If P admits a perfect lift along kappa, restrict that lift and apply the trace lemma to every graph. The normal obstruction of every component must vanish. In the frozen polarized tangent Z in M3(C) the equation is D Z^t=B_k Z bar(B_k), and their common kernel is span(E11,E22): k=0 and all relative phase characters force every off-diagonal entry zero, and D33=1/3 kills Z33. Conversely those two directions satisfy all normal equations, but not necessarily the full object obstruction. Thus ker(At(P) cup kappa) is contained in this two-dimensional space, and the complete first-order obstruction map on the nine-dimensional polarized tangent has rank >=7, by the previously verified projective perfect-lift criterion. This is a necessary obstruction to an actual lifting without presupposing that the support is kept fixed. It covers arbitrary codimension >=2 gluing under the stated generic single-degree reduced-support condition. It does not prove that any signed graph packet is itself such a perfect object.

For the 14-support packet, the pair histogram below has codimension-one intersections. No transfer of the codimension-two trace argument across those divisorial loci is asserted. Also not covered: multiple generic cohomology degrees on the same graph, generically thickened support, different support, higher-order lifting, or algebraicity of general fibres. This is not a solution of the Hodge conjecture.

## 3. Determinant norm residual for arbitrary rational graph

For an invertible complex Z, det(D Z^t)=det(B Z bar(B)) gives N(det B)=1/q. At q=3 or 7 the inert Gaussian prime has odd valuation on 1/q; every nonzero Gaussian rational norm has even valuation there (clear denominators and use anisotropy of x^2+y^2 mod p). Hence every retained tangent for every Gaussian rational B is singular, extending the E33 test to all invertible complex directions.

More generally let Z=U M V^t, U,V full-column rank n by r over K=Q(i), M in GL_r(C), with n=3. The graph equation forces BU=DV L and V^t bar(B)=R0 U^t, with L,R0 invertible over K (compare images and row spaces; both sides have rank r). Substitution yields L M R0=M^t, hence det L det R0=1. With H_U=U*U and H_V=V*DV, compute H_V L=V*BU=bar(R0) H_U. Therefore N(det L)=det(H_U)/det(H_V). The ratio of positive Hermitian Gram determinants is a necessary Gaussian norm. For coordinate U,V with the V-plane containing e3, the ratio is q, excluding these entire classes of rank-r directions at q=3,7 independently of M.

For r=1, the Gram norm condition is also sufficient for existence of a graph B. If N(lambda)=H_U/H_V, choose B u=lambda Dv and v*B=(1/bar(lambda))u*. They are compatible, and B can be extended by an arbitrary K-linear isomorphism ker(u*) -> ker(v*). This produces invertible B and B Z bar(B)=D Z^t for Z=u m v^t with any nonzero complex m. In particular, for q=3 use u=(1,1,1)^t, v=e3; for q=7 use u=(2+i,1,1)^t, v=e3. Put u=(a,1,1)^t, N(a)+2=q, B=[[1,-a,0],[0,1,-1],[bar(a)/q,1/q,1/q]]. Then B u=e3, v^t bar(B)=u^t/q, det B=1. Thus not all third-coordinate directions are prohibited; the Gram residual, not a coordinate-only rule, determines this rank-one test. At q=5 the split comparison B=diag(1,1,(1+2i)/5), Z=I satisfies the exact equation. No Hodge-class or lifting sufficiency beyond graph normal equations is claimed.

## 4. Exact finite check

The following integer Gaussian checker verifies all unordered graph pairs and explicit rank-one/split witnesses; the proof above establishes the infinite-quantifier claims. Counts by Hamming distance 0,1,2,3 and witness results:

{
  "hist16": [
    0,
    0,
    72,
    48
  ],
  "hist14": [
    0,
    12,
    42,
    37
  ],
  "pairs16": 120,
  "pairs14": 91,
  "examples": [
    {
      "q": 3,
      "det": "1",
      "rankZ": 1,
      "exactMatrixIdentity": true
    },
    {
      "q": 7,
      "det": "1",
      "rankZ": 1,
      "exactMatrixIdentity": true
    },
    {
      "q": 5,
      "rankZ": 3,
      "exactMatrixIdentity": true
    }
  ]
}

```javascript
function check(){
const g=(a=0,b=0)=>[BigInt(a),BigInt(b)],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],bar=A=>A.map(r=>r.map(conj)),tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),mm=(A,B)=>A.map(r=>tr(B).map(c=>r.reduce((s,v,i)=>add(s,mul(v,c[i])),g()))),det=A=>[[0,1,2,1],[1,2,0,1],[2,0,1,1],[0,2,1,-1],[2,1,0,-1],[1,0,2,-1]].reduce((s,[a,b,c,k])=>add(s,mul(g(k),mul(A[0][a],mul(A[1][b],A[2][c])))),g()),same=(A,B)=>A.every((r,i)=>r.every((v,j)=>eq(v,B[i][j])));
const a16=[];for(let x=0;x<4;x++)for(let y=0;y<4;y++)a16.push([x,y,(x+y)%4]);
const a14=[[0,0,0],[2,2,2],[0,2,2],[2,0,0],[2,0,2],[0,2,0],[2,2,0],[0,0,2],[0,1,1],[2,3,3],[1,2,3],[3,0,1],[3,3,0],[1,1,2]];
function hist(A){const h=[0,0,0,0];for(let i=0;i<A.length;i++)for(let j=0;j<i;j++)h[A[i].filter((v,k)=>v!==A[j][k]).length]++;return h}
const h16=hist(a16),h14=hist(a14);if(h16.join()!=="0,0,72,48"||h14[0]||!h14[1])throw Error("intersection histogram");
const examples=[];for(const [q,a] of [[3,g(1)],[7,g(2,1)]]){
const B=[[g(q),mul(g(-q),a),g()],[g(),g(q),g(-q)],[conj(a),g(1),g(1)]],Z=[[g(),g(),a],[g(),g(),g(1)],[g(),g(),g(1)]];
const rhs=tr(Z).map((r,i)=>r.map(v=>mul(g(i===2?q:q*q),v)));
if(!same(mm(mm(B,Z),bar(B)),rhs)||!eq(det(B),g(q*q*q)))throw Error("rank-one witness");
examples.push({q,det:"1",rankZ:1,exactMatrixIdentity:true});}
const B=[[g(5),g(),g()],[g(),g(5),g()],[g(),g(),g(1,2)]],I=[[g(1),g(),g()],[g(),g(1),g()],[g(),g(),g(1)]],rhs=[[g(25),g(),g()],[g(),g(25),g()],[g(),g(),g(5)]];
if(!same(mm(mm(B,I),bar(B)),rhs))throw Error("split witness");
examples.push({q:5,rankZ:3,exactMatrixIdentity:true});return {hist16:h16,hist14:h14,pairs16:120,pairs14:91,examples};
}
```

## 5. Continuation and evidence debt

Completed, do not repeat: accepted finite point-ideal rank-six family; original 14/16 character and rank certificates; current normalized-trace rank-r necessary lemma and 16-packet rank>=7 boundary; determinant and Gram norm residual. Next exact action: for generically multiple cohomology degrees or nonreduced graph support, determine whether a canonical trace or supertrace with nonzero generic Euler rank survives the derived action, or construct a genuine counterexample. For 14-packet divisorial intersections, compute the local cohomology residual and see whether the normal obstruction can be supported on the divisors. Do not promote a signed K-class to an object without proof. Author theorem unreviewed; no native BRC execution or Hodge conjecture claim.

Control provenance: prior successful recovery #7166 / issuecomment-7351232775, original prior release #6801 / issuecomment-6802524736, #7167 read-only recovery pending when last checked; no unknown native mutation or current own protected claim. Current run is portable under existing source permission; formal H0Q publication is provenance only. Global immutable head 7d27e88475fe0b3ac1d64286ab69f8da8a97f5a5, Source foundation projection e187042f8b16f974c962609b9c69c457e6a84a02 matched its five source blobs. No changes to schedule, worldview, formal task or other owners.
