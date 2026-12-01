# EC49 — Finite-field truncated gammoid rank fingerprints (alternative algebraic route)

Status: AUTHOR_PROVED probabilistic observer theorem / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. Same informed unshared external network model and frozen inputs as the main proof at f40eb519d5c2826746ff949942e54754e69a8f23:research_notes/portable_direct/EC49_CANONICAL_JOINT_IMPORTANT_SEPARATOR_W1.md. No native transfer, no formal Activity or CLAIM. This is an auxiliary route considered before the deterministic important-separator solution was established; it is not needed for the deterministic W[1] classification. Its additional utility is compact rank observation, with explicit one-sided error, rather than an exact deterministic replacement.

Let D be a unit-arc directed multigraph with sources P of one ingress arc each and no incoming arcs, and sink y. Discard original self-loops, which do not affect path packing. Form its directed line graph: one vertex for each original arc, transition i->j when the head of i equals the tail of j. Let N be the number of arc identities, A the source ingress vertices and B the exit arc vertices into y. Edge-disjoint original paths are vertex-disjoint line-graph paths; disjoint walks can be simplified. A source directly joined to y gives a length-zero line-graph path, allowed. Put distinct indeterminates x_ij on transitions, Q=I-X, M=(Q^-1)[A,B]. Q is invertible over the rational-function field because its determinant has constant term 1.

For equal-size subsets A',B', Jacobi's complementary minor identity gives det M[A',B'] = +/- det Q[B'^c,A'^c]/det Q. In the numerator determinant expansion, each nonzero term consists of disjoint directed paths A' minus B' to B' minus A', disjoint directed cycles and unused diagonal vertices, with length-zero paths for A' intersect B'. Conversely a disjoint path family extends to such a term by diagonal entries on all unused vertices. Distinct off-diagonal transition sets give distinct monomials, with coefficients +/-1: diagonal choices are uniquely forced by the transition set. Thus the polynomial is nonzero exactly when such a disjoint family exists, over any field, and its degree is at most N. It follows that the row rank of M on S is exactly rho_D(S), symbolically. This includes directed cycles, not just a DAG path-count matrix.

Fix k>=1 and independently sample each transition weight and each entry of a |B| by k matrix H uniformly over a prime field F_q; define W=MH when det Q is nonzero. Discard singular samples. For every S, rank W[S] <= min(k,rho_D(S)) for every nonsingular sample, because all symbolically zero minors remain zero. For a fixed independent set T of size t<=k, the determinant of the first t columns of W[T] has a numerator of degree <=N+t after multiplying by det Q: by Cauchy-Binet it is the sum of complementary minors times H-minors. This polynomial is nonzero because H can specialize to select columns B' corresponding to a nonzero minor of M[T,B']. The probability of losing full rank or det Q singular is <=(2N+t)/q by the polynomial zero bound. The latter bound follows by induction on number of variables (Schwartz-Zippel).

