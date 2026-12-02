# GEO8 Borsuk R6: gain-dispersion certificate and uniform off-axis extension

2026-12-02. Author: current informed ChatGPT portable research worker 6aca19ad73b48191855f3936035e18f4, native Researcher-ID unconfirmed. AUTHOR_ANALYTIC_PROOF / AUTHOR_EXACT_FINITE_CHECK / NOT_REVIEWED. External Euclidean mathematics only, no transfer to native X6. Mother OBJ-EXTERNAL-GEOMETRY-BORSUK-R6-UPPER-BOUND-PRESSURE-20260902. No native Task claim, Result, Review, or protected execution change.

## Provenance
Frozen task publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-GEO8-BORSUK-R6-LASSAK-33-COMPRESSION-PRESSURE/TP2-75A6C3F81E2D094B67CF.json, read; original Gen1 note 326a7d5b802880f0a86de9c9ec7db2c695f8efc9:research_returns/GEO8_BORSUK_R6_LASSAK_33_COMPRESSION_PRESSURE_RETURN_20260902.md section 10 (via predecessor). Exact predecessor read: ebe21287a4bbffdde1353986762038c7d3f32d53:research_notes/portable_direct/BORSUK_R6_AXIS_ASYMMETRIC_WITNESS_20261202_8d1d42ed.md, blob fe625b879d595e7bc7510271d35cf05d0dcf8b7b, author informed portable research4. Its proven interval [-.23,.408] and its greedy pair construction are reused at their stated scope. Earlier half-ball proof and whole-atom K33 obstruction not rerun. P000 projection c6d4d2d79b09537bdae55253baef9c28583e44dc verified against canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview machine blob 739bec415eb8e0772cce0b015232ef6eddead908. Source foundation startup and current portable protocol read. Retain separate external-model typing.

## Proposition
Write r=sqrt(3/7), c=r e6, L=B_r(0) intersect B_1(c) (closed balls). For any Q in O(6), partition L by the twelve translated cube-facet cones with apex a, C_(j,sigma)={x: sigma*x_j>=|x_i| for all i!=j}, rotated by Q. Arbitrary assignments to incident cones are allowed at boundaries. A valid partition would have every part diameter strictly <1.

Define D(s,t)=s^2+t^2+(4/3)st and
R(R0,T,g)=Tg+sqrt(R0^2-T^2(1-g^2)) for 0<=T<R0 and 0<=g<=1.
Let d* be the unique solution in [.2645,.2646] of
D(R(r,d*,1/3), R(1,r+d*,0))=1.
The entire axial interval [-d*,469/1000] has a uniform obstruction for all Q, using the predecessor for the central interval. Approximate d*=.26456212684237 (illustrative only; rigorous bracket given below). In addition, for every .46<=z<=.469 and every h perpendicular to e6 with |h|<=9/10^6, a=z e6+h is obstructed for all Q. This is a quantitative off-axis slab, not an exclusion of arbitrary off-axis apexes. All comparisons of decimals in the proof denote exact terminating rationals.

## 1. Pair gains and the odd-sign dispersion residual
Let v=Q^T e6, M=max_i |v_i|, choose j attaining M. Greedily sign the other five absolute values so their signed sum S satisfies |S|<=max_{i!=j}|v_i|<=M. As in the predecessor, take two normalized cube vertices with shared j sign aligned with v_j and opposite other signs. Their images have dot product -2/3, so endpoints on the two rays with lengths s,t have squared separation D(s,t), and lie in a common facet cone. Their nonnegative axial gains are g_-=mu-delta, g_+=mu+delta, where mu=M/sqrt(6), delta=|S|/sqrt(6). Thus mu>=1/6, delta<=mu, and each gain <=1/sqrt(3), by M^2+M2^2<=1. Negating both rays gives the downward variant.

New: because the number of remaining coordinates is odd, any signs of five copies of M sum to an absolute value >=M. The triangle inequality gives |S|>=M-sum_(i!=j)(M-|v_i|)=sum_(i!=j)|v_i|-4M. Since |v_i|^2<=M|v_i|, sum_(i!=j)|v_i| >=(1-M^2)/M. Therefore
delta >= max(0, 1/(6mu)-5mu).
In particular the low-M case cannot simultaneously have both minimal mean and zero dispersion. The earlier 1/6 one-sided bound discards this correlation.

