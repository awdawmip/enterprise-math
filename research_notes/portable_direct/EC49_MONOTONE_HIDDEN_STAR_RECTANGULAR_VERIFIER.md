# EC49 — Monotone hidden-star branches and two-factor rectangular verification

Status: AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External finite directed-cut observer, not native X6/BRC transfer. This note advances the unbounded hidden-center boundary in the verified predecessor b301f08d484de57b44f8860a1aa82f5478fa459e:research_notes/portable_direct/EC49_REFERENCE_TERMINAL_TORSO_HIDDEN_COMPONENT_VERIFIER.md (blob ba93cdd3b03ae914a0f061ed49a4bec7f65ba90a). It reuses the corrected two-block reference-anchor proof at 573a15238515c96787ca1adb545380de26eb9d7d, and the integer-reference global lower cut-flow verifier at 184aafaf7a5ea604f519364ef9f080970ef34d26. Frozen predecessor science: seed 20261128, 350 models, 1002 positions and capacity trajectories unchanged; no replay. Independent supplementary experiment below has a different declared seed. Native BRC16943 physical archive still not recovered; historical 25<=M14<=27, next structure 2046 unchanged.

Account entry pair verified at immutable main 76f50d2bede5b9ae4ce35e7320c1bf96fb7e4bfb (entry blobs 25ae05640c7920104820dba91a1df5e9fafca25e / 108cd58e0458070b5f1a8171d2f66c8c3d0aa613), global P000 startup projection matched V4 canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview human/machine and research/journal rules read. Normative Source 8a0ff3675e82969618e13f7290ca66a24daaf798: continuation, portable, Source P000 V5, Heartbeat, joint observer preservation, research method and residual-first rules read. Backend authenticated control read does not grant execution. Owner read r4-20261130-1233Z-leased SUCCEEDED with 552 tasks and empty LEASED at 2026-11-30T12:34:26.093642Z, fixed Source 8a0ff3675e82969618e13f7290ca66a24daaf798. Exact topic r4-20261130-1233Z-ec49as SUCCEEDED with NO_CANONICAL_PUBLICATION_DIRECTORY at 12:37:21.505947Z, Source ec2e0c96394c64da59b11fcbb7f622711ab4aed4. Identity unconfirmed / TASK_RESEARCH; independent portable continuation, no shared CLAIM or substitute identity. Activity association and canonical integration pending.

## 1. Scope and exact branch coordinates

Let h(U), K(U) be the globally normalized projected minimum cuts of a finite nonnegative integer reference network H and arbitrary nonnegative rational candidate C, with fixed source/sink and common free terminals P, k=|P|. Both functions are nonnegative submodular. Let r>=0 be an integer. The full observer T_r returns x for x<=r and a distinct top symbol otherwise. Reuse the global lower test: K(U)>=h(U) when h(U)<=r, and K(U)>r when h(U)>r. We establish a new upper verifier after this lower test.

Assume a supplied visible separator S, |S|=s. For each fixed visible assignment sigma on S, the true reference projection has the form
h_sigma(U)=c_sigma+sum_i g_i(U cap P_i),
where the P_i are disjoint nonempty blocks of the remaining terminals. Each g_i has a two-branch modular representation
g_i(x)=min(H_i0(x),H_i1(x)),
H_i0(x)=c_i0+sum_p a_ip x_p,
H_i1(x)=c_i1+sum_p b_ip x_p,
with a_ip>=b_ip. Constants may include pin/visible assignments and global normalization; no separate local renormalization of h or K is used in verification. This representation holds if after fixing S the reference consists of independent stars, one hidden center per block, leaf-center arcs of arbitrary nonnegative integer capacity, arbitrary pin unary terms on both leaves and centers, and possible fixed-pin constants. The slope difference a_ip-b_ip is the sum of capacities in both directions between leaf p and its center. There may be zero capacities and nonzero extremes. The preceding <=2-boundary exact elimination can first eliminate hidden subcomponents relative to the leaves and retained centers, provided the resulting reference has this structure; no observation of retained center labels is assumed.

