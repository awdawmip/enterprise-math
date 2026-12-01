# R284NH — Four inward pole witnesses, including an exact fourth-order pole

2026-12-01. Author proof and exact arithmetic cross-check, NOT_REVIEWED. Auxiliary arithmetic for frozen R284, not native spatial attribution or formal Task completion. Reuse directed researcher EM-DIRECT-0C386E, RA-B82240E8488EF5A1DA5186C4; original session registration r1-20261124-0256-r284gd-session-v1 reread SUCCEEDED; no formal CLAIM or RUN. Owner read r1-20261201-1856-owner-leased-read SUCCEEDED, inventory INV-0421ce17bbe9c205830091317ab5abad, as-of 2026-12-01T10:57:24.386102Z: 552 tasks, no LEASED rows. Source changed during read, snapshot only. No shared ownership mutation. Global canonical main 0c1b2feac78b93d01adce1595306d78ffa486eb6, both entry blobs verified at immutable pin; global P000 V4 projection canonical blob matched; Source P000 V5, Heartbeat, joint observer and residual fidelity, ACTIVE worldview, current continuation/portable protocol and method read. Preserve all original scientific pins.

Science sources:
- NG@42a92cd202859d354ff6227862a231ba8715d930:research_notes/portable_direct/R284NG_JOINT_DENOMINATOR_BARRIER_AND_POSITIVE_TERMINAL_POLES_20261201.md (full LD definitions and terminal witnesses).
- NF@573edde9f3eed71d32626e97e2e09298e7194c43:research_notes/portable_direct/R284NF_FACTORIAL_DENOMINATOR_AND_ENDPOINT_BRIDGE_20261201.md (first fenced JSON, exact endpoints).
- NG's frozen LD@fd82f610a40ba5249e5d5d5da05d6e58ba6bae99 and LY@6d9a455c60662f43b08232e3c07a1ace8ce1da04; no repinning. No repository-wide novelty claim.

## 1. Four exact inward-pole certificates

Let d>=4 and integer q in J_d=[ceil(4d^2/5),floor(4d^2/3)], u=q+d, m=2q+d. R_n(k)=prod_{i=0}^{k-1}(n-i)/(n+i+3). For l=d-k set a=(k+1)(l+1)R_u(k)R_m(l), b=(k+1)l R_u(k)R_m(l-1) if l>0, else 0; v=(u-k)(u+k+2)/(2u(2u+1)). Define V=sum a, Q=sum b, A=sum v(a+b), E=R_u(d)q(2d+3)(m+2)/(2(2u+1)(4m+2)), W=A+E, Z=qA+Q+V, C=3q(4q+3d+1)^2 WQ-32(3q+d+1)Z^2.

For type U1,U2 take x=q+2d+2-h, h=1,2, respectively; p>3d+1, excluding p=6d-1 for U2. For M1,M2 take x=2q+2d+2-h, h=1,2, p>2d+3. In each case p prime divides x, e=v_p(x)>0. Let B=xR_n(d-h) mod p, n=u for U, m for M. B is a unit: the relevant denominator interval has exactly one p multiple x, and the relevant prefix numerators are units (absolute residues at most 2d+1 and positive magnitude). All other relevant denominator factors are units except the explicit scalar factors treated below. Set j=1 for U1,U2,M2 and j=2 for M1. Then

    x^(2j) C = B^2 P_t(d) mod p,

where

P_U1=d^2 (1350d^6+46125d^5-14442d^4-53890d^3-454d^2+17781d+4554)/(2(3d-1)^2).

P_U2=2(5d-1)(810d^10+23787d^9-196056d^8+579513d^7-775044d^6+382794d^5+66068d^4-60672d^3+2432d^2+2304d-256)/((3d-4)^2(6d-1)).

P_M1=9d^2(2d+1)^2(2d+3)^2(4d+1)/4.

P_M2=2(d-1)^2(2d-1)(64d^6-61d^5+13d^4+61d^3-29d^2+16).

In each case if P_t(d) is nonzero modulo p then v_p(C)=-2je. In particular M1 requires no polynomial evaluation: for p>2d+3, p divides P_M1 iff p=4d+1. All qualifying M1 primes except that one therefore give exact valuation -4e. This is stronger than the earlier double-pole witnesses, owing to the coinciding scalar and prefix pole.

