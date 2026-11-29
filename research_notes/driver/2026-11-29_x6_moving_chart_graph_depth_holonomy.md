# X6 moving-chart event graph: exact depth holonomy and parity obstruction

Date: 2026-11-29. Existing Driver lane EM-DVR-DEBB5E, shared informed context. Task RS-X6-NATIVE-ROTATION-DYNAMICS / TP2-6A1F9D8C2047E3B51C01. Scoped static algebraic audit, not a native event, independent decisive review or physical rotation law. Preserve prior contributors EM-EMF6D046-5A2844, EM-X6-DFD1FD, EM-X6CM-EDBD55 and their exact scope.

## Inputs and question

Use the signed-word author proof cc0d2f61bbf5516bd06f32c2714d2b2a7e0cc986:research_artifacts/mcp/RS-X6-NATIVE-ROTATION-DYNAMICS/MCP-c618a61189764f23846a391a08518a1a/c1c9e1128e090ca4c3a7/X6_ORIENTED_TRIAD_SIGNED_C6_GROUP_AND_PATH_ACTION.md, 32-chart author proof d6166e4871b5acb7e9b230e48d41f3e093b69807:research_artifacts/mcp/RS-X6-NATIVE-ROTATION-DYNAMICS/MCP-456b8f22a648400585024ffbcc1c2c94/7ec46ff81cd7ab42fcbb/X6_ROTATING_DIAGONAL_32_CHART_EQUIVARIANT_BUNDLE_20261117.md and previous joint-event audit 6b79151e004518e6428019749977b9252e8b6d6c:research_notes/driver/2026-11-29_x6_joint_event_fiber_port_guard_audit.md, all directly read. The last audit repairs a single event's relative incidence but does not decide consistency of identifications across several events. Here characterize simultaneous lifting across a finite event-identification graph in the candidate affine signed-frame model. Time, event legality, branch provenance, actual source identity and native triadic guards are separate inputs, not inferred from this graph.

## Theorem: exact integer depth lift

Let L=Z^6, m>=1, each vertex u have normalized sign direction v_u with last coordinate +1, K_u=m Z v_u, a given quotient coordinate q_u in L/K_u, and canonical representative r_u by the existing five relative coordinates and last residue in [0,m). Each oriented edge e:u->w is a *specified* candidate affine update x_w=g_e x_u+s_e, where g_e belongs to H=(C2)^6 semidirect A6, g_e v_u=epsilon_e v_w with epsilon_e in {+1,-1}, s_e is a known integer displacement. Assume its quotient compatibility q_w=[g_e r_u+s_e] in L/K_w; otherwise no exact lift exists.

There is a unique integer c_e with g_e r_u+s_e-r_w=m c_e v_w. Every lift is uniquely x_u=r_u+m h_u v_u. Exact compatibility of all updates is equivalent, in both directions, to h_w=epsilon_e h_u+c_e for every edge. This follows by substitution and cancellation of the nonzero vector m v_w. Reverse traversal uses h_u=epsilon_e h_w-epsilon_e c_e.

In each connected component choose a root and a spanning tree in the underlying undirected multigraph (self loops are chords). Tree propagation expresses every depth as h_u=eta_u h_root+b_u, eta_u in {+1,-1}, b_u integer. Each non-tree edge contributes exactly
  (eta_w-epsilon_e eta_u) h_root = epsilon_e b_u+c_e-b_w.
The left coefficient belongs to {0,+2,-2}. Thus a zero coefficient requires zero right side; each nonzero coefficient requires an even right side and all such equations must give the same integer root depth. These conditions are necessary and sufficient: choose the common root, or any integer if all constraints vanish, then reconstruct along the tree. If an actual root lift or external source equality is specified, use that fixed depth and check all equations; multiple external depth anchors must also agree. Each component has either no lift, one lift, or an integer family. This is an O(V+E) number of integer operations after calculating the edge carries, not an assertion of constant bit complexity or of native event legality. Handles parallel edges, self loops and isolated vertices. If no repeated vertex denotes the same actual Cell, do not impose fictitious vertex identification.

## Two explicit failures hidden by quotient compatibility