Let U=N+p+k+2 and choose a prime q>=8U^3, q<=16U^3 (Bertrand's postulate; trial search is polynomial in explicit input length, taking k=min(k,p) when p>0). Use k+1 independent samples. There are at most (p+1)^k independent sets of size<=k. For each, probability of failure in all samples is <=(2N+k)^ {k+1}/q^{k+1}. Union bound shows total failure probability <=(p+1)^k ((2N+k)/q)^{k+1}<1/3. For every S, an independent subset of size min(k,rho(S)) exists, so with this single joint success event

    min(k,rho_D(S)) = max_j rank(W_j[S])  for ALL S subset P.

The empty maximum is defined as zero. Always a lower bound, exact simultaneously with the stated probability; no claim of a certified deterministic rank oracle. The source-coordinate storage is O((k+1) p k log q) bits, graph and samples generated in polynomial time times a function of k (inverting an N-square matrix, no hidden exponential output). This observer covers subsequent source restrictions and union queries on the unchanged graph at that truncation. Rank errors under a single sample are real and must not be ignored.

For a fixed sample ensemble one can formulate a bounded-arity CSP for a dependent k-set: distinct chosen sources a_i, and for each nonsingular sample, a nonzero coefficient vector lambda such that sum_i lambda_i W_j[a_i,ell]=0 for every column ell. Normalize one nonzero coefficient to 1 using a guessed index and binary constraints. Introduce multiplication and partial sum variables so all constraints have arity <=3 and domain size polynomial in q,p. There are O(k^3) variables/constraints for k+1 samples; standard constraint-assignment consistency gives a multicolored clique instance in FPT construction time. A truly dependent set always succeeds; with the joint success event, no independent set succeeds. This randomized reduction is superseded for exact complexity classification by the deterministic common-cut theorem, but the probabilistic rank observer remains potentially useful.

Finite checks: 180 small deterministic-seed graphs, half permitting cycles, up to five sources; four field samples over fixed prime 1009. Test all source subsets, all projection widths 1..p, compare against independent integer augmenting-path flow. This is NOT a probabilistic experiment establishing the theorem's error bound; fixed test field/sample count differ from the uniform theorem prescription. Seeded tests observed 13 individual rank losses but none in the four-sample ensemble. Two extra assertions force singular-cycle and zero-projection cases. Actual output:

```json
{
  "models": 180,
  "cyclic_models": 90,
  "source_subsets": 2796,
  "flow_checks": 2796,
  "unprojected_rank_checks": 11184,
  "projected_rank_checks": 48608,
  "ensemble_checks": 12152,
  "decision_checks": 630,
  "singular_samples": 0,
  "individual_rank_losses": 13,
  "ensemble_rank_losses": 0,
  "rank_overestimates": 0,
  "failures": 0
}
```

Reproduce with modern JS, no packages:

```js
console.log((function(){
 let seed=0xec491431, F=1009, stats={models:0,cyclic_models:0,source_subsets:0,flow_checks:0,unprojected_rank_checks:0,projected_rank_checks:0,ensemble_checks:0,decision_checks:0,singular_samples:0,individual_rank_losses:0,ensemble_rank_losses:0,rank_overestimates:0,failures:0};
 const rnd=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n},mod=x=>((x%F)+F)%F, pop=x=>{let t=0;for(;x;x&=x-1)t++;return t};
 function pow(x,e){let y=1;while(e){if(e&1)y=mod(y*x);x=mod(x*x);e>>=1}return y}
 function elim(A,cols,normalizeAll=false){A=A.map(x=>x.slice());let r=0;for(let c=0;c<cols&&r<A.length;c++){let i=r;while(i<A.length&&!A[i][c])i++;if(i===A.length)continue;[A[r],A[i]]=[A[i],A[r]];let z=pow(A[r][c],F-2);for(let j=c;j<A[r].length;j++)A[r][j]=mod(A[r][j]*z);for(let i=normalizeAll?0:r+1;i<A.length;i++)if(i!==r&&A[i][c]){let t=A[i][c];for(let j=c;j<A[i].length;j++)A[i][j]=mod(A[i][j]-t*A[r][j])}r++}return[r,A]}
 function inverse(A){let n=A.length,[r,B]=elim(A.map((x,i)=>x.concat(Array.from({length:n},(_,j)=>i===j?1:0))),n,true);return r===n?B.map(x=>x.slice(n)):null}
 function flow(n,E,p,y,S){let s=n,A=Array.from({length:n+1},()=>[]);function add(u,v){let i=A[u].length,j=A[v].length;A[u].push([v,j,1]);A[v].push([u,i,0])}for(let[u,v]of E)if(u!==v)add(u,v);for(let i=0;i<p;i++)if(S&(1<<i))add(s,i);let f=0;for(;;){let prev=Array(n+1).fill(null),q=[s];prev[s]=[-1,-1];for(let j=0;j<q.length&&!prev[y];j++){let u=q[j];for(let i=0;i<A[u].length;i++){let[v,rev,c]=A[u][i];if(c&&!prev[v]){prev[v]=[u,i];q.push(v)}}}if(!prev[y])return f;for(let v=y;v!==s;){let[u,i]=prev[v],a=A[u][i];a[2]--;A[v][a[1]][2]++;v=u}f++}}
 function check(ok,msg){if(!ok){stats.failures++;throw Error(msg)}}
 function model(p,h,cyclic){let y=p+h,n=y+1,E=[];for(let a=0;a<p;a++)E.push([a,p+rnd(h+1)]);for(let u=p;u<y;u++)for(let v=p;v<=y;v++)if(u!==v&&(cyclic||u<v)&&rnd(4)===0){E.push([u,v]);if(rnd(5)===0)E.push([u,v])}return{p,n,y,E}}
 function sample(E,p,y){let m=E.length,A=Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>i===j?1:E[i][1]===E[j][0]?mod(-rnd(F)):0)),I=inverse(A);if(!I){stats.singular_samples++;return null}let exits=E.map((e,i)=>e[1]===y?i:-1).filter(i=>i>=0),M=Array.from({length:p},(_,i)=>exits.map(j=>I[i][j])),R=exits.map(()=>Array.from({length:p},()=>rnd(F))),W=M.map(row=>Array.from({length:p},(_,j)=>mod(row.reduce((s,v,i)=>s+v*R[i][j],0))));return{M,W,b:exits.length}}
 for(let z=0;z<180;z++){
  let p=2+rnd(4),h=2+rnd(3),cyclic=z%2===0,{n,y,E}=model(p,h,cyclic);stats.models++;if(cyclic)stats.cyclic_models++;
  let samples=Array.from({length:4},()=>sample(E,p,y)).filter(Boolean);check(samples.length>0,"all sample inverses singular");
  let fail=Array(p+1).fill(false),obs=fail.slice();
  for(let S=0;S<(1<<p);S++){let ids=Array.from({length:p},(_,i)=>i).filter(i=>S&(1<<i)),t=ids.length,r=flow(n,E,p,y,S);stats.source_subsets++;stats.flow_checks++;
   for(let o of samples){let a=elim(ids.map(i=>o.M[i]),o.b)[0];check(a<=r,"unprojected overestimate");stats.unprojected_rank_checks++}
   for(let k=1;k<=p;k++){let expected=Math.min(k,r),best=0;for(let o of samples){let a=elim(ids.map(i=>o.W[i].slice(0,k)),k)[0];stats.projected_rank_checks++;if(a>expected){stats.rank_overestimates++;check(false,"projected overestimate")}if(a<expected)stats.individual_rank_losses++;best=Math.max(best,a)}stats.ensemble_checks++;if(best!==expected)stats.ensemble_rank_losses++;check(best===expected,"ensemble rank loss");if(t===k){fail[k]||=r<k;obs[k]||=best<k}}
  }
  for(let k=1;k<=p;k++){check(fail[k]===obs[k],"decision mismatch");stats.decision_checks++}
 }
 check(inverse([[1,F-1],[F-1,1]])===null,"forced singular cycle");
 check(elim([[0,0],[0,0]],2)[0]===0&&elim([[1,0],[0,1]],2)[0]===2,"forced projection loss");
 return stats;
})());
```

Future question: a deterministic, efficiently verifiable algebraic coordinate (or certified rank condenser) for all source sets without repeated full graph queries; avoid treating a random lower bound as exact. The exact combinatorial important-separator coordinate is already available.
