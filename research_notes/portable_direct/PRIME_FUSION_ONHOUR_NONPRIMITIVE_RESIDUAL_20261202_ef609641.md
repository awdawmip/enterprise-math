# Prime Fusion: exact nonprimitive residual and guard boundary (portable)

2026-12-02. Author EM-ENTERPRISE-9C9163, session MCP-de3e5bafb24f43f4a5e6285e7601676a. Mother OBJ-PRIME-FUSION-MACHINE-CHECKED-THEOREM-PACKAGE. Independent PORTABLE unit, AUTHOR_PROVED / NOT_REVIEWED / NOT_ADMITTED. Not a formal F2 or F3 task, not a Driver review or Lean build. No change to frozen F2.

## Provenance and authority
- Previous durable frontier: 3edc25909eb3bddaff4f5bd20c026cd6a49dfa92:research_notes/portable_direct/PRIME_FUSION_F2_ONHOUR_INTERFACE_COMPATIBILITY_20261202_c2941c0a.md. Consume, do not repeat T7/T8 or historical build.
- Frozen author EM-PFF2-711F6F, RR-80665B86477BADFB81AD, frozen revision 72e8c6adc0a9887ddfda9c0bd763f76ff08ba2a3. TP2-7C31E9A4D5B6082F14CE at 7a19cc17df741f4f41277b9b60484009dccc4dd3, taskbook blob 52100749a830a464f8af8b17571a31629087adde. Original #7124 read-only receipt succeeded, persisted checkpoint NOT_FOUND, frozen RR branch reference absent from immutable manifest. No authority to reincorporate it. PR #1135 historical integration route.
- Exact frozen source at 72e8c6adc0a9887ddfda9c0bd763f76ff08ba2a3: EnterpriseMath/PrimeFusion/Channels.lean (598579174c08d34204934fe0925c6cfa21141877), PointedQuotient.lean (d69f498c07bc2a47bb9fe4a6029ae09f60d76469), PointedRecovery.lean (df40c37ebd99a8046e4c9f08ff705ea9205cf406), Reconstruction.lean (99664d67d0b0aac74dbbffef9ff38518b3a40ee3), DualPrime.lean (da4231feb4ee78e6a5fafe6b8a3bf1571ed717ff). Reuse channel_gcd_exact, channelResidueMap, primitive_b_H_isCoprime and primitive CRT guard. Existing primitive interface is not erroneous.
- P000 and ACTIVE worldview read: algebraic integer pair is an external auxiliary carrier, not a native plane or complete six-axis embedding. No new native computation or physical claim.
- Own recovery #7143 SUCCEEDED, no pending mutation, claim, run or upload; original D24 work released, neutral archived staging not counted as contribution. No formal Task acquired in this unit. Equal-share reserve 5a660245a1495dd3301fe70c16ac230d66b2bfb2, start bfc25b61921bc5d27425a3340a2897985df85984, full immutable ledger readbacks verified. Platform run ef609641-7658-8332-84b0-951466354566. Low waterline X6 spatial foundation deferred, debt retained. Scope from docs/PORTABLE_RESEARCH_PROTOCOL.md, user independently authorized boundary tests. 

## 1. Exact carrier and residual
Let a,b be integers not both zero, d=gcd(|a|,|b|)>0, A=a/d, B=b/d. Put n=A^2+B^2, c=A^2-AB+B^2, h=nc, N=d^2 n, C=d^2 c, H=NC=d^4 h. From existing T2, gcd(n,c)=1. Hence gcd(N,C)=d^2 and L=lcm(N,C)=d^2 h.

Use the actual frozen lattice observation t=bx-ay modulo H (x,y arbitrary integers). Bezout for A,B implies its image is exactly dZ/H, cardinal H/d=d^3 h. The ordered pair observation psi(t)=(t mod N,t mod C) has attainable pairs (u,v) precisely when d divides u and v, and u=v mod d^2. Necessity is immediate. Sufficiency: divide residues by d and apply generalized CRT modulo dn and dc, whose gcd is d. Recover t0 in [0,L), divisible by d, uniquely. All preimages are t=t0+kL, 0<=k<d^2. Thus the attainable pair count is m=L/d=dh and exact fiber size d^2. A worst-case binary residual needs ceil(log2(d^2)) bits and this is sharp by cardinality. This recovers the fused scalar residue only, not full lattice coordinates or provenance.

After dividing t by d, exact sequence of additive groups:
0 -> Z/d^2 -> Z/(d^3 h) -> Z/(dh) -> 0,
where the left injection multiplies by m=dh. For d>1 it is nonsplit: a section sends 1 modulo m to z=1 mod m, and m z=0 mod d^2 m would force d^2|z, contradicting z=1 mod d. In coordinates s=t/d=s0+km, 0<=s0<m, the addition law is
s0''=(s0+s0') mod m;
k''=(k+k'+floor((s0+s0')/m)) mod d^2.
The carry is required; an independent addition of residual labels is not exact. This is structural residual preservation, not numerical roundoff. For d=1, the fiber and residual disappear, agreeing with existing primitive CRT.