Call p switchable if a_ip>=0>=b_ip. Other leaves are exceptional: either a_ip<0 (both slopes strictly negative) or b_ip>0 (both slopes strictly positive). For a cell, obtain its true minimum m_sigma by separately minimizing each modular branch and taking the lesser branch value, summing constants. Let gamma_p=-a_ip for the negative exception or b_ip for the positive exception. If gamma_p>r-m_sigma, p has its preferred label in every low state of that cell: flipping a wrong label improves both branches by at least gamma_p, hence improves their minimum by at least gamma_p, and the improved state is at least m_sigma. If m_sigma>r skip the cell entirely. After this pruning, let d be an upper bound on the number of remaining exceptional leaves in any one block in any non-skipped cell. Fixed wrong labels with gamma_p<=r-m_sigma are enumerated, not erased.

## 2. Monotone active-branch rectangle lemma

Fix all exceptional labels in one block; only switchable coordinates remain. Their H0 slopes are nonnegative and their H1 slopes nonpositive. Moreover H0-H1 is coordinatewise nondecreasing. Thus the optimality region of branch 0 is a down-set, and that of branch 1 an up-set (ties may belong to both). If branch z is optimal at U, every state obtained by moving any subset of the switchable coordinates of U back towards branch anchor A_z (all zero for z=0, all one for z=1) stays in the same optimality region and has branch cost <= the cost at U. Throughout this anchored subcube the true projected g is exactly that modular branch. Proof: for branch 0 the intermediate states are subsets of U on the switchable variables; both H0 and H0-H1 cannot increase. For branch 1 the intermediate states are supersets of U; both H1 and H1-H0 cannot increase. This remains true with arbitrary fixed exceptional and separator labels, arbitrary branch bias, zero slopes and ties.

In particular, a single hidden star with no exceptional leaves has an upper verifier using at most 2(k+1) pinned candidate mincuts after the lower test: for each branch anchor, test its actual projected value and every one-coordinate move from it, whenever the true globally normalized reference value is <=r. This is sufficient even if the branch is never optimal at its anchor (then it is never optimal anywhere). To prove sufficiency, take a low target and an optimal branch. On the anchored subcube, K-h is nonnegative by the lower test and submodular in the deviation variables: subtraction of modular h preserves submodularity and complementing *all* variables in that block preserves it. All queried anchors and one-coordinate moves belonging to the subcube have zero difference; by submodularity, the union of any number of singletons has difference <=0 using the zero anchor. Therefore K=h at the target. If no switchable variables remain, the anchor itself is the entire cell. For a pure star this bypasses the clique torso of width k-1 and does not depend on r or the candidate graph size except for polynomial mincut arithmetic.

## 3. Two-factor rectangular rule and global reduction

For a non-skipped separator assignment take a true conditional minimizing anchor A (computed as in §1). The corrected two-block theorem cited above applies to the true additive reference projection: after global lower verification it suffices to check all low states varying from A in at most two blocks. To verify such a one/two-block cell, fix all other blocks to A, fix forced exceptional labels, enumerate the remaining exceptional labels of the active blocks (at most 2d bits), and enumerate branch choices (at most four). For each chosen active branch, use its all-zero or all-one anchor on the switchable coordinates. Test all states in the Cartesian product of the anchor and each single-coordinate move for each active block, discarding high reference states. It is safe to test even if the chosen branch is not optimal at a tested state: always compare true h and K, never conditional H_z as a lower bound.

Proof of sufficiency: let U be any low target in the one/two-block cell, select a branch optimal in each block at U, and use the exceptional labels of U. Let I,J be sets of deviations from their branch anchors, allowing an empty second block. By §2, every state in the rectangle of sub-deviations of U is low, both branches remain optimal, and h is modular on that rectangle. Define F(I',J')=K(state)-h(state). Then F>=0 and for fixed J' it is submodular in I'; for fixed I' it is submodular in J'. If all entries with |I'|<=1 and |J'|<=1 have F=0, fix a singleton or empty I' and apply submodular union repeatedly to the J' variables, giving F(I',J')<=0 for all J'. Nonnegativity gives equality. For any such J', apply the same argument in I' to prove F(I',J')=0 on the whole rectangle. A missing or empty direction is simply the one-dimensional case. This proof does not use joint submodularity after complementing only one factor, which would be false in general. It also never pays a conditional hidden label as though it were a true lower bound. Combining with the corrected two-block theorem proves the complete upper condition on the original observer domain. Necessity holds because every tested low terminal state belongs to that original domain.