## 2. Proof and symbolic reproduction

For U1,U2 specialize q=-2d-2+h modulo p, u=-d-2+h, m=-3d-4+2h. The only prefix pole is the U denominator at step d-h. All M denominators are units since absolute residues are positive and <=3d+1. The scalar denominators 2u,2u+1 are units, and 4m+2 is -6(2d+1) for U1 or -2(6d-1) for U2; the only possible excluded large prime is the specified one. For t=0..h,

    xR_u(d-h+t)/B = product_{i=0}^{t-1}(u-(d-h)-i)/(i+1).

Thus in xV/B,xQ/B,xA/B only k=d-h,...,d survive. Multiply these tail factors by the short R_m(l), R_m(l-1), and the exact weights a,b,v above. Endpoint xE/B uses the same tail t=h. Direct substitution gives the following exact rational functions of d (these are normalized residues, not approximations):

U1: V'=-2d(3d^2-d-3)/(3d-1), Q'=d, A'=d, E'=-d^2(2d+3)/(2(2d+1)), Z'=-2d(6d^2-2d-3)/(3d-1).

U2: V'=(6d^4-23d^3+23d^2+14d-4)/(3d-4), Q'=-2d(d-2), A'=-2d^2+3d+1, E'=d(d-1)(2d+3)(3d-2)/(2(6d-1)), Z'=(18d^4-63d^3+61d^2+6d-4)/(3d-4).

Insert these in the full C, not independent branch approximations, to obtain P_U1 and P_U2.

M1: x=2u+1, q=-d-1/2, u=-1/2, m=-d-1 modulo p. Only the M step d-1 has pole x, all U denominators and 2u,4m+2 units. Thus V,Q,E at worst simple poles; A at worst double. Only k=0,1 can contribute to x^2 A/B; the weight x v at k is (k+1/2)(k+3/2). The singular normalized a terms are -2d(d+1) and -2d/5, and b at k=0 is d. Hence x^2 A/B=-(3/4)d(2d+3). Since x^2 V,x^2 Q,x^2 E vanish modulo p, x^2Z=q x^2A, and x^4 WQ vanishes. This gives P_M1. The scalar pole and prefix pole must both be retained; normalizing by only x would miss this mechanism.

M2: x=2u, q=-d,u=0,m=-d modulo p. All U denominators and 2u+1,4m+2 are units. For k=0, v=(u+2)/(2(2u+1)) is regular and equals 1; for k>=1, R_u(k) contains u, which cancels the scalar denominator 2u in v R_u(k). Thus all V,Q,A,E at worst simple poles and xE vanishes (E regular). For k>=1 the exact regularized weight is
    (vR_u(k))|_{u=0}=-k(k+2)/6 * product_{i=1}^{k-1}(-i)/(i+3).
Only k=0,1,2 have singular M prefixes, with tail multiplier product_{i<t}(m-(d-2)-i)/(i+1). Substitution gives V'=A'=(d-1)(d+1)(2d-1), Q'=-2d(d-1), E'=0, Z'=-(d-1)(2d^3-d^2+1). Full C then yields P_M2. All denominators in these rational formulas are p-units under the stated thresholds and exclusions. These derivations also apply when e>1 because x-normalization, not division by a single p, is used.

The explicit polynomial expansions were computed with exact SymPy rational arithmetic using the displayed finite tail formulas; full original residual cross-check follows. Exceptional polynomial zeros are retained, not treated as nonzero.

## 3. Consequence for a hypothetical integer zero

Alongside NG, a zero must obey six coupled large-prime restrictions: q+d+1 and q+2d+2 (NG); q+2d+1, q+2d, 2q+2d+1, q+d (NH). For M1 every prime divisor of 2q+2d+1 exceeds neither 2d+3 nor, exceptionally, equals 4d+1. For U1,U2,M2, any qualifying prime must divide the corresponding fixed integer polynomial numerator (plus explicit excluded prime for U2). Each such polynomial is nonzero for all sufficiently large d, and has absolute size O(d^D) for a fixed D; the number of distinct exceptional primes >2d is therefore O(1) uniformly in d. This is a necessary condition only, not a uniform prime-supply theorem. Trial division used below is finite evidence, not polynomial-in-log(d) factoring. Given a qualifying prime, the certificate checks primality, divisibility, thresholds, and a fixed-degree polynomial modulo p.

