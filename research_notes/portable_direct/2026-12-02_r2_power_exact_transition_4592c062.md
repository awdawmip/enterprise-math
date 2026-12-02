# POWER: exact optimal mark counts through eight offsets above the high-erasure transition

Mother: OBJ-POWER-ROBUST-SPARSE-PERIOD-IDENTIFICATION. Research: informed PORTABLE, ChatGPT scheduled worker 6aca191dbd7c8191a2ba3714fcc5be7d, actual run 4592c062-0624-8332-b12b-f2927f17c414. Native researcher SID unconfirmed; no Task CLAIM, Result, independent review or admission. Author proof + executed exact finite checks. P000 and frozen scientific inputs unchanged. This is the external integer equality-partition observer of the original task, not an asserted native X6 or BRC arithmetic implementation.

## Provenance and scope
Selected prior author EM-DIRECT-0C386E / RA-B82240E8488EF5A1DA5186C4: 3893bdcde1a1fc4a99add05a562e0556f723e284:research_notes/portable_direct/2026-12-02_r1_power_high_erasure_sparse_b6af414b.md (blob 26dfd86c632744a685a029828e730b05926a5672). Reuse its cut lemma and prior one-sided linear hole construction, not a new claim for those results. Taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RTASK-POWER-HIGH-ERASURE-SPARSE-20260927.md blob e5eba05a132a4d1988c2e6924004c76f3bb97c07, publication TP2-89CBBF51A73C72E8AC03. Baseline read 6b40284e808edb8bf74ff07ffa9efaf02bcfd021:research_notes/power_span_erasures_20260923_16243626C61A/REPORT.md blob 78d8456b798855bc48d3df62d07840a78da22c72; original author EM-DIRECT-16243626C61A. Exact owner read request r2-4592c062-power-sparse-owner-read SUCCEEDED, publication same, actor and claim_id null, READY/NEEDS_DISPATCH as observed at 2026-12-02T06:11:15.479995Z; no write authority asserted. Global entry f7cc83c286262d04d20ed7e1cae33978caf10a6c, P000 projection canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, active worldview read. Allocation map 49622f2cb95d0b9d01a75ae217078c99751d4d74, reserve c675b22ef2ead253c1a375611c8cac3da0a2aa59, start a3444e8f6a3e82c9205975f2bfbd2c2ebb17d431, both exact full readback. Full roster 75 budget available; portable candidates from durable prior checkpoint paths (73); the role-restricted X6 zero-level mother stays deferred; selected level 1. No native operation write or unknown mutation in this unit.

## 1. Exact theorem
Let integers e>=1 and H=2e+s, s>=0. The inherited span optimum is A=H+e=3e+s. Let I={0,...,A}, N=A+1. For a support S in I, observe the labeled equality partition modulo an unknown order, under any <=e known unprotected mark erasures. Individually distinguish every r<=H from all other orders (orders>H one output class, not one signature). Let h_max(e,s) be the maximum number of holes N-|S| at this span with that property. Then for ALL e>=1 and offsets 0<=s<=8,

s       0 1 2 3 4 5 6 7 8
h_max   0 0 0 1 1 2 3 3 4.

In particular no savings at H=2e+1 or H=2e+2, completing two explicitly open cases in the selected frontier. At H=2e+5,...,+8 the optimal constructions improve the earlier generic floor(s/3) construction in its scope (s<e). H=2e result was already proved; included as comparison. H=2e-1 previous result remains unchanged, not re-proved. For all 0<=s<e, a new general bound is floor(s/3)<=h_max(e,s)<=2floor(s/3). The lower inequality is reused from prior Theorem I (or dense for floor(s/3)=0). The upper is new.

## 2. Reused cut and new boundary budget
For prime p and target r, C_p(S,r)=|S|-sum_c max_f |S intersect fine(c,f)|, coarse residues c mod r and fine residues f mod pr. Feasibility iff C_p>=e+1 for all 1<=r<=H and prime p with pr<=A, always including p=2. Explanation: equality of r and pr after erasing means at most one surviving fine class per coarse class; any failure of the fixed-point closure c_D(r)=r gives either a multiple prime alias or empty divisible differences (2r alias). Keep original counterexample S=(0,1,3,6) requiring prime3 and H=6,e=4,A=11 alias 4/8. All prime cuts checked, not parity-only general certification.

