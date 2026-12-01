# P46 R106: forced local Hermitian model, exact reduction groups, and global order-three criterion

Date 2026-12-02 (+0800). Author: ChatGPT portable informed research, native identity unconfirmed. Mother EM-FREE-F6D046-RAMANUJAN-GEOMETRY. PARTIAL; independent review pending. P000 unchanged. No native CLAIM, execution or Result asserted. This is abstract arithmetic in the frozen model, not a native physical representation.

## Provenance and scope

Frozen scientific pin 574f53c7b37ae6703ade390df851d8822af6364c. In its research_notes directory:
- EM_FREE_F6D046_LATEST_FRONTIER_R105_20260904.md
- EM_FREE_F6D046_RAMANUJAN_RESEARCH_CHAIN_INDEX_20260904.md
- EM_FREE_F6D046_R40_R101_CONTINUATION_INDEX_20260904.md
- EM_FREE_F6D046_P46_TWO_ADIC_INTEGRAL_KERNEL_ORDER_20260904.md (e33f27c56149f5d04a554d064948c7f59c86e185)
- EM_FREE_F6D046_P46_LOCAL_GLOBAL_UNITARY_C3_DEFECT_20260904.md (e5a1f59823d89e1969ec8e47430a13c354fa23b6)
- EM_FREE_F6D046_P46_PRINCIPALIZATION_VS_WEIL_RESTRICTION_CENTER_20260904.md (dc38cbf51a37c4e50df7f429773a6b476e4725af)
- EM_FREE_F6D046_P46_POLARIZATION_UNDERDETERMINATION_20260904.md (58b56cb115e33aaa1c083be530c179a7c018f275).

Task RS-EMF6D046-R106-TWO-ADIC-HERMITIAN-UNITARY, publication TP2-402BA15B13CB1466DCBD. Taskbook research_tasks/EMF6D046_R106_TWO_ADIC_HERMITIAN_UNITARY_GEN2_20260909.md at 10062c1f3adc422aa366a539c7a4af1cadd4dd51, blob 7d43604d8dacfebdc7308629b2a87cfb35f3b1d3. Handoff research_notes/EM_FREE_F6D046_R105_STATE_MACHINE_HANDOFF_20260909.md same commit.
Original owner query r2-b4720b00-r106-owner SUCCEEDED, observed HANDOFF_READY / NEEDS_DISPATCH, no actor or claim. Prior author EM-EMF6D046-5A2844, source checkpoint at 6884dfbce402ece5aee316a0b08a6696ed77dc1d:research_artifacts/mcp/RS-EMF6D046-R106-TWO-ADIC-HERMITIAN-UNITARY/MCP-c618a61189764f23846a391a08518a1a/105106d60df17cc1b9f3/_checkpoint.json; same directory R106_LOCAL_MU3_ACTION_GLOBAL_DESCENT_SCOPE.md, blob ff20c118014754db31de922301a5774e2b80eb9c. Its local central mu3 splitting is already established conditionally there and is NOT a new result here.

Consume the frozen statements End^0(P)=M2(F) for the quartic CM field F with F+=Q(sqrt(417)), mu(F)={±1}, the scalar order at 2 has maximal unramified factor O=Z2[omega], omega^2+omega+1=0, and the polarization discriminant at this factor is O/2=F4. P is the P46 reduction over algebraic closure of F7. Quotients A_l=P/l by its three kernel lines carry the induced principal polarizations. The results below are conditional on these frozen facts; not an independent verification of them. In particular the rational Hermitian family in the earlier underdetermination note does not determine the global integral order and Rosati. No global C3 assertion.

## 1. Forced local model

Write K=Q2(omega), involution bar, N(z)=z bar(z). The unramified local factor L of the Tate module is free of rank two over O. Its alternating polarization pairing E is compatible with Rosati conjugation; different factors are orthogonal since their central idempotents are Rosati-fixed. Since delta=omega-bar(omega) is a unit with bar(delta)=-delta, define h through E(x,ay)=Tr_{K/Q2}(delta a h(x,y)) for every a in K. Nondegeneracy of trace gives uniqueness, compatibility gives linearity in y and conjugate linearity in x, and antisymmetry gives h(y,x)=bar(h(x,y)). This definition can first be made on the rational vector space. The trace pairing on O is perfect (unramified), so integrality of E against O-multiples is exactly integrality of h. Therefore its dual is the polarization dual. Frozen D=L#/L=O/2 forces Smith elementary divisors 1,2 of H.

Modulo 2, H is Hermitian of rank one. If both diagonals vanish, it has either rank zero or rank two, according to whether its off-diagonal entry vanishes. Consequently one diagonal is a unit. Integral Gram-Schmidt splits that rank-one unimodular summand, giving diag(u,2v) with u,v in Z2^×. Norm O^× -> Z2^× is onto: for n>=1, N(1+2^n t)=1+2^n Tr(t) mod 2^{n+1}; the residue trace F4 -> F2 is onto, permitting successive correction of the norm at every level, with convergent unit lifts. Scale the two vectors by units to obtain
H=diag(1,2), L=O e1+O e2, L#=O e1+(1/2)O e2.
This is a forced local isometry class, not a claim of recovering its actual embedded global basis. It replaces the previously missing abstract local Gram model under the stated hypotheses.