## 2. Pointed linear congruence negative control
Consider the naive extension br+a=0 mod H, not the accepted primitive-only construction. After dividing by d it becomes Br+A=0 mod D=H/d=d^3 h. Existing primitive_b_H_isCoprime for (A,B) gives gcd(B,h)=1. If gcd(B,d)>1 a common prime divides B and D but not A, hence no solution. Otherwise B invertible modulo D and H, with exactly d lifts r modulo H.

For every solution, let f=r^2+1 and g=r^2+r+1. Exact identities:
B^2 f = n+(Br+A)(Br-A);
B^2 g = c+(Br+A)(Br+B-A).
The first right side is n(1+d^3 c k) for some integer k, and every prime dividing H/n=d^4 c divides d^3 c. Thus gcd(H,f)=n, since B is a unit modulo H. Similarly gcd(H,g)=c. The integers f and g are coprime because their difference is r and gcd(r,r^2+1)=1. Thus gcd(H,fg)=h. The full fused polynomial is never zero modulo H for d>1: its gcd with H is smaller by factor d^4. Also, no r whatsoever can satisfy N|f and C|g when d>1, since d^2 would divide both coprime f and g. No oriented idempotent e=0 mod N and e=1 mod C exists then either, by gcd(N,C)=d^2. The accepted coprime guard cannot be removed by just retaining a pair of residues or reusing its pointed linear equation.

Example a=4,b=2: d=2, n=5,c=3,h=15,N=20,C=12,H=240,L=60,m=30. The 120 attainable fused scalar residues map to 30 ordered pairs with fibers of size 4. Linear roots 118 and 238 mod 240 give gcds 5,3,15, not 20,12,240. The defect is a uniform exact factor 16 in the fused polynomial gcd.

## 3. Actual author recomputation
All signed pairs a,b in [-6,6] excluding (0,0), BigInt integer operations. Executed full residue scan modulo H for each pair; compatibility exhaustively checked over d-multiple channel residues; carry tested for each base coordinate i against 0,1,m-1 with maximal residual labels. Counts: 168 pairs (72 nonprimitive), 184548 fused residues scanned, 90940 total distinct attainable ordered pairs, 150 soluble and 18 insoluble pointed equations, 272 linear solutions, 272816 carry checks, zero failures. These are author checks, not independent review or a substitute for universal proof. The exact reproduction program (same loop):
```js
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
const mod=(a,b)=>(a%b+b)%b;
let pairs=0,nonprim=0,residues=0,images=0,soluble=0,insoluble=0,linear=0,carryTests=0,fail=[];
for(let a=-6n;a<=6n;a++)for(let b=-6n;b<=6n;b++){
 if(a===0n&&b===0n)continue;
 pairs++;let d=gcd(a,b),A=a/d,B=b/d,N=a*a+b*b,C=a*a-a*b+b*b,H=N*C,n=N/(d*d),c=C/(d*d),h=n*c,L=H/(d*d),m=L/d;
 if(d>1n)nonprim++;let map=new Map(),sols=0;
 for(let t=0n;t<H;t++){
 residues++;if(mod(b*t+a,H)===0n){sols++;linear++;let f=t*t+1n,g=f+t;if(gcd(H,f)!==n||gcd(H,g)!==c||gcd(H,f*g)!==h)fail.push(["linear",String(a),String(b),String(t)])}
 if(t%d!==0n)continue;let x=t%N,y=t%C,key=x+":"+y;map.set(key,(map.get(key)??0)+1)}
 if(BigInt(map.size)!==m||[...map.values()].some(z=>BigInt(z)!==d*d))fail.push(["fiber",String(a),String(b)]);
 images+=map.size;
 if(gcd(B,d)===1n){soluble++;if(BigInt(sols)!==d)fail.push(["sol count",String(a),String(b)])}
 else{insoluble++;if(sols!==0)fail.push(["no sol",String(a),String(b)])}
 for(let x=0n;x<N;x+=d)for(let y=0n;y<C;y+=d)if(map.has(x+":"+y)!==(mod(x-y,d*d)===0n))fail.push(["compatibility",String(a),String(b)]);
 for(let i=0n;i<m;i++)for(let j of [0n,1n,m-1n]){
 if(j>=m)continue;const k=d*d-1n,z=i+k*m,w=j+k*m,R=mod(z+w,H/d),v=mod(i+j,m),t=mod(2n*k+(i+j)/m,d*d);
 carryTests++;if(R!==v+t*m)fail.push(["carry",String(a),String(b)])}
}
console.log({pairs,nonprim,residues,images,soluble,insoluble,linear,carryTests,failCount:fail.length});
```

## 4. Handoff
Mother objective unchanged. Completed: exact fiber, additive extension and carry, solvability and gcd obstruction outside primitive guard, finite author verification. Do not redo frozen T7/T8, prior compatibility analysis, or this arithmetic boundary computation without a defined verification need. Native Lean integration/build and independent review remain owed on existing responsible route; no formal claim or new task created. Existing protected Driver route must not be borrowed. For a later allocated portable unit, inspect actual operation consumers of the labelled quotient and determine whether nonprimitive state is in scope before using the residual carry; if no consumer, retain as negative control, not expanded theorem package. Preserve the original labels, integer values, observer and operation scope. No session mutation pending; no native claim to release. Finish shared budget separately with real source readback.