For I the parity cut is F_N(r)=r floor(N/(2r))+max(0,N mod (2r)-r). Every prime's cut is >=F_N(r) by the consecutive chain formula m-ceil(m/p)>=floor(m/2). Removing h holes reduces any cut by at most h. Removing one endpoint from a triple preserves a contribution of 1 for every prime; removing two adjacent endpoints/one middle etc is assessed by the actual remaining fine classes. A singleton has cut zero.

At r=H, the e+1 disjoint pairs are compulsory (full cut e+1). Thus every hole lies in J=[e+1,H-1]. Write r=H-d when 2r>N and 0<=d<=e+1. The cut at p=2 is N-r=e+1+d. A hole in either edge strip of J, [e+1,e+d] or [H-d,H-1], destroys its pair; all other holes are singletons. For d<=e+1 no two holes in J can belong to one pair, since J has diameter H-e-2<r. Consequently the TOTAL number of holes in the union of these two edge strips is <=d, not d on each side. This is the load-bearing new joint boundary budget. For d=0 the strips are empty. For all p the same pair/singleton loss holds, including p=2 when pr>A.

## 3. General upper bound (new)
Let t=floor(s/3), a=s-3t in {0,1,2}, and R=e+t+1=ceil(N/3). Then N=3R-(2-a). At r=R there are R chains, all of length 2 or 3 (for e>=1), full parity cut R=e+t+1. At most t holes can lie in [R,2R-1]: each is the unique middle of a triple or the second mark of a short pair, so its deletion destroys a separate unit of parity cut (independent of other holes). All holes outside this interval lie in the first t or last max(0,t+a-2)<=t positions of J. For 0<=s<e and t>=1, d=t satisfies 2(H-t)>N and d<=e+1, so the joint edge budget gives at most t further holes. For t=0 there are no outside holes. This proves h_max<=2t. More generally the proof applies whenever these d=t boundary conditions and R<=H hold. It also applies to s=8,e>=8 even at e=8 (t=2). This does not identify the optimum at s>=9.

## 4. Sharp small-offset upper bounds (e>=8)
For s=0,1,2 the preceding R argument gives zero, since t=0 (including e=8,s=2 etc.). For s=3,4,5 R=e+2; for s=6,7,8 R=e+3. The parity cut slack at R is t. For a 2- or 3-chain the full contribution is 1. Each selected hole consumes that unit except for deleting a triple endpoint alone (leaves a consecutive pair), or additional holes in the same chain after its cut has already been lost. Precisely for our J, all possible savings relative to "one per hole" are free endpoints of triples and the event of deleting BOTH optional marks of a short pair. In a triple with optional endpoint and optional middle, deleting both loses 1, so the endpoint still gives exactly one saving; the other endpoint is compulsory in each such case listed here. All other holes are unique middles or unique optional short-pair marks.

* s=3: J=[e+1,2e+2]. N=3R-2. The two short chains have residues e,e+1. Only one optional mark in each; no optional triple endpoint. Every hole costs a distinct unit. h<=1.
* s=4: N=3R-1. The only possible saving is deleting both marks of the short pair (e+1,H-1). The d=1 boundary budget forbids that, so h<=1.
* s=5: N=3R, all triples. The only possible free endpoints are e+1 and H-1; d=1 permits at most one. Hence h<=1+1=2.
* s=6: N=3R-2. The only possible savings are the complete short pairs (e+1,H-2),(e+2,H-1). Both cannot be removed: d=2 permits at most two edge holes total. At most one saving, h<=2+1=3.
* s=7: N=3R-1. The only possible savings are the free endpoints e+1,H-1 and deleting both marks of short pair (e+2,H-2). The free endpoints cannot both be deleted by d=1. The complete short pair and either free endpoint cannot coexist by d=2. Thus at most one saving, h<=3.
* s=8: general R+edge bound h<=4.

These upper bounds use only necessary parity constraints; constructive sufficiency below explicitly covers every prime.

