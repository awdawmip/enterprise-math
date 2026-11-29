# R284LO - Edge-prime formal affine factorization and discriminant obstruction limit

2026-11-29. Author proof and executed exact modular author checks; NOT_REVIEWED. Auxiliary signed arithmetic, not a native spatial attribution. Own existing EM-DIRECT-0C386E / TASK_RESEARCH / RA-B82240E8488EF5A1DA5186C4; own metadata recovery r1-20261129-2202-recovery-read-v1 confirmed original registration SUCCEEDED, no runs, no execution authorization. Owner read r1-20261129-2202-owner-leased-v1 initially returned BACKEND_IDENTITY_CHECK_UNAVAILABLE with operation_sent=false; after successful identity-only check the original read was admitted and last observed RUNNING (EVENT_ISSUE_GUARD_CHANGED restart, NATIVE_RUNNER). No fresh owner inventory inferred. Independent continuation on existing line; no shared claim, Result, or Task mutation. Global entry blobs matched exact canonical snapshot 780815b85c6885c7065de703f309d1c03f6b088e; global P000 V4 projection matched canonical blob, Source P000 V5 and companions, ACTIVE worldview, current portable and residual policies consulted.

Frozen scientific inputs: LN 2436f0e12d89bd6cdb5913d3d1a51a91a0ba0daa:research_notes/portable_direct/R284LN_EDGE_PRIME_REFLECTION_AND_FULL_MOMENT_ANCHORS_20261129.md; LJ 076cf1bae13d18d33261cbb29ffa2528724c6efe:research_notes/portable_direct/R284LJ_CONSTANT_STATE_AFFINE_FIBER_TRANSPORT_20261129.md; LH 425f7d99a96f3b1f8e164ec66618f8c0a8ab6413:research_notes/portable_direct/R284LH_FIXED_GAP_QUADRATIC_MODULAR_OBSERVER_20261129.md. Their LD and other underlying frozen pins are unchanged. LN proved actual-coordinate anchors only; the new result concerns the full formal polynomial. No repeat of the inherited d<=5000 positive-budget bridge.

## 1. Formal zero-coordinate lift of the full moments

For m>=0,j>=2 let d=3m+2j,r=m+j,U=2m+j+1,M=m+1,g=j-1. Assume p=2d+3 is prime; p=2U+2M+2g+1. Work in F_p. Let X_* be the actual unit coordinate (-1)^M binom(2M,M) Beta(M+g,2U+1) and write the free formal variable as X=t X_*. This is an invertible change of formal coordinate; actual evaluation is t=1. Let C=(-1)^(g-1) Beta(g,2U+2M+1).

For each stream and h=g,g+1 the LJ moment recurrence has a boundary B=f_h(L). The prefix formula LH gives the full sum as its upper boundary term and the truncated sum as that full sum plus a multiple of B. Thus the formal truncated F0 at B=0 equals the full F0. The LJ moment recurrence at B=0 equals the full-moment recurrence (full cutoff 2L, whose endpoint ratio vanishes); coefficients k-2L-2K are units for k=0..3. Consequently for every weighted polynomial of degree <=4 the formal constant at B=0 equals its FULL weighted moment, not the truncated value. This argument also follows directly from the LH weighted prefix identity and covers L=1.

In the first stream (L,K)=(U,M) the boundary and thus all observations are independent of X. In the second stream (M,U) both complementary boundaries are proportional to X; at t=0 they vanish formally, and at t=1 they equal their original values. All these weighted observers are affine in t. LN reflection exchanges lower and upper weighted halves, including the sign change from the prefactor; its common middle term is zero. For each paired stream the actual sum of complementary observations is one full weighted g-moment. The second-stream paired formal value at t=0 is TWO copies of that full moment, since both full sums are equal after reflection and prefactor. Hence the paired second-stream contribution is (2-t) times its full g-moment. The first-stream contribution remains its actual full g-moment. This retains first/second stream labels and does not identify their individual incomplete Q contributions.

## 2. Exact formal anchors and universal root