## 4. Executed exact evidence

JavaScript BigInt full joint evaluation with p-adic valuation/unit pairs, independent of the short-tail polynomial formulas. All 18,040 candidate labels matched the expected scaled residual; 17,955 were nonzero, 85 had zero leading residue (not asserted to be actual zeros). Type order U1,U2,M1,M2. Small exhaustive d=4..35: 7957 budgets; candidates [3801,3771,5836,4367], nonzero [3792,3738,5803,4357]; old NG coverage 6076, NH alone 7727, union 7919 (38 remain uncovered by these witnesses). NF frozen 100 root-adjacent endpoints: candidates and nonzero [57,64,78,66], NH alone 100/100; NG 89/100; all 11 previously uncovered now covered. Below are the exact witnesses for those 11, each [type,p,e,scaled residual mod p] (all labels, not only one):
[[5603,33473192,[[0,2575723,1,422232],[1,118739,1,90791],[2,14207,1,640]]],[5603,33473193,[[1,2575723,1,1103186],[2,66957593,1,40057922]]],[5607,33521021,[[0,32119,1,16596],[3,19447,1,14081]]],[5614,33604802,[[0,297487,1,64381],[2,167633,1,101115]]],[5619,33664710,[[0,66161,1,50196],[1,935443,1,405573],[2,67340659,1,21369724],[3,145759,1,141857]]],[5621,33688688,[[1,102121,1,55540],[2,22462873,1,8514099],[3,82787,1,50867]]],[5632,33820719,[[0,704833,1,505238],[1,33831983,1,8958947],[2,68963,1,8495],[3,15581,1,11225]]],[5634,33844753,[[0,16928011,1,2162812],[1,1167449,1,282703],[2,902677,1,324975],[3,720221,1,691112]]],[5644,33965049,[[0,514793,1,190187],[1,33976337,1,21241516],[3,170707,1,156339]]],[5648,34013226,[[0,2617271,1,2263907]]],[5649,34025275,[[1,1479851,1,1022704],[2,77431,1,4075]]]]

No additional sign scan. Inherited continuous certified range 3<=d<=5650, conditional on KC/NF earlier proof. No independent mathematical review.

## 5. Reproduction (executed algorithm)

Load the first fenced JSON array of frozen NF, map each row to its first two fields [d,q]. The script below reproduces the exact candidate tests, including every zero leading residue. BigInt pair [valuation,unit] represents a rational; Infinity valuation denotes zero. Scaled terms are reduced only after checking their valuation; all joint and endpoint contributions retained.