For fixed R0,T with T<R0, R as a function of g is increasing and convex (second derivative T^2(R0^2-T^2)/(R0^2-T^2+T^2 g^2)^(3/2)). For any increasing convex R,
D(R(mu-delta),R(mu+delta))=(5/6)(R_-+R_+)^2+(1/6)(R_+-R_-)^2
is nondecreasing in delta>=0 at fixed mu, and nondecreasing in mu at fixed delta whenever arguments remain nonnegative. Indeed convexity makes the sum nondecreasing in delta and monotonicity makes the difference nondecreasing; for varying mu use coordinatewise monotonicity of D. This gives a rigorous one-dimensional interval certification of a continuum of orthogonal orientations.

## 2. Upper bridge: .35<=z<=.46
Reduce the actual downward gains coordinatewise to nonnegative gains alpha,beta with alpha+beta=1/3. This is possible since actual sum >=1/3; alpha,beta<=1/3. Choose lengths R(r,z,alpha),R(r,z,beta), so first-ball membership follows from the actual gains being at least the reduced gains. For any z in this interval R(r,z,1/6)>=sqrt(.3): indeed z^2+.3-z sqrt(.3)/3 <=3/7, which can be checked at endpoints by convexity in z using sqrt(.3)>.547. Convexity/Jensen and D's expression in section 1 give D>= (10/3)R(r,z,1/6)^2>=1.

Both lengths are <=.7: for g<=1/3, z^2+.7^2-2z*.7*g >= z^2+.49-(1.4/3)z, increasing for z>=.35, and at .35 equals .449166...>3/7. Since the apex is inside first ball, the positive root is below .7. The other ball's center is above the apex, so its squared distance for a downward ray is T^2+s^2+2Tsg_actual, where T=r-z<=.305. Use g_actual<.6 and s<=.7: this is <=.305^2+.7^2+2*.305*.7*.6<1. Thus this bridge overlaps the inherited upper interval and reaches .46.

## 3. Upper extension: exact orientation continuum, .46<=z<=.469
Use actual gains and fixed lengths R(r,Z,g), with Z=.469. At z=Z the first-ball test is equality. For any z in [.46,Z], the change of the test from Z is (z-Z)(z+Z-2gs). From (Z-gs)^2+(1-g^2)s^2=r^2 and g<=1/sqrt(3) obtain s<=sqrt(9/14)<.802, hence 2gs<=sqrt(6/7)<.929<=z+Z. The first-ball test never increases. For the other ball T=r-z<.195 and actual gain <.6, so its squared distance is bounded by .195^2+.802^2+2*.195*.802*.6<1.

It remains to certify D>=1 uniformly. For mu in [1/6,1/5], divide into 10000 closed consecutive cells [i/N,(i+1)/N], N=300000, i=50000,...,59999. On a cell set a=i/N and e=max(0,1/(6b)-5b), b=(i+1)/N. The dispersion lower bound is decreasing in mu, and 0<=e<=1/6<=a. Reduce delta to e and then mu to a. By section 1 the original D is at least D(R(r,Z,a-e),R(r,Z,a+e)). For mu>=1/5 reduce delta to 0 and mu to 1/5. There is no omitted continuum interval and no sampling extrapolation.

For each rational gain, compute a downward-rounded length on scale K=10^9, by independently flooring the linear term and the square root. Integer square root of floor(K^2 times rational radicand) gives a rigorous lower bound. D is coordinatewise increasing, so the exact inequality 3*(A^2+B^2)+4*A*B >=3*K^2 suffices. All 10000 cells pass; minimum numerator 3000510299259737403, denominator 3000000000000000000, minimum cell i=52080; tail numerator 3136797927549951210. Thus the uniform squared separation is at least 1.0001700997532458 (decimal truncated downward). The original witness is not required to have equal radii.