Write T=V+Q, W=A+E, Z=T-rA, E=0 identically at this prime by LH's explicit endpoint factor. Define units
  T2=C*(g+1)*(4g+1)/(18*(2g+1)),
  A2=T2*g/(2*(2g+3)), Z2=T2-r*A2.
Substitute U=-(g+1)/3, M=-(4g+1)/6 into LN's three full weighted moment evaluations. First/second stream actual contributions (including multiplicity 2 and 1) to T are 2*T2 and T2; to A are 2*A2 and A2. Explicitly the first contributions divided by C are (g+1)(4g+1)/(9(2g+1)) and g(g+1)(4g+1)/(18(2g+1)(2g+3)); the second are half these. This is direct rational simplification of the LN displayed full-moment formulas; every denominator is a p-unit since p>=4g+7. Combining section 1 gives the formal polynomial identities
  T(t)=(4-t)T2, W(t)=A(t)=(4-t)A2, Z(t)=(4-t)Z2.
Here A2 and T2 are nonzero by 0<g,g+1,4g+1<p. No condition on Z2 is required. The exact ratio A/T=g/[2(2g+3)] holds as a polynomial relation, not only at the actual coordinate.

Set alpha=-3*r*(5m+2j+1)^2 and beta=32g, both p-units. The entire formal quadratic is
  S(t)=(4-t)[alpha*A2*Q(t)+beta*Z2^2*(4-t)].
Thus t=4 is a universal FORMAL unit root, distinct from the actual t=1 since p>=11. The square-class discriminant obstruction at an edge prime never gives a nonsquare. In fact for S(t)=a*t^2+b*t+c, including linear/zero cases,
  Delta=b^2-4*a*c=(alpha*A2*Q(4))^2,
by differentiating at t=4, or direct multiplication. Changing back to X scales Delta by a unit square. This is a structural limitation of discriminant-only testing, not a failure of the full observer. The second factor and all original Q data remain necessary. Dividing out the known spurious factor is valid for the actual coordinate but does not give a factorization-free universal exclusion (it uses the actual-coordinate scale).

## 3. Exact rank and primitivity equivalence

Because W is nonzero and Z proportional to W, rank(W,Q,Z)=1 iff Q(4)=0. The quadratic is identically zero iff Q(4)=0 AND S(1)=0: the remaining factor is affine and would vanish at two distinct points 1,4. If Q(4)=0 but S(1)!=0, S is a nonzero scalar times (4-t)^2. If S(1)=0 but S is not identically zero, Q(4)!=0; S has two distinct roots 1,4, so the actual coordinate is simple. This separates rank-one scalar residue and actual zeros exactly, with no statistical independence premise. Universal edge primitivity still requires ruling out simultaneous Q(4)=0,S(1)=0 for every legal parameter. A simple root also has a unique Hensel lift for the original localized rational polynomial at that prime (not a claim about the actual X matching that lift). Unit-root count at this edge is at least one for every nonzero S; no zero-root certificate of the LM type is possible here.

## 4. Exact product normalization

Wilson gives (n!)^{-1}=(-1)^(n+1)*(p-1-n)! for n<p. Applying to the factorials of X_* and to C, and using p-1=2U+2M+2g, yields
  C=-1/[g*binom(2g,g)],
  X_*=(-1)^g (M+g-1)!(M+g)!(2M)! / [(M!)^2 (2M+2g)!]
     =(-1)^g/(M+g) * product_{i=1}^g (M+i)/(2(2M+2i-1)).
The second identity follows by Wilson on (M+g+2U)! and then (2U)!, whose complement is 2M+2g. All indices are <p. This computes the edge coordinate in O(g) field operations/inversions; not an unqualified bit-time bound. In particular it is constant in m at fixed g. The universal root in original X is 4X_* mod p.

## 5. Executed exact finite checks

