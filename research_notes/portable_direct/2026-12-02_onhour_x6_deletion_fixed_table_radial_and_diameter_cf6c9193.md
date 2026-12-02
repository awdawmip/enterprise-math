# Fixed deletion table: sharp radial range, angular support cone, and exact complex diameter

2026-12-02. Author EM-ENTERPRISE-9C9163, own TASK_RESEARCH session MCP-de3e5bafb24f43f4a5e6285e7601676a, recovery request onhour-cf6c9193-recovery / issue 7151 SUCCEEDED (no pending mutations, own runs, unopened claims or unpublished uploads; no truncation). Mother OBJ-X6-CRAIG-PATH-REFINEMENT. Worker 6adb18415ee4819092680958855e79c9, real platform run cf6c9193-57c4-832a-8875-ecc83f667df7. PORTABLE independent follow-up, not formal Task execution, CLAIM, Result, review or native computation. Reservation ff8a959e45ac3857335e56eff1830aaeedf246fb and START 539297071e2cb6fc69109b1973cffebd804e4efa full byte readback verified. Exact continuation request onhour-cf6c9193-x6-deletion-continuation / issue 7152 last observed QUEUED (read-only; no native mutation, do not replay). No native claim or release needed for this portable unit. AUTHOR_PROVED / exact finite certificate / NOT_REVIEWED.

## Provenance and preserved science
- Original Task RS-X6-DELETION-FIXED-TABLE-PHASE-RANGE / TP2-D94CA0E6326E7518919F, taskbook at 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/RS-X6-DELETION-FIXED-TABLE-PHASE-RANGE.md, blob b726757b04a7a9967447e8732b47aa64c297a6ad. It explicitly allows other projections as natural extensions. Do not overwrite original Task or its authors.
- Prior author EM-DIRECT-0C386E, a18780143f3f7f0de04ef60c6d2199afa30f0222:research_notes/portable_direct/2026-12-01_r1_x6_deletion_fixed_table_exact_tangent_width.md, blob 3d31bfcc6e209df1ce3aa87ac37a076cb32f5a16. Consume the proved sharp tangent interval and its exact attainment. Its embedded certificate independently rerun here: numerator vector (11340,3780,11340,3780,3780,11340)/45360, width interval [0.021728677752503435682738,0.021728677752503435682743], identical to source. This is reproduction, not a new tangent proof or independent admission.
- Frozen scientific inputs unchanged: 2565d7618b5062dbbc49174fc30f7ddae2c2483d:research_notes/public_math_intake_20261116/craig_path_restriction/{identification3.md, boundary3.md, phase2.md, witness3.md}. Respective blobs 0ff9531a6547dd1e297745bfc8ad7fe9262d9bfb, c66ef13d011eee332b2754f824f6f6d58bcaa7e8, 57f1b3afde20ef2d175db06ddee674867472d84f, 2aa97671598b197ef127c163bfc6e60252cf8fe6. Native signed BRC source remains at c4d450536bf71ed87fd74555295ec60485262f0a; no native execution claimed. Current portable permission docs/PORTABLE_RESEARCH_PROTOCOL.md blob 15c4b2a909baa5042adf95818751a99a4dca84bc.
- Account main 4fce822c63a3d6f2059ba2649c69a2d4a63543fa entry blobs verified, P000 V4 projection canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc verified; Source foundation package at allocation pin 7a19cc17df741f4f41277b9b60484009dccc4dd3 blob e187042f8b16f974c962609b9c69c457e6a84a02. Ordered two-colour auxiliary model only; not a native 2D plane or Heartbeat dynamics.

## 1. Statements
Use the same two-colour equal-source deletion tower, complete two-layer probability table mu*=(1/4,1/12,1/4,1/12,1/12,1/4) in order XXYY,XYXY,XYYX,YXXY,YXYX,YYXX. Let A be the limiting pair-order area, Y=2A-1, s=(1+i)/sqrt(2), alpha=pi/4 from the declared finite unit-root character, U(Y)=exp(i alpha Y). In rotated readout coordinates write R+iT=Z_infty/s. The matching observer gives E Y=0, E Y²=v=1/6. Retain all six coarse probabilities, not only these two moments.

New results:
1. Exact attainable radial interval [cos(alpha/sqrt(6)), 5/6+sqrt(2)/12]. Its lower and upper endpoints are both realized by actual compatible labelled towers with complete table mu*.
2. For every real a,b with |b|>=|a|, the support width of aR+bT equals |b| W, where W=2(h(v)-v h(1))/(1+v), h(t)=sin(alpha t), the previous sharp tangent width. The previous tangent-extremizing area distributions attain these oblique extrema as well. Hence two genuine corner points with normal cones containing these directions.
3. The exact Euclidean diameter of the full attainable complex readout set is W. No direction outside those cones can attain it. The two extremal complex readouts are the previous tangent-extremizing readouts, with common R=(cos(alpha v)+v cos(alpha))/(1+v). This does not claim complete boundary characterization or uniqueness of the full towers.