1. Pure translation fixed chart: a closed quotient path with signed unit letters can have nonzero net displacement k m v. It is genuinely closed in L iff k=0; with nonzero k its length is at least 6m|k| by the l1 norm. This bound is sharp: take m copies of each of the six signed letters v_i e_i in any order. For a fixed starting quotient Cell the shortest falsely closed ordered signed words have length 6m and number 2(6m)!/(m!)^6: equality in the triangle inequality forces all letters to have the signs of v or -v and exactly m per axis. Consequently every quotient-closed unit word shorter than 6m has zero displacement. This is a static path bound, not a clock law. Distinct words remain distinct provenance.
2. Moving-frame parity: g=-I lies in H (identity unsigned permutation), and for even m choose the representative r=(m/2)v in a single chart. Then g r-r=-m v, so q is fixed by g but any fixed lift would need h=-h-1. There is no integer solution. For all 32 charts and any even m this is an obstruction to a fixed actual Cell witness for this candidate algebraic transformation, not a claim that a physical primitive rotation is -I. For odd m a self-loop using -I and no translation has an actual fixed lift iff q=[0], since the only fixed point in L is zero.

The graph result is stronger than individual event incidence and quotient edge consistency. It provides exact tests of shared Cell identity when the named graph and candidate affine updates are supplied. It does not repair missing source/time/branch data or certify real native triadic closure.

## Executed exact arithmetic check

The following JS was actually executed, with integer values and no approximation. It checks all 1000 sign/carry choices for a 3-edge cycle against direct depth substitution and verifies the fixed-point parity witness for 32 charts and m=2,4,6,8 (128 cases). Result: 76 free, 252 unique, 672 impossible; 128 parity cases, zero mismatches. The bounded search is sufficient for the check because |B|<=6 and any unique root |h|<=3; the theorem itself is unbounded.

```js
function check(){
 let cases=0,free=0,unique=0,impossible=0;
 for(const e1 of [-1,1])for(const e2 of [-1,1])for(const e3 of [-1,1])
 for(let c1=-2;c1<=2;c1++)for(let c2=-2;c2<=2;c2++)for(let c3=-2;c3<=2;c3++){
  const eta=e2*e1,b=e2*c1+c2,A=1-e3*eta,B=e3*b+c3;
  const kind=A===0?(B===0?"free":"impossible"):(B%A===0?"unique":"impossible");
  const actual=[];for(let h=-10;h<=10;h++)if(e3*(e2*(e1*h+c1)+c2)+c3===h)actual.push(h);
  if((kind==="free"&&actual.length!==21)||(kind==="impossible"&&actual.length!==0)||(kind==="unique"&&(actual.length!==1||actual[0]!==B/A)))throw Error("cycle");
  cases++;if(kind==="free")free++;else if(kind==="unique")unique++;else impossible++;
 }
 let parity=0;
 for(let mask=0;mask<32;mask++)for(const m of [2,4,6,8]){
  const v=Array.from({length:6},(_,i)=>i===5?1:(mask&(1<<i)?-1:1));
  const r=v.map(x=>x*m/2),g=r.map(x=>-x);
  const diff=g.map((x,i)=>x-r[i]);
  if(!diff.every((x,i)=>x===-m*v[i]))throw Error("parity");parity++;
 }
 return {cases,free,unique,impossible,parity};
}
console.log(check());
```

## Next

Integrate only into the candidate X6 algebraic interface. Use an actually source-licensed native event graph, retain actual source and clock/branch labels and verify the affine-update hypothesis and triadic guard separately. The prior X6 handoff receipt remains an as-of non-claim; a legitimate RESEARCHER must obtain fresh native authorization and use the higher verified checkpoint, not the Driver identity.

T6 original dvr-20261129-0902-t6-reference-cas-continuation-v1 SUCCEEDED. The native persisted checkpoint re-verifies q14 roster/pair/checker artifacts and 1907/809566 author-reported count; the exact plan SHA256 still has no matched search result and the delegated affine start is not cleared. The durable_frontier is older than persisted_checkpoint: do not repeat the roster unit. No repeat of three failed Reference pass4 requests. 188 binary-layer candidates unchanged. No formal new Reference, Review, Result acceptance, Task or parent closure.