All 4<=d<=700 with p=2d+3 prime, all admissible fibers. Direct full/truncated beta-term sums give the formal coefficients using section 1. Independently, for the subdomain d<=100, compare EACH of the eight affine branch observers against LH's weighted falling-factorial prefix, in the normalized variable t. Factorial coordinate and short product agree on all 11581 cases. No floating approximation: JS integer arithmetic, p<=1403; every modular product is reduced after each factor, differences/squares and weight intermediate integers remain well inside 2^53. The earlier LN direct product-derivative check is inherited, not rerun here. The scan is author validation, not independent review and not q+r-conditioned prime sampling.

Actual output (all exceptional rank-one/actual-zero witnesses included):
```json
{
  "out": {
    "fibers": 11581,
    "formal_zero": 0,
    "rank_one": 14,
    "actual_zero": 19,
    "actual_zero_simple": 19,
    "unit_roots": [
      0,
      63,
      11518
    ],
    "linear": 18,
    "double_root": 14,
    "disc_nonsquare": 0,
    "product_coordinate_checks": 11581,
    "prefix_checks": 2648
  },
  "ex": [
    {
      "m": 0,
      "j": 5,
      "p": 23,
      "Q4": 12,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 5,
      "j": 2,
      "p": 41,
      "Q4": 21,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 2,
      "j": 8,
      "p": 47,
      "Q4": 0,
      "S1": 33,
      "kind": "rank_one"
    },
    {
      "m": 6,
      "j": 7,
      "p": 67,
      "Q4": 0,
      "S1": 43,
      "kind": "rank_one"
    },
    {
      "m": 11,
      "j": 5,
      "p": 89,
      "Q4": 52,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 26,
      "j": 5,
      "p": 179,
      "Q4": 147,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 11,
      "j": 43,
      "p": 241,
      "Q4": 106,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 40,
      "j": 7,
      "p": 271,
      "Q4": 0,
      "S1": 88,
      "kind": "rank_one"
    },
    {
      "m": 4,
      "j": 89,
      "p": 383,
      "Q4": 0,
      "S1": 343,
      "kind": "rank_one"
    },
    {
      "m": 46,
      "j": 38,
      "p": 431,
      "Q4": 133,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 11,
      "j": 95,
      "p": 449,
      "Q4": 0,
      "S1": 148,
      "kind": "rank_one"
    },
    {
      "m": 50,
      "j": 47,
      "p": 491,
      "Q4": 371,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 62,
      "j": 32,
      "p": 503,
      "Q4": 71,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 7,
      "j": 131,
      "p": 569,
      "Q4": 433,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 99,
      "j": 5,
      "p": 617,
      "Q4": 582,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 1,
      "j": 152,
      "p": 617,
      "Q4": 445,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 105,
      "j": 10,
      "p": 673,
      "Q4": 335,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 35,
      "j": 116,
      "p": 677,
      "Q4": 0,
      "S1": 586,
      "kind": "rank_one"
    },
    {
      "m": 1,
      "j": 191,
      "p": 773,
      "Q4": 714,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 34,
      "j": 145,
      "p": 787,
      "Q4": 0,
      "S1": 695,
      "kind": "rank_one"
    },
    {
      "m": 44,
      "j": 140,
      "p": 827,
      "Q4": 0,
      "S1": 95,
      "kind": "rank_one"
    },
    {
      "m": 42,
      "j": 151,
      "p": 859,
      "Q4": 0,
      "S1": 556,
      "kind": "rank_one"
    },
    {
      "m": 157,
      "j": 2,
      "p": 953,
      "Q4": 10,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 76,
      "j": 128,
      "p": 971,
      "Q4": 897,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 132,
      "j": 47,
      "p": 983,
      "Q4": 129,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 75,
      "j": 139,
      "p": 1009,
      "Q4": 0,
      "S1": 768,
      "kind": "rank_one"
    },
    {
      "m": 167,
      "j": 28,
      "p": 1117,
      "Q4": 0,
      "S1": 1110,
      "kind": "rank_one"
    },
    {
      "m": 189,
      "j": 4,
      "p": 1153,
      "Q4": 0,
      "S1": 932,
      "kind": "rank_one"
    },
    {
      "m": 113,
      "j": 133,
      "p": 1213,
      "Q4": 0,
      "S1": 737,
      "kind": "rank_one"
    },
    {
      "m": 104,
      "j": 151,
      "p": 1231,
      "Q4": 811,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 166,
      "j": 76,
      "p": 1303,
      "Q4": 927,
      "S1": 0,
      "kind": "actual_zero"
    },
    {
      "m": 114,
      "j": 158,
      "p": 1319,
      "Q4": 0,
      "S1": 1255,
      "kind": "rank_one"
    },
    {
      "m": 183,
      "j": 70,
      "p": 1381,
      "Q4": 1338,
      "S1": 0,
      "kind": "actual_zero"
    }
  ]
}
```