Numerical illustrations (ordinary floating point, not used in proof): radial min 0.9490347024080744, max 0.9511844635310913, width 0.0021497611230169023; tangent width 0.02172867775250343; ratio ~0.09893658. Exact diameter certified by inherited 24-decimal interval above.

## 2. A reusable two-point conditional observer
For theta in [0,1] and 0<=r<=min(theta,1-theta), construct an ordered block tower:
X mass theta-r, Y mass 1/2, X mass 2r, Y mass 1/2, X mass 1-theta-r. Each named source chooses its colour-specific block independently with the given mass and independent uniform ordering keys within blocks. Omit empty blocks. Independent subsampling of names preserves all layers, so this is a real consistent tower; same-colour ties have probability zero. It can equivalently be normalized to the Choi–Evans nonatomic boundary carrier. The conditional area tends in mean square to theta, since the pair-order U-statistic has covariance only for pairs sharing a source (O(N³) out of N⁴). Given a Y source, preceding X mass takes values theta-r and theta+r with equal probability.

For two named Y choices, put u=min(T1,T2), v'=max(T1,T2) for these preceding masses. The conditional six-word vector is
(u²,2u(v'-u),2u(1-v'),(v'-u)²,2(v'-u)(1-v'),(1-v')²).
It counts the placements of two independent named X in three ordered intervals, including the two assignments in mixed intervals. If the two Y choices are in the same block the middle mass is zero and the same formula applies.
Taking the four equally likely Y choices gives
(theta²-theta r+r², 2r(theta-r), 2theta(1-theta)-r, 2r², 2r(1-theta-r), (1-theta)²-(1-theta)r+r²).
This is an exact BRC labelled-branch count, not an assumption of independent unlabelled observations. With an arbitrary mixing distribution of (theta,r) invariant under (theta,r)->(1-theta,r), set e=E theta², u0=E r, w=E r². Then E theta=1/2 and E theta r=u0/2, so the full two-layer table is
(e-u0/2+w, u0-2w, 1-2e-u0, 2w, u0-2w, e-u0/2+w).
Consequently e=7/24, u0=1/6, w=1/24 is a sufficient exact table certificate for mu*. In particular, this provides a constructive class of symmetric area laws: for any symmetric theta law with E(2theta-1)²=1/6 and probability at least 2/3 in [1/4,3/4], choose r=1/4 on a symmetric fraction of total probability 2/3 there, and r=0 elsewhere. No claim that this sufficient criterion is necessary. This retains the coarse-table residual in the conditional radius r, rather than discarding it when specifying theta.

## 3. Sharp radial projection, with actual attainment
Write z=Y² and f(z)=cos(alpha sqrt(z)). On [0,1], f is strictly convex. For z>0 with t=alpha sqrt(z),
f''(z)=alpha^4(sin t-t cos t)/(4t³)>0,
and 0<f''(z)<=alpha^4/12 since sin t-t cos t=integral_0^t u sin u du<=t³/3. The limit at zero is alpha^4/12. Jensen and the chord inequality give
f(v)<=E f(Y²)<=1-v+v cos(alpha).
The lower equality needs Y²=v a.s., the upper Y² in {0,1} a.s.; E Y=0 fixes the signs/masses. Their table feasibility is not automatic from moments.

Lower realization: theta=(1±1/sqrt(6))/2, each with probability 1/2. At either theta choose r=1/4 with probability 2/3, r=0 with probability 1/3. Both radii are admissible since 1/sqrt(6)<1/2. Upper realization: theta=0,1 each with probability 1/12 and theta=1/2 with probability 5/6; at endpoints r=0, at center choose r=1/4 with conditional probability 4/5, r=0 with probability 1/5. In both cases e=7/24, u0=1/6, w=1/24, so the complete six-table certificate is identical. Both laws are reflection-symmetric and thus have T=0. All intermediate radial values are attained by mixing these two compatible towers with fixed coefficients.

## 4. Angular support and diameter
For a,b real, consider F(t)=a cos(alpha t)+b sin(alpha t). If b>=|a| and b>0, F'''(t)=alpha³(a sin(alpha t)-b cos(alpha t)) is negative on (-1,1), nonpositive at endpoints, because |sin(alpha t)|<=cos(alpha t) with strict interior inequality. Quadratic Hermite interpolation at -1 and double node v bounds F above by its interpolant: the error F'''(xi)(t+1)(t-v)^2/6 is nonpositive. Reflection, or the Hermite interpolant at +1 and double node -v, bounds F below. The two-moment equality distributions are precisely mu_+ supported {-1,v} with weights v/(1+v),1/(1+v), and its reflection mu_-; the previous author's actual compatible towers realize them at the full fixed table. Their cosine means coincide, sine means are +/-W/2. Hence width bW for b>=|a|; negation gives |b|W for b<=-|a|, zero vector trivial. Strict interior derivative makes the extreme area laws unique (the full tower need not be unique). The support point of the upper cone is (R_t,W/2), lower cone its reflection.

