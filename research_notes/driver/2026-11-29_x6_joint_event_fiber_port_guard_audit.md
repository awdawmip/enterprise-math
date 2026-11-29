# X6 joint event fibers: exact relative port guard and moving-chart obstruction

Date: 2026-11-29. Driver lane EM-DVR-DEBB5E; informed shared context, not an independent decisive review. Task RS-X6-NATIVE-ROTATION-DYNAMICS / TP2-6A1F9D8C2047E3B51C01. Prior contributors EM-EMF6D046-5A2844, EM-X6-DFD1FD, EM-X6CM-EDBD55 preserved.

## Exact inputs and control reconciliation

The original continuation dvr-20261129-0759-x6-selected-continuation-v1 SUCCEEDED; its as-of state HANDOFF_READY/NEEDS_DISPATCH, no actor/claim; required next operation is typed continuation_prepare under a legitimate RESEARCHER, exact predecessor claim MCP-68880a07cb8490c74cd8c7ff, comment 6953150582. No new ownership follows from this read. Its persisted_checkpoint explicitly confirms the later 32-chart proof and all three contributors, although the older durable_frontier lists only the signed-word proof. Source snapshot at admission d6166e4871b5acb7e9b230e48d41f3e093b69807; latest source observed at completion 9c4ea3fe039e8fb36092f894ffcebd533dbc87b6. Use higher persisted checkpoint, not outdated description. Retain its actual clock, branch and native triadic question.

Read 32-chart author proof at d6166e4871b5acb7e9b230e48d41f3e093b69807:research_artifacts/mcp/RS-X6-NATIVE-ROTATION-DYNAMICS/MCP-456b8f22a648400585024ffbcc1c2c94/7ec46ff81cd7ab42fcbb/X6_ROTATING_DIAGONAL_32_CHART_EQUIVARIANT_BUNDLE_20261117.md (blob 3f5e009851816e4c6a1494b04b4af4f9cae6be82). Prior Driver relative gluing 4f30945935ff0a07eb57bffb8947475eb7d8192e:research_notes/driver/2026-11-29_x6_signed_word_relative_gluing_audit.md retained. Source P000 V5 blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, spatial torsor definition blob e266c103cae02550c8bbaa794958f3423b41d151, triadic definition blob f95fd7a935ce16c875ac2756b299dfe2b7d9c8e5, Heartbeat time human definition ea4cb6eda83ce56fee37830bc04675ee7ea0ee4d, joint observer companion read. The source gives primitive coordinate adjacency and the triadic closure predicate, but does not by those definitions decide admissibility of a particular physical event. No new native physical calculation or BRC substitution is claimed.

## New theorem: joint versus independent lift

Use an internal raw anchor chart L=Z^6, signed unit letters S={±e_i}, v in {±1}^6 modulo sign, m>=1, K=mZv and q:L->Q=L/K, as in the author's bundle. Consider a candidate ordered incident configuration (c,p1,p2,p3) of four spatial Cells. Time, branch, source provenance and other decoration are separate retained labels; p_i here are spatial endpoint variables, not an assertion about the actual Port schema.

The diagonal K action adds the same k to every Cell. The quotient by this common action is exactly Q × L^3 by
  [(c,p1,p2,p3)] -> (q(c),p1-c,p2-c,p3-c).
Surjectivity: choose any lift c of q(c) and set p_i=c+d_i. Injectivity: two tuples with equal code have c'-c in K and all p_i'-p_i=c'-c. This proves a bijection of quotient sets (and groups once a raw anchor is chosen). For independent Cell projections, the natural map from this joint quotient to Q^4 is (q(c),d1,d2,d3) -> (q(c),q(c)+q(d1),q(c)+q(d2),q(c)+q(d3)); its kernel is K^3, so there is the short exact sequence 0->K^3->(L^4)/diag(K)->Q^4->0. In additive linear coordinates the lost independent repair module has rank three. This is not an unrestricted set-encoding bit lower bound.

**Primitive-port uniqueness versus admissibility.** q restricted to S is injective: a nonzero s-t has support <=2, whereas every nonzero element of K has support 6. Consequently if primitive incidence was already certified and retained, q(p_i)-q(c) uniquely determines its signed direction s_i. But the product projection cannot decide primitive incidence on arbitrary lifts. For a signed direction s and nonzero k in K, (c,c+s) is a primitive coordinate edge whereas (c,c+s+k) is not, yet their two quotient Cells are identical. The latter displacement has at least five nonzero entries. In particular, even if two other endpoint displacements are genuine signed coordinate edges, independently shifting just the first destroys the ordered triple's primitive-coordinate-incidence guard while preserving all four projected Cells. This is a strict obstruction to using separate moving-chart Cell codes as a complete input for an incidence test, not a counterexample to P000 or a claim that a chosen triple is TRIADIC_CLOSURE_E.

