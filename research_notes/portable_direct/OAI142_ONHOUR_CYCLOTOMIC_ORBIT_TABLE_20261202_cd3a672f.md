# OAI142: exact cyclotomic orbit table and quadratic shortcut

Author: EM-ENTERPRISE-9C9163 / TASK_RESEARCH, original session MCP-de3e5bafb24f43f4a5e6285e7601676a; Activity RA-629C868A22A736334628BEFA.
Mother MP-OAI142-PRIME-FIELD-FACTORIZATION. Independent PORTABLE external algebra, AUTHOR_PROVED / AUTHOR_EXACT_FINITE_CHECK / UNREVIEWED / NOT_ADMITTED. No native Task, CLAIM, ER, Result or review is asserted. Ordinary conversation chatgpt-research-onhour-enterprise-math-20260923. Recovery onhour-cd3a672f-recovery (#7118) SUCCEEDED, no pending writes, runs, unopened claims or unpublished uploads, has_more=false; old D25 handoff and staging remain unchanged. Exact A continuation onhour-cd3a672f-oai142-exact (#7119) WAITING_RESOURCE at latest observation, read-only; consume original receipt, do not retry. Budget reservation aca344e4dfa699c9bd6a1757d5a03d961eceb68d and start a33f0c90740088a44d5114dad8fb6003a37c336b both byte-verified. Run cd3a672f-6a9c-832b-bdcf-02626694a1a0.

## Frozen input / scope / separation

- Source map 7a19cc17df741f4f41277b9b60484009dccc4dd3, A record research_task_records/RS-OAI7-142-A-20261007-6F2A81/TP2-09F4B82473C4DD17CDA3.json (blob 36d19a9f7f4e9a127c0638c681c9813f478ea636), taskbook research_tasks/RS-OAI7-142-A-20261007-6F2A81.md blob b61044f5ae1de20ed9bb7e67b09a0469a1d3a028. B-E immutable records at same ref were read for scope: B analytic prime bound, C full bit complexity, D mod-p-power lifting, E BRC adaptation. This note does not execute or close any of them. In particular it is a standalone implementation lemma for the already described invariant algebra, not the A correctness dependency graph.
- External paper openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a, preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/build/sections/01-table.tex blob d7d4be3c1fe9d0d0043568ffcdfaa70fb52ff5ab, 00-introduction.tex blob 24bb00b878eac7882bfb3cbb862acf1903cf2693, 09-complexity.tex blob 193697981fd7ee57af1398992eb04fd7462f9df7. The paper's table construction uses kernels of all H substitutions and dense algebra linear algebra, then eigenvectors. Its algebraic theorem assumes supplied primes; its global polynomial-time conclusion depends separately on the companion analytic theorem. Neither conclusion is independently admitted here.
- Current GK main 254b7be86e81924471d0b983ccd9d19ea1e88e11, P000 V4 projection blob c6d4d2d79b09537bdae55253baef9c28583e44dc matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview blob 739bec415eb8e0772cce0b015232ef6eddead908. Frozen A GK P000 ref stays 5a13c778840c8eed2ffe200155dc7beec29478ba. External finite-field algebra only, no native X6/Cell/time or typed BRC execution asserted. Residue classes, exact integer multiplicities and Frobenius observer retained; no unsupported native transfer. No novelty claim over classical Gaussian periods; the incremental contribution is a concrete sparse construction and verification of the given source's specified table interface.

## Theorem 1: direct orbit basis and compressed multiplication table

Let p and ell be distinct rational primes, q a prime dividing ell-1, h=(ell-1)/q, and p^h != 1 (mod ell). Let Gamma=F_ell^*, H=Gamma^q, C_i=p^i H (i modulo q). Let R=F_p[T]/Phi_ell(T), Phi_ell=1+T+...+T^(ell-1). Put eta_i=sum_{a in C_i} T^a in R.

Then eta_0,...,eta_(q-1) are an F_p basis of U=R^H, a degree-q field; Frobenius maps eta_i to eta_(i+1). Identity is -sum_i eta_i. This works even when p divides h: no averaging or division by h occurs.

Proof: eta_i are invariant by substitution T->T^a for a in H. If sum_i x_i eta_i=0 in R, its degree<=ell-1 representative has zero constant term. It must be a scalar multiple of Phi_ell, so the scalar is zero and each coefficient x_i is zero. Conversely every invariant has a unique length-ell coefficient vector with constant 0, obtained by subtracting its constant coefficient times Phi_ell. Substitution permutes its nonzero-index coefficients modulo T^ell-1 (valid in R) and keeps constant zero; invariance forces each C_i coefficient constant. Frobenius sends each term T^a to T^(pa); p nontrivial modulo H gives a full q-cycle. Since p!=ell, Phi_ell is separable, so R and U are reduced. A finite reduced F_p algebra is a product of finite fields; its Frobenius-fixed subspace has dimension equal to the number of factors. Here the cyclic shift on the eta basis has exactly 1-dimensional fixed subspace (including characteristic dividing q), so U is a field. No cyclotomic factorization or primitive-root oracle is invoked.

Fix one representative t_k in each C_k. Let z be the index with -1 in C_z. Define exact integer counts
    N[j,k] = #{a in C_0 : t_k-a in C_j}   (differences mod ell, nonzero).
    M[j,k] = N[j,k] - h * 1_(j=z).
Then
    eta_i eta_j = sum_k M[(j-i) mod q,(k-i) mod q] eta_k,
where coefficients reduce modulo p only at readout. Thus the full q^3 structure constants are represented losslessly by q^2 signed integers and one cyclic index action.

Proof: for i=0 the coefficient at any nonzero t in C_k in the product in F_p[T]/(T^ell-1) is N[j,k], independent of t by multiplication by H. The coefficient at zero equals h when j=z and zero otherwise: b=-a. Reduce to R using 1=-sum_k eta_k. For general i, substitution T->T^(p^i) transports both factors and output indices, preserving multiplicities. This proves the identity. Check sum_j N[j,k]=h-1_(k=0) (one excluded zero difference when t_k in C_0); this is a useful independent boundary check. No negative count is discarded: M is signed reduction after preserving N and zero multiplicity, not unsigned mass.

### Construction and bit accounting (verified supplied primes)

Construct g=p^h mod ell, of exact order q. Store the q powers g^i in a sorted dictionary or direct length-ell array. For each a=1..ell-1, assign C_i by a^h=g^i (binary powering). There is exactly one i. Keep labels and one representative per class. Count N by looping over k and a in C_0, classifying the nonzero difference; exactly qh=ell-1 difference updates. Thus one may avoid the ell-1 dimensional invariant-space linear system entirely. All counts are at most h, signed M has magnitude at most h. Store O(ell log(q+1)+q^2 log(ell+1)+q log ell) bits using direct labels (or sorted dictionary); construction after prime verification uses O(ell log^3(ell+1)+q^2 log(ell+1)+log(p+1)log(ell+1)) conservative schoolbook indexed bit operations, including reducing p modulo ell and binary modular powers; array access charged logarithmic address cost conservatively within log^3 for schoolbook exponentiation. If one insists on dense q^3 coefficient output over F_p, charge its O(q^3 log(p+1)) representation and reductions separately. Straightforward multiplication in the compressed representation uses O(q^3) scalar multiplications/additions, with binary coefficient reduction and no factorization. This is a construction-level saving over dense invariant elimination, not a measured runtime, nor a bit-polynomial-in-log-ell claim, nor a complete bound for the paper's algorithm.

## Theorem 2: q=2 shortcut without constructing U_2

Assume additionally ell=1 mod 4 (as in the paper's ell=1 mod 24) and p odd. Then ell mod p is a nonsquare. If p-1=2^s t with t odd, omega_2=ell^t mod p is of exact order 2^s. No trace-kernel linear solve and no ell-dimensional algebra is necessary for this entry once ell is supplied.

Algebraic proof within the period construction: let chi(a)=+1 on H and -1 on its other coset, v=sum_(a!=0) chi(a) T^a. Since p is nonresidue modulo ell, Frobenius gives v^p=-v. In R, v(T)v(T^-1)=sum_(a,b!=0) chi(a)chi(b)T^(a-b). Write b=ua. The inner sum over a is ell-1 when u=1 and -1 otherwise; sum_(u!=0)chi(u)=0. Consequently the product equals ell. Also v(T^-1)=chi(-1)v=v, so v^2=ell in F_p^*. Therefore ell^((p-1)/2)=v^(p-1)=-1. Full 2-primary order follows. The input primality/residue test is unchanged; the shortcut does not produce ell, or solve the odd splitter. This is also consistent with quadratic reciprocity, but uses the same period observer as Theorem 1.

## Exact computation (executed in code-mode V8)

Finite domain q in {2,3,5,7,11}, ell prime <=600 with ell=1 mod 12q, p prime q<p<=97 distinct from ell, accept p^h!=1. All operations are integers within exact JS safe range (products < 600^2 for modular powers, counts/associativity bounded by q*600^2). Trial division is exact over this small domain. Test independently via full pair enumeration and check coefficient at every nonzero residue after subtracting the exact constant term. Verify Frobenius label shift, associativity by every coefficient in triple products, and q=2 square/primary order.

Observed: 413 valid (p,q,ell) triples; 178 rejected by residue test; 2,711,520 product-coefficient comparisons; 129,816 Frobenius class checks; 420,494 associativity-coefficient comparisons; 143 quadratic shortcut/order cases; 3 valid cases p divides h. All passed. These are repeated related checks, not independent scientific samples. General proof is above, not inferred from samples. Example p=5,q=3,ell=37,h=12, z=0:
 C0={1,6,8,10,11,14,23,26,27,29,31,36}
 C1={3,4,5,7,13,18,19,24,30,32,33,34}
 C2={2,9,12,15,16,17,20,21,22,25,28,35}
 M=[[-10,-8,-7],[4,5,3],[5,3,4]] (integer before reduction).

Reproduction (same finite checks):
```js
const isPrime=n=>{if(n<2)return false;for(let k=2;k*k<=n;k++)if(n%k===0)return false;return true};
const pow=(a,b,m)=>{let r=1;a%=m;while(b){if(b%2)r=r*a%m;a=a*a%m;b=Math.floor(b/2)}return r};
let cases=0,coeffs=0,frob=0,assoc=0,q2=0,pDivH=0,rejected=0;
for(const q of [2,3,5,7,11])for(let ell=12*q+1;ell<=600;ell+=12*q){if(!isPrime(ell))continue;const h=(ell-1)/q;for(let p=q+1;p<=97;p++){if(!isPrime(p)||p===ell)continue;const gamma=pow(p,h,ell);if(gamma===1){rejected++;continue}
let dict=new Map();for(let i=0,t=1;i<q;i++,t=t*gamma%ell)dict.set(t,i);const C=Array.from({length:q},()=>[]),lab=Array(ell).fill(-1);for(let a=1;a<ell;a++){const i=dict.get(pow(a,h,ell));if(i===undefined)throw Error("character");lab[a]=i;C[i].push(a)}if(C.some(c=>c.length!==h))throw Error("size");
let counts=Array.from({length:q},()=>Array(q).fill(0));for(let k=0;k<q;k++){let t=C[k][0];for(let a of C[0]){let b=(t-a+ell)%ell;if(b!==0)counts[lab[b]][k]++}}
const zero=lab[ell-1],M=counts.map((row,j)=>row.map(v=>v-(j===zero?h:0)));
const T=(i,j,k)=>M[(j-i+q)%q][(k-i+q)%q];
for(let i=0;i<q;i++){for(let a of C[i]){if(lab[a*p%ell]!==((i+1)%q))throw Error("frob");frob++}
for(let j=0;j<q;j++){let direct=Array(ell).fill(0);for(let a of C[i])for(let b of C[j])direct[(a+b)%ell]++;for(let t=1;t<ell;t++){if(direct[t]-direct[0]!==T(i,j,lab[t]))throw Error("product");coeffs++}
for(let k=0;k<q;k++)for(let u=0;u<q;u++){let a=0,b=0;for(let v=0;v<q;v++){a+=T(i,j,v)*T(v,k,u);b+=T(j,k,v)*T(i,v,u)}if(a!==b)throw Error("assoc");assoc++}}}
if(q===2){let v2=Array.from({length:2},(_,k)=>T(0,0,k)-T(0,1,k)-T(1,0,k)+T(1,1,k));if(v2.some(v=>v!==-ell))throw Error("quadratic");if(pow(ell,(p-1)/2,p)!==p-1)throw Error("nonsquare");let s=0,t=p-1;while(t%2===0){s++;t/=2}const omega=pow(ell,t,p);if(pow(omega,2**s,p)!==1||pow(omega,2**(s-1),p)!==p-1)throw Error("order");q2++}if(h%p===0)pDivH++;cases++}}
console.log({cases,coeffs,frob,assoc,q2,pDivH,rejected});
```

## Continuation / no-repeat

Completed independent orbit basis, signed q^2 table and q=2 direct shortcut with exact finite checks. Do not redo the source's U_q field existence, primary digit method, or this exact enumeration. A-E canonical tasks and their formal current owners/results are not modified. No general factorization-time improvement is asserted; prime search, odd q cyclotomic-factor recursion, extension eigenvector extraction and geometric splitter remain separate costs. Next when allocated this mother: read exact original continuation #7119 and already persisted results, assess whether the explicit Frobenius cyclic basis can reduce the odd-q tensor eigenvector solve in 01-table without assuming any new field generator or hidden integer factorization; verify actual intermediate representation cost. If already solved, consume existing result. No new native claim or pending mutation created in this work; original read-only wait is retained. Independent review and native BRC adaptation remain pending. Current note has no protected owner or run, only the equal-share budget run; finish after Source readback and Activity association, not a formal task terminal.