## 2. Full local group

Every O-linear isometry is uniquely of the form
g = [[a,-2 bar(b) u],[b,bar(a) u]],
N(a)+2N(b)=1, N(u)=1.
Indeed the first column has norm one and a is a unit. Orthogonality makes the second column a multiple u of (-2 bar(b),bar(a)); this primitive column has norm two, so the multiple has norm one. Conversely these conditions give an integral invertible isometry with determinant u. Its action on D is multiplication by bar(a)u mod 2, using the class of e2/2. In particular diag(omega^-1,omega) is a determinant-one, non-scalar local element of order three acting nontrivially. The already known local C3 action is not new; the parametrization and determinant-one lift are additional. The local determinant condition does not obstruct C3.

## 3. Finite exact reduction and false lifts

Put q=2^n, n>=1, O_n=O/qO. The norm on units surjects onto (Z/q)^× by the lifting argument. Each fiber has cardinal (3*4^{n-1})/2^{n-1}=3*2^{n-1}. For each of q^2 choices of b, N(a)=1-2N(b) is an odd target, with exactly that many solutions. Independently choose u of norm one. All such triples lift: choose b arbitrarily lifting, lift a and correct its norm by a unit in 1+qO, then independently correct a lift of u. The same trace argument proves norm surjectivity on principal congruence units. Thus the true image G_n of the infinite group mod q has
|G_n|=9*2^{4n-2}.
Each of the three actions on D occurs equally often by multiplication with an order-three isometry.

The naive group of invertible matrices satisfying bar(g)^t H g=H mod q differs. First column still has norm one, so a is a unit and c=-2 bar(b)d/bar(a). The second-column equation is 2N(d)/N(a)=2 mod q. For n>=2 there are two possible norm targets mod q for d, both units: N(a) and N(a)+q/2. Each has equal norm fiber size. Hence exactly twice as many naive solutions as actual liftable reductions. At n=1 invertibility requires d a unit and the two counts coincide. Adding N(det g)=1 mod q restores the exact liftable image. For example diag(1,1+2^{n-1}omega), n>=2, solves the naive equations but N(det)=1+2^{n-1} mod q, since Tr(omega)=-1 and the square term vanishes mod q. It cannot lift. This is a precise false-positive mechanism for finite group computations at the non-unimodular prime.

## 4. Global orbit criterion

Let f_i:P->A_i=P/l_i be the degree-two quotient isogenies, with f_i^*lambda_i=lambda. Every polarized isomorphism phi:A_i->A_j induces g=f_j^{-1} phi f_i in End^0(P)=M2(F), rational unitary for lambda. In the common rational 2-adic space g maps the intermediate lattices M_i=f_i^{-1}T2(A_i) onto M_j. At the unramified factor M_i/L=l_i is an F2-line in D=F4. The largest O-stable submodule of M_i is L: an O-stable submodule of an F2-line in F4 is zero. Since g commutes with F and its local completion, it carries this maximal stable submodule onto that of M_j. At the other factor the intermediate lattices equal the original lattice (kernel supported at unramified factor). Thus g preserves the full T2(P). The rational map 2g is an actual endomorphism because f_j has an integral complementary isogeny with composite [2]. Since g is T2-integral, 2g kills P[2]; as char=7, it factors through [2], so g itself is integral. Applying the same argument to g^-1 gives an automorphism in G=Aut(P,lambda). Conversely any element of G carrying l_i onto l_j descends to a polarized isomorphism by the universal property of the quotient and equality of pulled-back polarizations. This proves the exact orbit equivalence, rather than merely a sufficient symmetry test.

The group G is finite by positivity of the Rosati trace form: its integral matrices are in a finite lattice shell g†g=I. Its action on D is F4-linear, hence image in C3. The three principalized varieties therefore have either three geometric polarized isomorphism classes or one, not two. Surjectivity implies 3 divides |G|; Cauchy's theorem gives an element of order three. Conversely an order-three nonidentity element of M2(F) has minimal polynomial t^2+t+1, because mu(F)={±1} and this polynomial is irreducible of degree two over F. (A factor t-1 in addition would require degree at least three.) Its action on D also satisfies t^2+t+1=0, so it is not the identity in characteristic two. Consequently
global C3 action iff there exists g in End(P) with g†g=I and g^2+g+I=0.
Equivalently put T=2g+I. The exact conditions are T in End(P), T-I in 2 End(P), T†=-T, T^2=-3I. The reverse implication follows by expansion and g†=-I-g=g^-1. In particular the positive definite trace norm Q(T)=Tr_{F/Q}(tr(T†T)) is exactly 24. Once the actual endomorphism order and Rosati are recovered, enumerate this finite lattice shell in the coset I+2 End(P) and test the two equations. This is a complete global decision criterion, not an existence proof. Local determinant-one elements do not imply global realization.