The preceding two-block theorem's dependence on global lower is essential and retained. For clarity: in a conditionally additive reference cell with minimizing A and low U, set W=U cap A and X_i=W with block i replaced by U_i; union submodularity bounds K(U) by sum K(X_i)-(l-1)K(W). Let T_i=A with block i replaced by U_i, and T_ij=T_i with block j replaced by U_j cap A_j. Intersection submodularity bounds K(X_i) by sum_{j!=i} K(T_ij)-(l-2)K(T_i) for l>=3. All states are low by block minimum/submodularity, the h identities are exact by additivity, and lower payments at W,T_i and two-block upper checks prove the assertion. For l<=2 the target is already in scope. This is the verified algebraic route, not the superseded one-block anchor inequality.

## 4. Complexity

With k_i switchable counts, one/two-block tests for fixed exceptional labels and branches require at most (k_i+1) or (k_i+1)(k_j+1) pinned candidate mincuts. Sum over singles and pairs is O((sum_i(k_i+1))^2)=O((k+1)^2), since each block contains at least one free terminal; the empty-cell case needs just one. Multiply by at most 4*2^(2d) exception/branch choices and 2^s separator assignments. Computing the reference branch coordinates and true conditional minimum from the supplied structure, evaluating tested reference states, and performing exact rational candidate mincuts all take polynomial time in the binary input L (r also binary encoded). Thus after global lower:
T_upper = O(2^(s+2d) (k+1)^2 poly(L)).
No bound on hidden star degree, leaf count, global number of independent hidden centers, r magnitude, or candidate common denominator is required. For one center and d=0 the upper query count is linear. The graph input version can obtain the branch form directly from incident arcs and fixed-label terms; when using the predecessor's <=2-boundary elimination, its at-most-four pinned mincuts per eliminated component and integer coefficient reconstruction are polynomial preprocessing. The separator and structural partition are supplied; finding a suitable separator with these parameters is not claimed.

For clarity, the earlier lower theorem is stated for the rooted Hall reference and an empty-terminal baseline; its generic cut-flow primitive extends to the present global-minimum normalization directly. Compute one unrestricted maximum flow in each original network, integer in H and rational in C. For every fixed-terminal extension cut, the residual cut capacity equals the original cut capacity minus that network's unrestricted flow value, by flow conservation. Hence both projected residual networks give exactly h,K; reverse residual arcs introduce no new undirected adjacency, and the reference remains integral. For each j=1,...,r+1 apply the earlier M_j(C_res,H_res) primitive to minimize K subject to h>=j, checking >=j for j<=r and >r for j=r+1. This proves precisely the lower certificate used here, with time N*2^O(w+1)*(r+2)^O(w+1)*poly(L) on the supplied decomposition including the pins. If the decomposition excludes the two pins, adding both to each bag raises width by at most two. Thus the extension uses the actual generic lemma and not an unsupported claim about the scope of its original Hall corollary.

Combining with the prior integer-reference lower cut-flow algorithm on a supplied width-w joint decomposition of the ORIGINAL reference/candidate graph gives Full Rational Verification in FPT(r,w,s,d) for this class (and FPT(r,w) when s,d are bounded constants, including disjoint sign-straddling hidden stars). No clique expansion enters the upper algorithm or the lower decomposition. This claim relies on the cited predecessor lower theorem, not on a new implementation of that DP. In the pure disjoint-star case all stars may have arbitrarily many leaves and arbitrarily biased centers. Relative to earlier double-zero bond theorem, nonzero extremes are permitted and upper checks still polynomial. The general FPT(r,w) problem for arbitrary hidden reference networks is open.

## 5. Exact limits

Cross-block joint tests cannot be discarded. Take two one-leaf factors g1(x)=x and g2(y)=1-y, each realizable as a sign-straddling star with a biased hidden center: for the first H0=x,H1=2+(1-x), and for the second H0=2+y,H1=1-y. h=x+1-y, K=h+x(1-y). The candidate is realized by adding one directed unit arc from x to y. At anchor (0,1) and each single-block change the difference is zero; at (1,0), h=2 and K=3. At r=2 global lower and all one-block checks pass, but full fidelity fails. The pair rule finds it.