## 4. Lower extension: exact mixed-branch threshold
For d=-z in [.23,d*], use upward rays. Write A(g)=R(r,d*,g), B(g)=R(1,r+d*,g), C(g)=min(A(g),B(g)). As above reduce actual gains to alpha,beta in [0,1/3] with sum 1/3, then choose C(alpha), C(beta). At d=d*, both ball constraints hold. A(g)<.7 uniformly: at g=1/3 the first-ball squared norm for length .7 is >=.2645^2+.49-2*.2646*.7/3>3/7. For any d in [.23,d*], changing the first-ball test from d* has sign (d-d*)(d+d*-2gs)<=0, since d+d*>=.4945>2*.7/3 (here g is the reduced gain). The other ball test uses T=r+d, and is increasing in T throughout this range since T>.88>g*s. Thus both tests remain satisfied using the reduced gains; actual gains can only improve either upward test.

Four possible combinations of limiting radii remain. For A,A or B,B, convexity/Jensen gives D>= (10/3)A(1/6)^2 or (10/3)B(1/6)^2. Both exceed 1: A(1/6)>=sqrt(r^2-d*^2)>sqrt(.3); for B use (r+d*) in (.88,.92) and the squared norm at s0=sqrt(.3) bounded by .92^2+.3-.88*.54/3<1. For a mixed pair take x=B(alpha), y=A(1/3-alpha). Its derivative in alpha is
(2x+4y/3)B'(alpha)-(2y+4x/3)A'(1/3-alpha).
The ratio of the two positive prefactors is between 2/3 and 3/2. B'>=.88, A'<=d*+d*^2/(3 sqrt(r^2-d*^2))<.31. Hence the derivative is strictly positive, and the minimum is at alpha=0. This minimum is D(B(0),A(1/3))=1 by definition of d*. The reversed mixed case follows by exchange. The min over all four expressions is at least 1. The result also holds when actual gains differ from reduced ones.

Existence and uniqueness of d*: on [.2645,.2646], R(1,r+d,0) strictly decreases; R(r,d,1/3) strictly decreases because d>r/(2 sqrt(2)) (differentiate the explicit formula). D is strictly increasing in each positive argument, so the mixed expression is continuous and strictly decreasing. For rigorous bracket use rL=654653670/10^9 < r < rU=(654653670+1)/10^9. Downward floors at d=.2645 with rU give D numerator 3000764490950414362 > 3K^2; upward bounds at d=.2646 with rL give 2999533855866010863 < 3K^2. Both use the common denominator 3K^2. The exact root is therefore in the open rational bracket. Central coverage comes from the predecessor [-.23,.408], upper bridge and exact extension; their union with the new lower part is [-d*,.469].

## 5. Off-axis robustness
For any z in [.46,.469], shrink the section 3 ray lengths by (1-1/20000)=19999/20000, keeping the directions. The exact certificate shows D after shrinking still exceeds 1: minimum numerator times 19999^2 exceeds 3K^2 times 20000^2. Since |z|<=.469 and r>.654, the first-ball interior margin after convex shrink is >=(r-.469)/20000 >.185/20000=9.25e-6. The other-ball distance was uniformly less than .94 (the squared upper bound above is less than .94^2); the apex also has distance <.195. The same shrink leaves that distance <.94. Translate both endpoints and the apex by any h perpendicular to e6 with norm <=9e-6. Both endpoints are still strictly in L by triangle inequality, and separation is unchanged. They remain in the same translated cone. The certificate therefore excludes an explicit off-axis neighborhood, not just the axial line.

Boundary assignment: for all axial endpoints in the claimed range the apex is strictly inside both balls. As in the predecessor, shrink toward the apex and perturb directions by a small multiple of the common signed j-axis to enter strict facet interior; the distances approach the certified distance. For equality cases the part diameter is a supremum and hence still >=1. In the off-axis slab the endpoints are already strictly inside both balls with D>1, so sufficiently small facet-interior perturbations preserve D>1.