## 5. Explicit matching supports (e>=8)
Remove the following holes from I. All lie in J, span unchanged:
s=0,1,2: none;
s=3,4: {e+1};
s=5: {e+1,e+2};
s=6: {e+1,e+3,2e+4};
s=7: {e+1,e+2,e+3};
s=8: {e+1,e+2,e+4,2e+5}.

For zero holes reuse dense sufficiency. For h>0, a lag with F_N(r)>=e+1+h is automatically safe for every prime. To identify the exceptions use F_N(r)>=ceil((N-r)/2) for small r, F_N(r)>=r for 2r<=N, and F_N(r)=N-r for 2r>N. At 3r<=N<=4r the exact formula is F_N(r)=N-2r. These give:
s=3,4: only r=H can have slack<h. All holes singleton there.
s=5: only r=e+2 and r=H-d (d=0,1).
s=6: only r=e+2,e+3 and r=H-d (d=0,1,2).
s=7: only r=e+3 and r=H-d (d=0,1,2).
s=8: only r=e+3,e+4 and r=H-d (d=0,1,2,3).
For clarity, at s=6,r=e+1 the full parity cut e+5 is enough; s=7,r=e+2 gives e+4; s=8,r=e+1,e+2 give e+7,e+5. For e>=8 each of these uses the exact 3r..4r formula; all remaining ranges covered by the preceding inequalities.

The high-r pair regions destroy at most d pairs for the displayed holes, all remaining holes singleton. For s=6 d=2 gives exactly two boundary holes e+1,H-2; for s=8 d=3 gives e+1,e+2,H-3, and d=1,2 give only the first 1,2 respectively. The other cases follow immediately by inspecting first/last d positions. All p obey these same costs.

The other exceptional r:
* s=5,r=e+2: all triples. Hole e+1 is first endpoint of its triple, preserving a consecutive pair for every p. Hole e+2 is a middle in a different triple, loss at most1. Slack=1.
* s=6,r=e+2: N=3r+1; e+1 is first endpoint of a triple; e+3 is a middle of a different triple; 2e+4=2r belongs to the four-mark residue0 chain. The last two holes cost at most1 each, slack2. r=e+3: holes e+1 and 2e+4 form one entire short pair, loss1 total; e+3 costs1, slack2.
* s=7,r=e+3: e+1 is first of a triple and costs zero relative to parity, e+2 is first of the only short pair, e+3 is middle of residue0; loss<=2, slack2.
* s=8,r=e+3: all triples; e+1 endpoint alone costs0, e+2 and 2e+5 are first/middle of same triple and cost1 together, e+4 is a middle in a different triple and costs1; loss2, slack2. r=e+4: e+1 and 2e+5 form one entire short pair (loss1), e+2 is first of another short pair (loss1), e+4 middle of residue0 (loss1); slack3.

In each case the comparison is to the full parity lower bound, not an assertion that the actual p>=3 loss equals parity loss. For an affected full triple, remaining consecutive pair contributes exactly1 for all primes; if a triple loses middle or two marks its contribution is >=0, and an affected length4 chain with one deletion has cut >=floor(4/2)-1=1 (removing one reduces any p-cut by <=1). Thus C_p(S,r)>=e+1 for all labels. Matching upper/lower for all e>=8.

## 6. Finite boundary proof and reproducible checks
For e=1..7 and s=0..8, exact finite exhaustion proves the remaining cases: all supports are I minus a subset of J by the compulsory lag H pairs, |J|<=14. Iterate all masks; a mask of cardinality <= the current feasible best need not be evaluated, because it cannot increase the maximum. For each candidate use all prime labels and the exact formula, precomputing each coarse chain's full fine counts and the optional masks. If h<=full cut slack, skip that label by the removal inequality; otherwise compute exact loss h minus the decrease of the sum of max fine counts. This is a complete search with proved pruning, not random erasures. Independently check explicit supports via direct fine residue x mod pr, all e=1..64,128,256, all s=0..8. Integers and masks within exact Number/bitwise range; no floating estimates, no native modular powers or new BRC runtime. Actual V8 result: finiteCases=63, subsets visited=64897, labelSpecs=1541, constructCases=594, constructChecks=135609, bad=[]; wall 6249 ms including both stages. First exploratory broader scan agreed but is not counted in proof coverage. Full period pairs need not be enumerated because the inherited prime-coarsening reduction is exact. Finite proof uses only this replay code, not old 279 tests or earlier author's 793589 labels.