Unconditioned extreme/singleton checks are insufficient for arbitrary leaf unary terms. Take a four-leaf bidirected unit star with leaves a,b,c,d and pin penalties 4(1-a)+4d. The global baseline is 1, and h(U)=4(1-a)+4d+min(|U|,4-|U|)-1. Add arc b->c of capacity 1, giving K=h+b(1-c), with unchanged baseline. At r=1, all low extreme/singleton/co-singleton states agree (the only such low states are {a} and {a,b,c}, both zero); but {a,b} has h=1,K=2. Here the exceptional slopes are both negative for a and both positive for d; pruning fixes a=1,d=0, and the conditioned single-star rule sees the error. This example refutes ignoring exceptional coordinates, not the general FPT target.

## 6. Reproducible independent finite checks

The following exact JS experiment was actually executed. All cut capacities and energy comparisons use BigInt; integer bit masks and deterministic 32-bit LCG only enumerate bounded state sets. Candidate denominator is D=10^35+19,3,or 1; reference raw cuts are integer, candidate raw cuts use numerator units, and comparison uses h*D. The reference and candidate projected values are independently obtained by full hidden-assignment cut enumeration; reference factorization is checked against the raw table. Tests include a candidate copied exactly, added rational arcs of zero cost at a global reference anchor, a new hidden-path gadget, capacity reductions and arbitrary extra relations; arbitrary center and leaf unary terms and a one-visible-separator subset are included. The checker implements branch rectangles, forced exception pruning, and the complete reduced query-set decision after the lower test. It uses tables, not production maxflow or the lower treewidth DP; no large-instance runtime claim. The general theorem follows from the proof, not from finite testing.

Actual output:
```json
{
  "models": 180,
  "high_denominator_models": 60,
  "separator_models": 90,
  "raw_reference_cuts": 74976,
  "raw_candidate_cuts": 89952,
  "projected_states": 16144,
  "nonzero_extreme_models": 176,
  "factorization_checks": 16144,
  "branch_affine_checks": 17792,
  "branch_box_checks": 32940,
  "radius_cases": 1080,
  "lower_pass": 883,
  "full_pass": 493,
  "upper_error_after_lower": 390,
  "reduced_queries": 30256,
  "forced_exception_occurrences": 1374,
  "unforced_exception_occurrences": 1630,
  "inconsistencies": 0
}
```