## 6. Reproducible exact arithmetic
The following pure ECMAScript function body was actually executed in code-mode V8. The returned integer quantities certify the continuous cells through their proved monotonic envelope, not by sampling orientations. The only non-rational operations in the certificate are integer square roots (floor, by Newton iteration); rational interval rounding is outward. The analytic guards in sections 2–5 are simple explicit inequalities independently inspectable. No native BRC simulation or alternative native arithmetic claimed.

```js
const N=300000n,K=1000000000n,z=469n,Z=1000n;
function isqrt(x){if(x<0n)throw Error("negative");if(x<2n)return x;let y=1n<<BigInt(Math.ceil(x.toString(2).length/2));while(true){let t=(y+x/y)/2n;if(t>=y)return y;y=t}}
function R(n,d){if(n<0n||n>d)throw Error("gain");let rad=3n*Z*Z*d*d-7n*z*z*(d*d-n*n);return z*n*K/(Z*d)+isqrt(K*K*rad/(7n*Z*Z*d*d))}
function D(a,b){return 3n*(a*a+b*b)+4n*a*b}
let min=null,idx=null;for(let i=N/6n;i<N/5n;i++){let j=i+1n, dn=N*N-30n*j*j,dd=6n*j*N;if(dn<0n)dn=0n;let den=N*dd,a=R(i*dd-dn*N,den),b=R(i*dd+dn*N,den);let val=D(a,b);if(min===null||val<min){min=val;idx=i}if(val<3n*K*K)throw Error("fail "+i)}
let tail=R(1n,5n),target=3n*K*K;if(10n*tail*tail<target)throw Error("tail");
function A(d){return d/3n+isqrt((27n*K*K-56n*d*d)/63n)}
function B(T){return isqrt(K*K-T*T)}
const rL=654653670n,rU=rL+1n;
if(!(7n*rL*rL<3n*K*K&&7n*rU*rU>3n*K*K))throw Error("r bracket");
let dL=264500000n,dU=264600000n,lo=D(A(dL),B(rU+dL)),hi=D(A(dU)+2n,B(rL+dU)+1n);
if(!(lo>target&&hi<target))throw Error("root bracket");
if(!(min*19999n**2n>target*20000n**2n))throw Error("off-axis shrink");
return {cells:10000,minNumerator:min.toString(),denominator:target.toString(),minCell:idx.toString(),tailNumerator:(10n*tail*tail).toString(),dL:lo.toString(),dU:hi.toString(),rootBracket:true,offAxisAfterShrink:true};
```

Actual returned JSON:
```json
{
  "cells": 10000,
  "minNumerator": "3000510299259737403",
  "denominator": "3000000000000000000",
  "minCell": "52080",
  "tailNumerator": "3136797927549951210",
  "dL": "3000764490950414362",
  "dU": "2999533855866010863",
  "rootBracket": true,
  "offAxisAfterShrink": true
}
```

## 7. Outcome and next question
Axial interval length grows from .638 to >.7335 (about 15%); upper endpoint .408->.469, lower endpoint -.23-><- .2645. New nonnegative-gain dispersion lower bound is useful for other cube-cone certificates. This is an obstruction for one-apex twelve-cone partitions of the untruncated lens, not a new lower bound on the Borsuk number b(6), nor proof for retained/truncated lens or arbitrary apexes. Next: exploit sharper signed-sum feasibility (not only sum of deficits), optimize upper threshold, and solve exact truncation feasibility with the actual oriented pair endpoint coordinates. A real escape example would discriminate the boundary of the template. Keep original Gen2 formal review separate.

## Execution provenance
Reserve 304b89e3bb93548c6fe3fcb22fee16437035769e and start d4b734a4a3cd21de1d6aa3b144625ae2ae8d115d both full immutable readback equal. Global roster 75, portable candidates 73 (two reserved role-scope exclusions), selected service score 2. Prior own slot YIELDED and no active run by this worker before reserve; no new protected mutation attempted. Owner read request owners-237f5b36-ed34-8322-873f-a1441473541b SUCCEEDED, INV-596000fe9399bbaa5129def60ffd94ad, as of 15:22:13.891770Z, 552 tasks, RUNNING filter empty; completed during independent work. Activity association pending because native researcher identity unconfirmed. This note is author evidence, not independent review.