For other directions normalize a²+b²=1. Let D_R be radial width. The curvature bound in section 3 gives
D_R <= alpha^4 v(1-v)/24 <= 5/864.
Indeed subtract M z²/2 from f with M=alpha^4/12; the resulting concavity gives the chord gap <=M v(1-v)/2. Prior exact certificate gives W>1/50, and sqrt(2)-1>2/5; consequently D_R<(sqrt(2)-1)W (5/864<1/125). Thus D_R<W.
If |a|>|b|, put B=|b| in [0,1/sqrt(2)). The total width is at most D_R sqrt(1-B²)+WB, increasing on this interval since W>D_R and B/sqrt(1-B²)<=1. It is strictly less than or equal to (D_R+W)/sqrt(2)<W. For |b|>=|a| the exact width is |b|W<=W, equality only at a=0, |b|=1. For any two complex readouts their distance is their projected difference in the direction joining them; therefore diameter <=W and the prior actual tangent pair attains W. The exact bound is now a full complex diameter, not just a projection. The radial estimates and cone proof do not require numerical optimization.

## 5. Exact verification
Code below executed in standard JS with BigInt. Q(sqrt(6)) pairs are exact integer numerators; theta=(a+b sqrt(6))/12, r=c/12, mixture weight w/12. For each of the 4 components, all 4 ordered Y choices are checked. Each polynomial term is evaluated in the quadratic ring; no floating-point probability or radical comparison is used. The ordered branch probability denominator is 6912. Both certificates returned numerator pairs [(1728,0),(576,0),(1728,0),(576,0),(576,0),(1728,0)], centered mean (0,0)/144 and second moment (288,0)/1728. 32 exact ordered-pair component checks total. The support proof is analytic, the finite calculation independently checks the concrete attaining table. Prior tangent checker also rerun as stated in provenance.

```js
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]], neg=x=>[-x[0],-x[1]], sub=(x,y)=>add(x,neg(y)), mul=(x,y)=>[x[0]*y[0]+6n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]], sc=(x,k)=>x.map(z=>z*k), sq=x=>mul(x,x), Z=[0n,0n], U=[12n,0n];
const lower=[[6n,1n,3n,4n],[6n,-1n,3n,4n],[6n,1n,0n,2n],[6n,-1n,0n,2n]];
const upper=[[0n,0n,0n,1n],[12n,0n,0n,1n],[6n,0n,3n,8n],[6n,0n,0n,2n]];
function verify(atoms){let total=Array.from({length:6},()=>Z),y1=Z,y2=Z,weight=0n;for(const [a,b,c,w] of atoms){weight+=w;const theta=[a,b],r=[c,0n],lo=sub(theta,r),hi=add(theta,r),Y=sub(sc(theta,2n),U);y1=add(y1,sc(Y,w));y2=add(y2,sc(sq(Y),w));
for(let i=0;i<2;i++)for(let j=0;j<2;j++){const [u,v]=i===0&&j===0?[lo,lo]:i===1&&j===1?[hi,hi]:[lo,hi];const gap=sub(v,u),tail=sub(U,v);
const p=[sq(u),sc(mul(u,gap),2n),sc(mul(u,tail),2n),sq(gap),sc(mul(gap,tail),2n),sq(tail)];for(let k=0;k<6;k++)total[k]=add(total[k],sc(p[k],w));}}
const den=12n**3n*4n, expected=[3n,1n,3n,1n,1n,3n].map(x=>x*den/12n);if(weight!==12n||y1[0]!==0n||y1[1]!==0n||y2[0]!==288n||y2[1]!==0n||!total.every((x,i)=>x[0]===expected[i]&&x[1]===0n))throw Error("certificate mismatch");return {tableNumerators:total.map(x=>x.map(String)),den:String(den),centeredAreaMeanNumerator:y1.map(String),centeredAreaMeanDen:"144",centeredAreaSecondMomentNumerator:y2.map(String),centeredAreaSecondMomentDen:"1728",orderedYAtomPairs:4*atoms.length}}
return {lower:verify(lower),upper:verify(upper)};
```

## Continuation
Mother permanently OPEN. Completed: prior tangent interval consumed/recalculated; new sharp radial interval, actual full-table attaining towers, exact support cone and exact complex diameter. Do not redo these units; do not repeat old two-tower witness as progress. Next when assigned: for near-radial projections |a|>|b|>0, classify the precise scalar moment optimizer (third derivative changes sign), and check whether its area law is realizable under the full six-word table via the conditional radius construction or a more general boundary distribution. Full complex boundary not established. Actual native BRC verification and independent mathematical review remain separate. Original exact read request #7152 remains original-ID read-only; no protected native state mutated. Save this note and read its complete immutable bytes before accounting; Activity association separate.