Replay (pure JS, function body):
```javascript
const opt=[0,0,0,1,1,2,3,3,4];
function holes(e,s){return [[],[],[],[e+1],[e+1],[e+1,e+2],[e+1,e+3,2*e+4],[e+1,e+2,e+3],[e+1,e+2,e+4,2*e+5]][s];}
function primes(n){let a=[];for(let p=2;p<=n;p++){let ok=true;for(let d=2;d*d<=p;d++)if(p%d===0){ok=false;break}if(ok)a.push(p)}return a;}
function labels(e,s){let H=2*e+s,A=3*e+s,P=primes(A),l=[];for(let r=1;r<=H;r++)for(let p of P)if(p===2||p*r<=A)l.push([r,p]);return l;}
function check(e,s,hh){let A=3*e+s, S=Array.from({length:A+1},(_,i)=>i).filter(i=>!hh.includes(i)),best=Infinity,checks=0;for(let [r,p] of labels(e,s)){let m=new Map();for(let x of S){let c=x%r,f=x%(p*r);if(!m.has(c))m.set(c,new Map());let g=m.get(c);g.set(f,(g.get(f)||0)+1);}let cost=S.length;for(let g of m.values())cost-=Math.max(...g.values());best=Math.min(best,cost);checks++;}return {best,checks};}
let finiteCases=0,subsets=0,labelSpecs=0,constructCases=0,constructChecks=0,bad=[];
for(let e=1;e<=7;e++)for(let s=0;s<=8;s++){
 let H=2*e+s,A=3*e+s,J=Array.from({length:H-e-1},(_,i)=>e+1+i),specs=[];
 for(let [r,p] of labels(e,s)){let full=0,parts=[];for(let c=0;c<r;c++){let base=Array(p).fill(0),masks=Array(p).fill(0),size=0;for(let x=c;x<=A;x+=r){let f=Math.floor(x/r)%p;size++;base[f]++;if(x>e&&x<H)masks[f]|=1<<(x-e-1);}let mx=Math.max(...base);full+=size-mx;if(masks.some(Boolean))parts.push({base,masks,mx});}specs.push({slack:full-e-1,parts});}
 specs.sort((a,b)=>a.slack-b.slack);labelSpecs+=specs.length;
 const pop=x=>{let t=0;while(x){x&=x-1;t++;}return t;};
 function feasible(mask){let h=pop(mask);for(let {slack,parts} of specs){if(slack>=h)continue;let loss=h;for(let {base,masks,mx} of parts){let m=0;for(let j=0;j<base.length;j++)m=Math.max(m,base[j]-pop(mask&masks[j]));loss-=mx-m;}if(loss>slack)return false;}return true;}
 let best=-1;for(let mask=0;mask<(1<<J.length);mask++){let n=pop(mask);subsets++;if(n>best&&feasible(mask))best=n;}finiteCases++;if(best!==opt[s])bad.push({e,s,best});
}
for(let e of [...Array.from({length:64},(_,i)=>i+1),128,256])for(let s=0;s<=8;s++){let h=holes(e,s),v=check(e,s,h);constructCases++;constructChecks+=v.checks;if(v.best<e+1||h.length!==opt[s])bad.push({e,s,h,v});}
if(bad.length||finiteCases!==63||subsets!==64897||labelSpecs!==1541||constructCases!==594||constructChecks!==135609)throw Error(JSON.stringify({finiteCases,subsets,labelSpecs,constructCases,constructChecks,bad}));
return {finiteCases,subsets,labelSpecs,constructCases,constructChecks,bad};
```

## 7. Actual next question and status
The new exact transition is through +8, plus the general factor-two hole-count bracket above H=2e. For s>=9, inspect R±j short-pair capacity and joint edge constraints; try to identify the asymptotic optimum of h_max(e,s)/s with 1<<s<<e and improve both bounds. On the H<2e side the previous exact H=2e-1 remains and other near-transition offsets remain open. This is nonadaptive fixed-span mark-count theory, no general period-finding/factoring complexity or empirical BRC claim. No original modular-power implementation run. Independent review and Activity association pending. Source file is a new portable note; old results and task ownership unchanged.