Executable script (Node.js; no dependencies):
```js
function experiment(){
  let state=20261130;
  const rand=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>8)%n;};
  const out={models:0,high_denominator_models:0,separator_models:0,raw_reference_cuts:0,raw_candidate_cuts:0,projected_states:0,nonzero_extreme_models:0,factorization_checks:0,branch_affine_checks:0,branch_box_checks:0,radius_cases:0,lower_pass:0,full_pass:0,upper_error_after_lower:0,reduced_queries:0,forced_exception_occurrences:0,unforced_exception_occurrences:0,inconsistencies:0};
  const assert=(x,msg)=>{if(!x){out.inconsistencies++;throw Error(msg);}};
  const label=(mask,i)=>i===-1?1:i===-2?0:(mask>>i)&1;
  const cut=(edges,mask)=>{let x=0n;for(const [u,v,c] of edges)if(label(mask,u)&&!label(mask,v))x+=c;return x;};
  const min=a=>a.reduce((x,y)=>x<y?x:y);
  function project(edges,n,m,key){const vals=[];for(let u=0;u<(1<<n);u++){let best=null;for(let z=0;z<(1<<m);z++){const x=cut(edges,u|(z<<n));out[key]++;if(best===null||x<best)best=x;}vals.push(best);}return vals;}
  const bits=mask=>{const a=[];for(let i=0;mask;i++,mask>>>=1)if(mask&1)a.push(i);return a;};
  const maskOf=a=>a.reduce((m,i)=>m|(1<<i),0);
  for(let model=0;model<180;model++){
    const k=4+rand(4),s=model%2,n=k+s,m=1+rand(3),sep=k;
    const groups=Array.from({length:m},()=>[]);
    for(let i=0;i<k;i++)groups[i<m?i:rand(m)].push(i);
    const direct=[],local=groups.map(()=>[]);
    const add=(es,u,v,c)=>{if(c>0)es.push([u,v,BigInt(c)]);};
    if(s){add(direct,-1,sep,rand(5));add(direct,sep,-2,rand(5));}
    for(let i=0;i<m;i++){
      const z=n+i, es=local[i];
      add(es,-1,z,rand(6));add(es,z,-2,rand(6));
      if(s){add(es,sep,z,rand(4));add(es,z,sep,rand(4));}
      for(const p of groups[i]){
        add(es,p,z,rand(5));add(es,z,p,rand(5));
        if(model%3!==0){add(es,-1,p,rand(6));add(es,p,-2,rand(6));if(s){add(es,sep,p,rand(4));add(es,p,sep,rand(4));}}
      }
    }
    const ref=direct.concat(...local),D=model%3===0?10n**35n+19n:model%3===1?3n:1n;
    out.models++;if(D>3n)out.high_denominator_models++;if(s)out.separator_models++;
    const raw=project(ref,n,m,"raw_reference_cuts"),base=min(raw),h=raw.map(x=>x-base),globalAnchor=h.indexOf(0n);
    if(h[0]>0n||h[h.length-1]>0n)out.nonzero_extreme_models++;
    const cand=ref.map(([u,v,c])=>[u,v,c*D]);
    const vertices=[-1,-2,...Array.from({length:n},(_,i)=>i)];
    let extra=0;const mode=model%6;
    if(mode>=1&&mode<=3){
      const options=[];for(const u of vertices)for(const v of vertices)if(u!==v&&!(label(globalAnchor,u)&&!label(globalAnchor,v)))options.push([u,v]);
      for(let t=0;t<3;t++){const [u,v]=options[rand(options.length)],c=BigInt(1+rand(6));if(mode===3&&t===0){const z=n+m;extra=1;cand.push([u,z,c],[z,v,c]);}else cand.push([u,v,c]);}
    }else if(mode===4){for(let j=0;j<cand.length;j++)if(rand(4)===0)cand[j][2]/=2n;}
    else if(mode===5){for(let t=0;t<3;t++){const u=vertices[rand(vertices.length)],v=vertices[rand(vertices.length)];if(u!==v)cand.push([u,v,BigInt(1+rand(6))*D]);}}
    const kr=project(cand,n,m+extra,"raw_candidate_cuts"),kb=min(kr),K=kr.map(x=>x-kb);
    out.projected_states+=h.length;
    const cells=[];
    for(let sigma=0;sigma<(1<<s);sigma++){
      const fixed=sigma<<k,blocks=[];
      let anchor=fixed,rawMin=cut(direct,fixed);
      for(let i=0;i<m;i++){
        const mask=maskOf(groups[i]),z=n+i,es=local[i],branches=[];
        for(let b=0;b<=1;b++){
          const bm=fixed|(b<<z),c=cut(es,bm),slopes=groups[i].map(p=>cut(es,bm|(1<<p))-c);
          let am=0,mn=c;for(let j=0;j<groups[i].length;j++)if(slopes[j]<0n){am|=1<<groups[i][j];mn+=slopes[j];}
          branches.push({c,slopes,am,mn});
        }
        const [a,b]=branches;
        assert(a.slopes.every((x,j)=>x>=b.slopes[j]),"branch slope order");
        const exceptional=groups[i].filter((p,j)=>a.slopes[j]<0n||b.slopes[j]>0n),sw=groups[i].filter(p=>!exceptional.includes(p));
        const winner=a.mn<=b.mn?a:b;anchor|=winner.am;rawMin+=winner.mn;
        const value=(z,u)=>branches[z].c+groups[i].reduce((sum,p,j)=>sum+(u&(1<<p)?branches[z].slopes[j]:0n),0n);
        for(let u=mask;;u=(u-1)&mask){
          for(let z=0;z<2;z++){
            const hz=value(z,u);
            assert(hz===cut(es,fixed|u|(z<<(n+i))),"affine branch");out.branch_affine_checks++;
            if(hz<=value(1-z,u)){
              const swm=maskOf(sw),ba=z?swm:0,delta=(u^ba)&swm;
              for(let t=delta;;t=(t-1)&delta){
                const v=(u&~swm)|(ba^t);
                assert(value(z,v)<=hz&&value(z,v)<=value(1-z,v),"anchored branch rectangle");out.branch_box_checks++;
                if(t===0)break;
              }
            }
          }
          if(u===0)break;
        }
        blocks.push({mask,exceptional,sw,branches,value,group:groups[i]});
      }
      assert(h[anchor]===rawMin-base,"conditional minimizer");
      for(let u=0;u<(1<<k);u++){
        let v=cut(direct,fixed);for(const B of blocks)v+=min([B.value(0,u),B.value(1,u)]);
        assert(v===raw[fixed|u],"factorization");out.factorization_checks++;
      }
      cells.push({fixed,anchor,energy:rawMin-base,blocks});
    }
    for(let r=0n;r<=5n;r++){
      out.radius_cases++;
      const lower=h.every((x,u)=>x<=r?K[u]>=x*D:K[u]>r*D);
      const full=h.every((x,u)=>x<=r?K[u]===x*D:K[u]>r*D);
      if(!lower){assert(!full,"full implies lower");continue;}
      out.lower_pass++;if(full)out.full_pass++;else out.upper_error_after_lower++;
      let accepted=true;
      const check=u=>{if(h[u]<=r){out.reduced_queries++;if(K[u]>h[u]*D)accepted=false;}};
      for(const cell of cells){
        if(cell.energy>r)continue;check(cell.anchor);
        const blocks=cell.blocks,remaining=r-cell.energy,sets=[];
        for(let i=0;i<m;i++){sets.push([i]);for(let j=i+1;j<m;j++)sets.push([i,j]);}
        for(const pair of sets){
          const active=pair.reduce((v,i)=>v|blocks[i].mask,0);
          let fixed=cell.anchor&~active,exceptions=[];
          for(const i of pair){const B=blocks[i];for(const p of B.exceptional){const j=B.group.indexOf(p),a=B.branches[0].slopes[j],b=B.branches[1].slopes[j],prefer=a<0n,gamma=prefer?-a:b;
            if(gamma>remaining){if(prefer)fixed|=1<<p;out.forced_exception_occurrences++;}else{exceptions.push(p);out.unforced_exception_occurrences++;}
          }}
          for(let z=0;z<(1<<exceptions.length);z++){
            let f=fixed;for(let j=0;j<exceptions.length;j++)if(z>>j&1)f|=1<<exceptions[j];
            for(let branch=0;branch<(1<<pair.length);branch++){
              const options=pair.map((i,j)=>{const B=blocks[i],base=(branch>>j&1)?maskOf(B.sw):0;return [base,...B.sw.map(p=>base^(1<<p))];});
              if(options.length===1)for(const x of options[0])check(f|x);
              else for(const x of options[0])for(const y of options[1])check(f|x|y);
            }
          }
        }
      }
      assert(accepted===full,"reduced/full mismatch at model "+model+" radius "+r);
    }
  }
  // Four-leaf unit bidirected hidden star, plus pin penalties on a,d.
  const cnt=x=>bits(x).length;
  const ch=Array.from({length:16},(_,u)=>4*(1-label(u,0))+4*label(u,3)+Math.min(cnt(u),4-cnt(u))-1);
  const ck=ch.map((x,u)=>x+label(u,1)*(1-label(u,2)));
  const extreme=[0,15,...[0,1,2,3].flatMap(i=>[1<<i,15^(1<<i)])];
  assert(extreme.every(u=>ch[u]>1||ck[u]===ch[u]),"exception counterexample extreme tests");
  assert(ch[3]===1&&ck[3]===2&&ch.every((x,u)=>ck[u]>=x),"exception counterexample failure");
  // Two sign-straddling one-leaf factors g1=x, g2=1-y.
  const dh=[1,2,0,1],dk=[1,3,0,1];
  assert([0,2,3].every(u=>dh[u]===dk[u])&&dh[1]===2&&dk[1]===3,"cross-block pair necessity");
  return out;
}
console.log(JSON.stringify(experiment(),null,2));
```

## 7. Next scientific step

Remove or bound d without enumerating exceptional labels. Strict same-sign leaves may be cheap to flip and numerous even in a hidden star of treewidth one. Analyze the low integer deviation budget together with the monotone active-branch condition; the four-leaf counterexample shows that ignoring them is wrong. A second route is to generalize the rectangular argument to a hidden separator with several interacting hidden labels, where each active branch optimum region need not have a single monotone orientation. Preserve the proven lower verifier, true projection energies, and the full observer domain. No native BRC re-execution, formal Result, independent Review or canonical integration is claimed.