The 14 rank-one cases and the 19 actual zeros are disjoint in this finite scan. All 19 actual zeros are simple; the formal polynomial is never identically zero within this window. 63 observations have one unit root and 11518 have two. This proves no universal primitivity beyond the finite window, but proves the universal discriminant obstruction limit and factorization above analytically.

Reproduction (executed standalone JavaScript):
```js
function scan(){
 const out={fibers:0,formal_zero:0,rank_one:0,actual_zero:0,actual_zero_simple:0,unit_roots:[0,0,0],linear:0,double_root:0,disc_nonsquare:0,product_coordinate_checks:0,prefix_checks:0},ex=[];
 function prime(n){if(n<2)return false;for(let k=2;k*k<=n;k++)if(n%k===0)return false;return true}
 function ok(b){if(!b)throw Error("assertion")}
 for(let d=4;d<=700;d++){
  const p=2*d+3;if(!prime(p))continue;
  const md=x=>(x%p+p)%p, mul=(...v)=>v.reduce((a,b)=>md(a*md(b)),1);
  const iv=Array(p).fill(0),f=Array(p).fill(1),fi=Array(p).fill(1);iv[1]=1;
  for(let i=1;i<p;i++){if(i>1)iv[i]=md(-Math.floor(p/i)*iv[p%i]);f[i]=mul(f[i-1],i);fi[i]=mul(fi[i-1],iv[i]);}
  const inv=x=>{x=md(x);ok(x!==0);return iv[x]},choose=(n,k)=>mul(f[n],fi[k],fi[n-k]),beta=(x,y)=>mul(f[x-1],f[y-1],fi[x+y-1]),sg=n=>n%2?-1:1;
  const pw=(a,n)=>{let z=1;while(n){if(n%2)z=mul(z,a);a=mul(a,a);n=Math.floor(n/2)}return z};
  for(let j=2;j<=Math.floor(d/2);j++){
   if((d-2*j)%3)continue;let m=(d-2*j)/3,M=m+1,U=2*m+j+1,g=j-1,r=m+j,J=mul(2,U-1,2*U-1);
   const X=mul(sg(M),choose(2*M,M),beta(M+g,2*U+1)), C=mul(sg(g-1),beta(g,2*U+2*M+1));
   let xp=mul(sg(g),inv(M+g));for(let i=1;i<=g;i++)xp=mul(xp,M+i,inv(2*(2*M+2*i-1)));
   ok(xp===X&&C===md(-inv(mul(g,choose(2*g,g)))));out.product_coordinate_checks++;
   let V=[0,0],Q=[0,0],A=[0,0];
   const add=(a,b)=>{a[0]=md(a[0]+b[0]);a[1]=md(a[1]+b[1])};
   for(const first of [true,false])for(const h of [g,g+1]){
    let L=first?U:M,K=first?M:U,mu=first?2:1,part=[0,0],full=[0,0];
    for(let a=0;a<=2*L;a++){
     let z=L-a,w=K+h+a,t=first?z:w,b=mul(mu,sg(h-1+a),choose(2*L,a),beta(h+a,2*K+1),z,w),bw=mul(b,U*U-t*t,inv(J));
     full[0]=md(full[0]+b);full[1]=md(full[1]+bw);if(a<=L){part[0]=md(part[0]+b);part[1]=md(part[1]+bw)}
    }
    let aff=part.map((v,i)=>first?[v,0]:[full[i],md(v-full[i])]);
    if(d<=100)for(let weighted=0;weighted<2;weighted++){
     let T=2*L+2*K+h,degree=h+1+2*weighted;
     const rf=(x,n)=>{let v=1;for(let i=0;i<n;i++)v=mul(v,x+i);return v};
     const ff=(x,n)=>{let v=1;for(let i=0;i<n;i++)v=mul(v,x-i);return v};
     let vals=Array.from({length:degree+1},(_,b)=>{let z=b-L,w=2*L+K+h-b,t=first?z:w;return mul(z,w,rf(2*L-b+1,h-1),weighted?mul(U*U-t*t,inv(J)):1)});
     let cs=[];while(vals.length){cs.push(mul(vals[0],fi[cs.length]));vals=vals.slice(1).map((v,i)=>md(v-vals[i]))}
     const H=B=>mul(T-B,cs.reduce((v,c,k)=>md(v+mul(c,ff(B,k),inv(T-k))),0));
     let B=mul(sg(L),choose(2*L,L),beta(L+h,2*K+1));
     let upper=mul(mu,sg(h-1),H(2*L),inv(rf(2*K+1,h)));
     let tail=mul(-mu,sg(h-1),H(L),B,inv(rf(L+1,h-1)));
     let independent=first?[md(upper+tail),0]:[upper,tail];
     ok(independent[0]===aff[weighted][0]&&independent[1]===aff[weighted][1]);out.prefix_checks++;
    }
    add(h===g?Q:V,aff[0]);add(A,aff[1]);
   }
   const T=V.map((v,i)=>md(v+Q[i])),Z=T.map((v,i)=>md(v-mul(r,A[i])));
   const t2=mul(C,g+1,4*g+1,inv(18),inv(2*g+1)),a2=mul(t2,g,inv(2),inv(2*g+3)),z2=md(t2-mul(r,a2));
   ok(T[0]===mul(4,t2)&&T[1]===md(-t2)&&A[0]===mul(4,a2)&&A[1]===md(-a2)&&Z[0]===mul(4,z2)&&Z[1]===md(-z2));
   const al=mul(-3,r,5*m+2*j+1,5*m+2*j+1),be=mul(32,g),a=md(mul(al,A[1],Q[1])+mul(be,Z[1],Z[1])),b=md(mul(al,A[0],Q[1])+mul(al,A[1],Q[0])+mul(2,be,Z[0],Z[1])),c=md(mul(al,A[0],Q[0])+mul(be,Z[0],Z[0]));
   const q4=md(Q[0]+4*Q[1]),s1=md(a+b+c),de=md(b*b-4*a*c);
   ok(md(16*a+4*b+c)===0);ok(de===mul(al,al,a2,a2,q4,q4));
   let zero=a===0&&b===0&&c===0;ok(zero===(q4===0&&s1===0));
   if(zero)out.formal_zero++;else{
    if(a===0){out.linear++;ok(b!==0);out.unit_roots[1]++}
    else{let other=mul(c,inv(mul(4,a)));let rho=other===0||other===4?1:2;out.unit_roots[rho]++;if(other===4)out.double_root++}
   }
   if(de!==0&&pw(de,(p-1)/2)===p-1)out.disc_nonsquare++;
   if(q4===0){out.rank_one++;ex.push({m,j,p,Q4:q4,S1:s1,kind:"rank_one"})}
   if(s1===0){out.actual_zero++;if(!zero){ok(md(2*a+b)!==0);out.actual_zero_simple++}ex.push({m,j,p,Q4:q4,S1:s1,kind:"actual_zero"})}
   out.fibers++;
  }
 }
 return {out,ex};
}
console.log(JSON.stringify(scan(),null,2));
```

## Next

Do not spend more work looking for nonsquare discriminants specifically at p=2d+3: the factorization proves that cannot work. Seek effective prime mass for the real root-adjacent candidates among non-edge labels, retaining the composite rough parts and actual scalar tests. If investigating edge primitivity further, target simultaneous Q(4)=0,S(1)=0, not rank alone. No change to inherited d<=5000 bridge; unbounded integer exclusion open. NOT_REVIEWED.
