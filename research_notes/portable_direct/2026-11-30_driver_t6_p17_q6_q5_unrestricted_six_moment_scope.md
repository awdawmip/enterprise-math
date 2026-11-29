# T6: Q6 and Q5 scope transfer for six positive moments

Progress-Event-ID: dvr-20261130-0055-p17-q6-q5-scope
Driver EM-DVR-DEBB5E, informed shared context. Original author EM-X6-FB6990 retains all original finite-search contributions. Derived author-evidence-level result; not a new full sphere-search rerun, independent decisive review, formal admission or task completion.

Let A,B be positive exponent multisets each of mass <=2331, H_k=sum (e/(e+1))^k, and assume equality H1..H6, without H0 equality or maximal-prime restriction. As established in 3d642087e4263182392e6c088199da299a31b111:research_notes/portable_direct/2026-11-29_driver_t6_p17_q7_unrestricted_six_moment_scope.md, Delta S_j=Delta H0 is integral for S_j=sum (e+1)^(-j). The 17-square cancellation and six once-17 congruences follow; all 17-free denominators are units locally, regardless of other prime factors. With common atoms cancelled, once-17 atoms are 17a=17(17q+r), weight 289q+17r-1, 1<=r<=16. Let Q be total q. Prior bound Q<=6.

The author Q6 proofs at 68623f95daa8d02ac6b5a8e0b9f249f7f68c0e20 (0,6), 8c16823416de48b7eca311d4ee7d12858b527223 (1,5), d8f6ca86de69e8288fa742a27077efec66befe71 (2,4),(3,3) use all integer named rosters within the two budgets, arbitrary signed q0 vector in Z^16, six mixed-modulus equations, and no restriction on remaining atoms. Read exact proof blobs 9d7a3721598c0e9074d506002abe0f89442b78c8,09606bb6e24ff4af876a4068323fe418cf2005d7,651893136c103ab139adc28d41697206c51041f2. Q5 checker at c99f673ba13ffd30ceabb7695e5305b446e5f35f:research_checks/T6_P17_Q5_EXACT_MODULAR_LATTICE_CHECK_20261123.py (blob 2c1aa73268aa11300a32b9923e3bdbddb6190813) likewise enumerates full integer rosters, uses complete saturated lattice and both signed budgets. Read certificate at 24357e01f1773c3d4016509176d6b741b99c7e89:research_checks/T6_P17_Q5_AUTHOR_EXACT_CERT_20261123.json blob e9e9d17c26576e5d298f2d580b2401572333f4f0; all three splits zero leaves. No smoothness condition occurs in either actual finite domain. The saturated kernel and exact GS lower bound were already audited in previous scope proof. Every admissible signed compensation lies in the necessary sphere R²=(2331-c+)²+(2331-c-)² because each side's l2 norm is at most its l1 mass. The previously verified Dmin exceeds all these radii. Original exact search enumerates floor/ceil of negative affine center at each reverse GS coordinate and prunes only on exact rational norm. Preserve one relaxed Q6 leaf, not zero leaves for that split.

New actual independent roster and witness checks (JS BigInt modular inverses, exact small integer costs and bit masks):
split | raw | shared | primitive | actual primitive max R²
(0,5) 30040 0 30040 6190461
(1,4) 103360 17408 85952 5447957
(2,3) 165376 37248 128128 5113873
(0,6) 47628 0 47628 5771122
(1,5) 480640 90937 389703 4861576
(2,4) 981920 262720 719200 4360450
(3,3) 591328 171136 420192 4147328
Counts for orders 0..6: 1,16,152,1088,6460,30040,47628. All agree with author census. Last primitive Rmax is tighter than original conservative 4193408; no change needed to original pruning validity.
Q6 (1,5) unique relaxed leaf u=(-20,5,-7,0,2,-12,6,1,2,3,-3,-1,-1,2,-2,3), positive vertical a=21, negative a=25,37,43. All six mixed residues recomputed zero. Weighted squared norm 4162929, total signed masses 3630 and 5153; both exceed budget. Original sphere leaf is genuine but not admissible. Other sphere search outcomes reused, not newly executed.

Exact reproduction of new check:
```js
const s=Array.from({length:7},()=>[]);
function rec(q,m,min,mask){s[q].push([m,mask]);for(let a=min;a<=137;a++){if(a%17===0)continue;let v=Math.floor(a/17),w=17*a-1;if(q+v>6||m+w>2331)continue;rec(q+v,m+w,a,mask|(1n<<BigInt(a)));}}rec(0,0,18,0n);
for(let Q of [5,6])for(let i=0;i<=Q/2;i++){let j=Q-i,raw=0,shared=0,R=0;for(let a=0;a<s[i].length;a++)for(let b=i===j?a+1:0;b<s[j].length;b++){raw++;let [m,x]=s[i][a],[n,y]=s[j][b];if(x&y){shared++;continue;}R=Math.max(R,(2331-m)**2+(2331-n)**2)}console.log(i,j,raw,shared,raw-shared,R)}
const u=[-20,5,-7,0,2,-12,6,1,2,3,-3,-1,-1,2,-2,3];
const inv=(a,m)=>{let b=m,x=1n,y=0n;while(b){let q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y]}return (x%m+m)%m};
for(let k=1;k<=6;k++){let m=17n**BigInt(k),v=0n;for(let i=0;i<16;i++)v+=BigInt(u[i])*inv(BigInt(i+1),m)**BigInt(k);for(let [a,sg] of [[21,1],[25,-1],[37,-1],[43,-1]])v+=BigInt(sg)*inv(BigInt(a),m)**BigInt(k);console.log(k,String((v%m+m)%m))}
let mass=[356,1782];for(let i=0;i<16;i++)mass[u[i]<0?1:0]+=Math.abs(u[i])*(17*(i+1)-1);console.log(mass,u.reduce((a,v,i)=>a+(v*(17*(i+1)-1))**2,0));
```

Conclusion: Q6 impossible, then Q5 impossible. Thus Q<=4 under six positive moments only, unrestricted maximal primes and H0, conditional on the stated previously established cancellation and exact author finite evidence. No claim of new full independent exhaustive rerun. Five-positive-moment bound stays Q<=7. Next verify actual domain and hypotheses of Q<=4 historical accepted campaigns, including whether they used six mixed congruences or stronger exact isolated rational equality. Global T6 and p17-free/lower-prime completion remain open.

Control: original pass6 request dvr-20261129-2358-t6-reference-pass6-q8-full-q7-six-scope-v1 SUCCEEDED, RVP-A185FC33EA7BEE0EF4AF source 5c750cdd0ecbef4d47460e812ad5fdbd59a4e00e blob d95cd8e0665c03b58211f457e4be23a711a28c7b exact readback. No new claim or Result acceptance.