**Conditional transfer square.** Under g in H, set v'=gv, gK=K', transform the common source and the relative offsets by (c,d1,d2,d3)->(gc,gd1,gd2,gd3) in a chosen shared anchored chart. The joint quotient is equivariant by the exact identity g(p_i-c)=gp_i-gc. Primitive-coordinate incidence descends to the joint quotient and is preserved by the candidate signed monomial g. Any additional event guard P and output must separately factor through this joint quotient (invariance under simultaneous K translation, with time/branch/labels retained), and be equivariant under the transported observer if one claims a transfer. Necessity of factorization: two lifts of the same quotient must have identical guard result and output quotient. Sufficiency: define the guard and output on an arbitrary representative; fiber constancy makes it well-defined. Thus the common-source relative model repairs precisely the spatial incidence defect above. It does not repair an absolute Cell-ID guard: source equality between independently coded events can still fail, e.g. c versus c+mv. For a fixed external source reference, the equality observer is not constant on the common K fiber, so retain actual source identity/depth or a proved equivalent witness. Time is not shifted with spatial depth; retaining a phase alone is not certified to preserve time.

For a triple whose relative offsets are already signed letters, the joint code reduces to q(c) and the exact three signed letters with actual provenance/time and source identity where required. If one has a real native event, test its exact source witness and closure law; a product quotient is not a certificate. No claim that the physical guard is invariant or that any particular triple closes; no native physical rotation, Result acceptance or parent closure.

## Executed finite arithmetic crosscheck

Executed in JS integer arithmetic, all values small exact integers. All 32 normalized sign charts and m=1,2,3,5,7 (160 chart/modulus cases). 9,600 port/lift checks (all 12 signed units and k=-2,-1,0,1,2), including 7,680 nonzero-shift primitive-guard failures with identical quotient codes. All 153,600 ordered distinct-axis triple/chart/modulus cases verify relative incidence and independent-shift counterexample, and 153,600 verify the candidate mixed-sign even-3-cycle moving-kernel transfer. No discrepancies. Proof above supplies the unbounded result. This is static integer algebra, not a native event or typed BRC execution.

Executable check (JS, no external dependencies):
```js
const add=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]), eq=(a,b)=>a.every((x,i)=>x===b[i]), mul=(k,a)=>a.map(x=>k*x), zero=Array(6).fill(0);
const S=Array.from({length:12},(_,j)=>Array.from({length:6},(_,i)=>i===Math.floor(j/2)?(j%2?-1:1):0));
const V=Array.from({length:32},(_,j)=>Array.from({length:6},(_,i)=>i===5?1:(j&(1<<i)?-1:1)));
const key=(z,v,m)=>JSON.stringify([...z.slice(0,5).map((x,i)=>x-v[i]*z[5]),((z[5]%m)+m)%m]);
let charts=0, primitive=0, aliases=0, joint=0, squares=0;
for(const v of V)for(const m of [1,2,3,5,7]){
 charts++; if(new Set(S.map(s=>key(s,v,m))).size!==12)throw Error("port collision");
 for(const s of S)for(const k of [-2,-1,0,1,2]){
 const y=add(s,mul(m*k,v));if(key(y,v,m)!==key(s,v,m))throw Error("alias");
 const isPrimitive=S.some(t=>eq(t,y));if(isPrimitive!==(k===0))throw Error("guard");
 primitive++;if(k!==0)aliases++;
 }
 for(const s of S)for(const t of S)for(const u of S){
 if(new Set([s,t,u].map(x=>x.findIndex(y=>y!==0))).size!==3)continue;
 const d=[s,t,u], common=mul(m,v), shifted=d.map(x=>add(x,common));
 if(!d.every((x,i)=>eq(x,sub(shifted[i],common))))throw Error("joint");
 const bad=[add(s,common),t,u];
 if(key(bad[0],v,m)!==key(s,v,m)||eq(sub(bad[0],zero),s))throw Error("bad");
 joint++;
 const g=x=>[-x[2],x[0],x[1],x[3],-x[4],x[5]], w=g(v);
 if(!d.every((x,i)=>eq(g(x),sub(g(shifted[i]),g(common)))))throw Error("square");
 if(!d.every(x=>key(g(add(x,common)),w,m)===key(g(x),w,m)))throw Error("moving kernel");
 squares++;
 }
}
console.log({charts,primitive,aliases,joint,squares});
```

## Coordination next action

Use existing legitimate RESEARCHER continuation with exact live predecessor and verified higher frontier; not a Driver CLAIM. Keep the 32-chart algebra, relative gluing theorem and this joint-event obstruction. Next obtain an actual source-licensed Cell/Port/triadic event witness and verify closure, exact source identity and clock under the joint quotient; if a fixed observer is required, retain common depth. The original T6 current-flow query dvr-20261129-0759-t6-current-flow-v1 also SUCCEEDED, exactly 3 references and nonterminal RETURN_TO_OWNER. Pass4 v3 failed CAS; no repeat; new prescribed task-specific reconciliation dvr-20261129-0902-t6-reference-cas-continuation-v1 QUEUED at first receipt. No new review/reference or claim is asserted.