~~~js
function factors(n){let a=[];for(let p=2;p*p<=n;p+=p===2?1:2){if(n%p===0){let e=0;while(n%p===0){n/=p;e++}a.push([p,e])}}if(n>1)a.push([n,1]);return a}
function check(d0,q0,t,p0,e){
 let d=BigInt(d0),q=BigInt(q0),p=BigInt(p0),u=q+d,m=2n*q+d;
 let x=[q+2n*d+1n,q+2n*d,2n*q+2n*d+1n,2n*q+2n*d][t],k=d0-(t%2+1),ord=t===2?2:1;
 const mod=a=>(a%p+p)%p;
 function inv(a){let b=p,c=mod(a),s=1n,z=0n;while(b){let j=c/b;[c,b]=[b,c-j*b];[s,z]=[z,s-j*z]}if(c!==1n)throw Error("nonunit");return mod(s)}
 function r(a,b=1n){if(a===0n)return [Infinity,0n];let v=0;while(a%p===0n){a/=p;v++}while(b%p===0n){b/=p;v--}return [v,mod(a*inv(b))]}
 function mul(a,b){return [a[0]+b[0],mod(a[1]*b[1])]}
 function pre(n){let a=[[0,1n]];for(let i=0n;i<d;i++)a.push(mul(a.at(-1),r(n-i,n+i+3n)));return a}
 let U=pre(u),M=pre(m),xu=r(x);if(xu[0]!==e)throw Error("bad e");
 function scaled(a,j){let v=a[0]+e*j;if(v<0)throw Error("negative scaled valuation");return v===0?mod(a[1]*xu[1]**BigInt(j)):0n}
 let A=0n,V=0n,Q=0n;
 for(let i=0;i<=d0;i++){let j=d0-i,ii=BigInt(i),jj=BigInt(j);
 let a=mul(mul(U[i],M[j]),r((ii+1n)*(jj+1n)));
 let b=j?mul(mul(U[i],M[j-1]),r((ii+1n)*jj)):[Infinity,0n];
 let v=r((u-ii)*(u+ii+2n),2n*u*(2n*u+1n));
 A=mod(A+scaled(mul(v,a),ord)+scaled(mul(v,b),ord));V=mod(V+scaled(a,ord));Q=mod(Q+scaled(b,ord))}
 let E=scaled(mul(U[d0],r(q*(2n*d+3n)*(m+2n),2n*(2n*u+1n)*(4n*m+2n))),ord);
 let Z=mod(q*A+Q+V),got=mod(3n*q*(4n*q+3n*d+1n)**2n*(A+E)*Q-32n*(3n*q+d+1n)*Z*Z);
 let base=scaled((t<2?U:M)[k],1);if(!base)throw Error("base not unit");
 function poly(co){return co.reduce((a,c)=>mod(a*d+BigInt(c)),0n)}
 let P;
 if(t===0)P=mod(d*d*poly([1350,46125,-14442,-53890,-454,17781,4554])*inv(2n*(3n*d-1n)**2n));
 if(t===1)P=mod(2n*(5n*d-1n)*poly([810,23787,-196056,579513,-775044,382794,66068,-60672,2432,2304,-256])*inv((3n*d-4n)**2n*(6n*d-1n)));
 if(t===2)P=mod(9n*d*d*(2n*d+1n)**2n*(2n*d+3n)**2n*(4n*d+1n)*inv(4n));
 if(t===3)P=mod(2n*(d-1n)**2n*(2n*d-1n)*poly([64,-61,13,61,-29,0,16]));
 let expected=mod(P*base*base);if(got!==expected)throw Error("mismatch "+[d0,q0,t,p0,got,expected]);return Number(got);
}
function old(d,q){return factors(q+2*d+2).some(([p])=>p>3*d+1&&p!==6*d+7)||factors(q+d+1).some(([p])=>p>2*d+3)}
function run(rows){
 let stats={small:{points:0,old:0,new:0,union:0,candidates:[0,0,0,0],nonzero:[0,0,0,0],zero:[]},large:{points:0,old:0,new:0,union:0,candidates:[0,0,0,0],nonzero:[0,0,0,0],zero:[],oldMissRows:[],uncovered:[]}};
 function test(d,q,s,large){s.points++;let o=old(d,q);if(o)s.old++;let w=[];for(let t=0;t<4;t++){let x=[q+2*d+1,q+2*d,2*q+2*d+1,2*q+2*d][t];for(let [p,e] of factors(x)){if(t<2?(p<=3*d+1||(t===1&&p===6*d-1)):p<=2*d+3)continue;s.candidates[t]++;let z=check(d,q,t,p,e);if(z){s.nonzero[t]++;w.push([t,p,e,z])}else s.zero.push([d,q,t,p,e]);}}if(w.length)s.new++;if(o||w.length)s.union++;if(large&&!o){s.oldMissRows.push([d,q,w]);if(!w.length)s.uncovered.push([d,q])}}
 for(let d=4;d<=35;d++)for(let q=Math.ceil(4*d*d/5);q<=Math.floor(4*d*d/3);q++)test(d,q,stats.small,false);
 for(let [d,q] of rows)for(let Q of [q,q+1])test(d,Q,stats.large,true);
 return stats
}
console.log(JSON.stringify(run(rows)));
~~~

## 6. Next

Derive further inward offsets by the same joint tail law, including scalar-pole overlap where present; prove uniform supply or an obstruction for the six simultaneous smoothness conditions on NC's root-window candidates. The 38 small uncovered budgets are a useful discrimination set, not actual integer roots. Explore a complementary prime observation for smooth-coordinate exceptions rather than assuming arbitrary shifts have independent large factors. Mother unbounded nonvanishing remains open.