## 5. Exact calculation evidence

Executed in JS V8, 2026-12-01T20:13:22Z. All integer operations exactly representable (including counts below 2^53). Enumerate every ring element for n=1..8 (87,380 total); count unit norm fibers and first columns. Independently enumerate admissible first columns and every possible d at n=1..4, with c forced by orthogonality; check norm, determinant unit, exact liftability and the three residue actions (1,623,600 visits). The last four rows are histogram-derived exact counts, not individual matrix enumeration.

n | unit norm fiber | first columns | true image | naive | direct visits | direct false
1 | 3 | 12 | 36 | 36 | 48 | 0
2 | 6 | 96 | 576 | 1152 | 1536 | 576
3 | 12 | 768 | 9216 | 18432 | 49152 | 9216
4 | 24 | 6144 | 147456 | 294912 | 1572864 | 147456
5 | 48 | 49152 | 2359296 | 4718592 | - | -
6 | 96 | 393216 | 37748736 | 75497472 | - | -
7 | 192 | 3145728 | 603979776 | 1207959552 | - | -
8 | 384 | 25165824 | 9663676416 | 19327352832 | - | -

Direct residue histograms for liftable matrices: [0,12,12,12], [0,192,192,192], [0,3072,3072,3072], [0,49152,49152,49152]. All checks passed. Reproduction code follows.

```javascript
function verify(){
const report=[];
for(let n=1;n<=8;n++){
 const q=2**n,mod=x=>((x%q)+q)%q;
 const pack=(x,y)=>mod(x)+q*mod(y),xy=z=>[z%q,Math.floor(z/q)];
 const mul=(z,w)=>{let [x,y]=xy(z),[u,v]=xy(w);return pack(x*u-y*v,x*v+y*u-y*v)};
 const bar=z=>{let[x,y]=xy(z);return pack(x-y,-y)};
 const norm=z=>{let[x,y]=xy(z);return mod(x*x-x*y+y*y)};
 const scale=(z,s)=>{let[x,y]=xy(z);return pack(s*x,s*y)};
 const add=(z,w)=>{let[x,y]=xy(z),[u,v]=xy(w);return pack(x+u,y+v)};
 const residue=z=>{let[x,y]=xy(z);return (x%2)+2*(y%2)};
 const norms=Array(q).fill(0),bins=Array.from({length:q},()=>[]);
 for(let z=0;z<q*q;z++){const k=norm(z);norms[k]++;bins[k].push(z)}
 const nu=3*q/2;for(let k=1;k<q;k+=2)if(norms[k]!==nu)throw Error('norm fiber');
 let cols=0;for(let b=0;b<q*q;b++)cols+=norms[mod(1-2*norm(b))];
 const exact=cols*norms[1],naive=cols*(n===1?norms[1]:norms[1]+norms[1+q/2]);
 if(exact!==9*2**(4*n-2)||naive!==exact*(n===1?1:2))throw Error('count');
 let full=null;
 if(n<=4){
 const inv=a=>{for(let k=1;k<q;k+=2)if(mod(a*k)===1)return k;throw Error('nonunit')};
 let cnt=0,good=0,bad=0,visits=0,dist=[0,0,0,0];
 for(let b=0;b<q*q;b++)for(const a of bins[mod(1-2*norm(b))]){
  const invba=scale(a,inv(norm(a))); // inverse of bar(a)
  for(let d=0;d<q*q;d++){
   visits++;if(norm(d)%2===0)continue;
   const c=scale(mul(mul(bar(b),d),invba),-2);
   if(add(mul(bar(a),c),scale(mul(bar(b),d),2))!==0)throw Error('orthogonality');
   if(mod(norm(c)+2*norm(d))!==mod(2))continue;
   if(norm(add(mul(a,d),scale(mul(b,c),-1)))%2!==1)throw Error('det');
   cnt++;
   if(norm(d)===norm(a)){good++;dist[residue(d)]++}else bad++;
  }
 }
 if(cnt!==naive||good!==exact||bad!==naive-exact||dist[0]!==0||dist.slice(1).some(v=>v!==exact/3))throw Error('direct count mismatch');
 full={visits,cnt,good,bad,dist};
 }
 report.push({n,q,unitNormFiber:nu,firstColumns:cols,exact,naive,full});
}
return report;
}
console.log(JSON.stringify(verify()));

```
## 6. Next question and limits

Recover the actual global integral endomorphism order in M2(F) and its Rosati involution (or sufficient representation of the exact positive definite coset shell). Then decide existence of T above; compare with the frozen rational H(a,c) family without assuming that it picks out the actual P46. No R107 theta conclusion, no new source admission or independent review. Activity association pending. This portable unit does not change Task status or owner. Current governing global main ece9690c4bd7a03ab776ceb1829eae3a6b22040b; portable protocol and P000 read; scientific pin unchanged.
