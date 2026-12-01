# T6 p13 Q18(9,9): full three-residue union-support exclusion and weighted residue-code bound

2026-12-01, ChatGPT informed independent portable research, worker 6aca191dbd7c8191a2ba3714fcc5be7d, actual run 7247c878-297c-8322-abc6-278c619e0316. AUTHOR_CHECKED / NOT_REVIEWED / NOT_ADMITTED. No native SID, Task CLAIM, independent Driver review, Result, or Activity association asserted.

## Source and boundary
- Mother EM-T6-SHAPE-MOMENT-EXACT-THRESHOLD, equal-share reserve 65b36d39143506c9a2b9a80a4004f54a38c2795d, start 456b7b0d5a1a460f3b51cbb24eb7f2f25bc8f94e, both immutable ledger bytes read back. Start 2026-12-01T14:13:19.128Z. 75 global eligible groups, 60 at minimum, selected service waterline 0. Live native inventory read r2-7247c878-inventory-read and exact Driver task read r2-7247c878-t6-owner-read WAITING_RESOURCE/EVENT_READ_CONTROL_BUSY; no owner inferred, no shared ownership change. Prior lane budget run YIELDED, no unresolved mutation recorded. Candidate selection used actual portable map refs for T6 and Geometry-BRC, not fabricated native inventory.
- GK immutable main eb660a903517bf4478e38b5b9cf399a92c7474c4, both entry blobs verified 25ae05640c7920104820dba91a1df5e9fafca25e / 108cd58e0458070b5f1a8171d2f66c8c3d0aa613. Current P000 V4 startup c6d4d2d79b09537bdae55253baef9c28583e44dc matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview, Source foundation startup e187042f8b16f974c962609b9c69c457e6a84a02, portable protocol, current continuation, method and allocation controls read. This work is exact auxiliary integer arithmetic, not native physical BRC attribution or a modification of P000.
- Reuse frozen science d84bd940cfb093cdc60e569f15cad58772a51dca and the local necessary congruence model in 50b8420e03b8c281fe1238dde3182c6bee6ee0e2:research_notes/driver/2026-12-01_t6_p13_q24_complete_two_stage_crosscheck.md (blob 27595da6cef663ef87f425aa681cc9d85f5b00ea); derivation in adeb0b5fce4acb959d93374b5548caeef5a5ea53:research_notes/driver/2026-12-01_t6_p13_q26_two_stage_exact_crosscheck.md. Preserve original EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F, EM-T6SM-B134BD and Driver EM-DVR-DEBB5E contributions. Q18(10,8) is a separate onhour rank-slab route (c4d936caa1c814c1174a33cf277c0c0eefdfb598:research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_0101_20261130.md); do not repeat or claim its coverage. That note explicitly has Q18(9,9) OPEN. Later Q23/Q22/Q21 commits exist; no new closure claimed there. Searches for Q18 equal split/residue support returned no indexed hits; not a global novelty assertion.

## Exact local model and theorem
Under the retained common-atom cancellation and prior valuation >=2 exclusion at p=13, let b=(e+1)/13=13q+r, q>=0, 1<=r<=12, e=169q+13r-1. On either side the mass cap is 2331. Define Q=sum q, w(r)=13r-1 and signature S_j=sum b^(-j) modulo 13^j, j=1..6. Equal original moments imply equality of these necessary local signatures by the prior binomial inversion and p-local reduction. We work on the larger ALL-unit domain, not imposing smoothness, H0 equality, or maximal-prime restriction; this can only strengthen a proved exclusion. For the Q18 equal split Q=9 on each side, residual cost sum w(r)<=810 and q<=9.

Let n_r(A) be the count of residue r in a side multiset A and d_r=n_r(A)-n_r(B). Reducing each signature equality modulo 13 gives sum_r d_r r^(-j)=0 (j=1..6). If the union of residue supports has size k<=6, take the first k equations on the k distinct nonzero x_r=r^-1 in F13. The coefficient matrix is Vandermonde times diag(x_r), hence nonsingular. Therefore every d_r is divisible by 13. This does NOT identify counts as integers; retain all possible lifts, including zeros and multiples of 13.

**New finite theorem:** In Q18(9,9), no distinct admissible valuation-one side multisets with union residue support <=3 have equal six signatures. Thus any surviving cancellation-normalized nonempty Q18(9,9) pair must use >=4 distinct residues jointly. This is a proper subcase, not global Q18 exclusion, threshold T6=2332, or Result admission.

Proof of complete coverage: for each of the 220 triples 1<=r<s<t<=12 include all rosters with support contained in the triple (zero counts allowed). Partition by the three counts mod 13, necessary by the lemma. Enumerate n,m,o>=0 in those classes with weighted cost <=810. For each residue and count n, its nonzero q entries form a unique sorted positive integer partition of its q total, of length <=n, padded with n-length zero q atoms. Enumerate all q-total splits summing to 9 and all three partitions. This represents every side exactly once within its support triple. The independent unbounded coin DP per triple counts each side histogram at Q=9, positive cost<=810, with atoms (q,w) for q=0..9 and each residue. Ascending q and cost allows multiplicity, including q=0 since w>0; compare the exact total for every triple. All counts below 8 million per triple, exact JS safe integers. No random hashing.

Within a bucket S_j mod 13 is determined by residue counts. Thus retain floor(S_j/13) for j=2..6; S_1 is determined. Pack the first four retained lanes (radices 13,13^2,13^3,13^4, product 13^10) then floor(last/8) in radix ceil(13^5/8)=46412, with last mod 8 in a separate set. Key <13^10*46412<2^53, exact integer. Division floors safe (inputs integer; radix distances bounded). Every modular inverse and product is exact: (13^6)^2<2^53, all multiplicity sums below 68*13^6, signed Euclid intermediates below safe integer range. This is injective encoding of all six signatures conditional on bucket. For each triple, duplicates=0 proves injectivity; cross-bucket equal signatures impossible. Every union-support<=3 pair is contained in a triple. With common atoms canceled, identical multisets cannot be nonempty at Q=9. QED at finite author-computation scope.

## Actual execution
V8 code-mode, three completed disjoint support-triple batches, each independently compared total with coin DP. Counts include repetitions across different support triples, NOT unique global rosters:
- r>=2: 165 triples, 23,236,864 profiles, zero duplicates; grouped by first r: (2,45,14864965), (3,36,5013050), (4,28,1960327), (5,21,827043), (6,15,347646), (7,10,142493), (8,6,57221), (9,3,20064), (10,1,4055).
- r=1,s<=3: 19 triples, 47,292,795 profiles, zero duplicates. s=2, t=3..12 counts 7956139,5585434,4205552,3314677,2699185,2254420,1920824,1663009,1459471,1297423. s=3,t=4..12 counts 3435775,2585523,2028434,1652852,1374990,1171966,1011428,888739,786954.
- r=1,s>=4: 36 triples, 19,086,072 profiles, zero duplicates. s=4 counts 1795823,1410146,1149555,952756,809482,701986,612297,542978; s=5 1053635,855434,709526,600807,520020,455241,402102; s=6 667363,553373,468948,403849,352717,312783; s=7 446102,378628,326647,284511,251323; s=8 312298,268427,233949,206800; s=9 227519,197435,173947; s=10 167724,149316; s=11 130625.
Total 220 triples / 89,615,731 profile checks / 0 duplicate keys / 220 successful count checks. Last completed at 14:19:40.975Z. Separate preliminary 66 pair supports gave 1,503,379 profiles, zero duplicates, also DP-checked. Pair result is subsumed, do not count as additional distinct proof domain.

Reproduction JS (same executed triple kernel, consolidated loop bounds; run batch 0,1,2 separately):
```js
function tripleBatch(batch){
const Q=9,B=810,p=13,M=Array.from({length:6},(_,i)=>p**(i+1)),w=r=>13*r-1;
function inv(a,m){let b=m,x=0,y=1;while(a){let k=Math.floor(b/a);[a,b]=[b%a,a];[x,y]=[y,x-k*y]}if(b!==1)throw Error("nonunit");return (x%m+m)%m}
const a=Array.from({length:13},(_,r)=>r?Array.from({length:Q+1},(_,q)=>M.map((m,j)=>{let v=inv(13*q+r,m),z=1;for(let k=0;k<=j;k++)z=z*v%m;return z})):null);
let P=Array.from({length:Q+1},()=>[]);function part(q,min,cur){if(!q){P[cur.reduce((a,b)=>a+b,0)].push(cur.slice());return}for(let k=min;k<=q;k++){cur.push(k);part(q-k,k,cur);cur.pop()}}for(let q=0;q<=Q;q++)part(q,1,[]);
const A=Array.from({length:13},(_,r)=>r?Array.from({length:Math.floor(B/w(r))+1},(_,n)=>P.map(ps=>ps.filter(t=>t.length<=n).map(t=>M.map((m,j)=>((n-t.length)*a[r][0][j]+t.reduce((z,q)=>z+a[r][q][j],0))%m)))):null);
function countDP(rs){let d=Array.from({length:Q+1},()=>Array(B+1).fill(0));d[0][0]=1;for(const r of rs)for(let k=0;k<=Q;k++)for(let i=k;i<=Q;i++)for(let c=w(r);c<=B;c++)d[i][c]+=d[i-k][c-w(r)];return d[Q].reduce((a,b)=>a+b,0)}
let rows=[],bad=[];let total=0,duplicates=0;
for(let r=1;r<=12;r++)for(let s=r+1;s<=12;s++)for(let t=s+1;t<=12;t++){
if(batch===0?r<2:batch===1?(r!==1||s>3):(r!==1||s<4))continue;
let seen=0,dups=0;for(let u=0;u<13;u++)for(let v=0;v<13;v++)for(let h=0;h<13;h++){
const keys=Array.from({length:8},()=>new Set());
for(let n=u;n*w(r)<=B;n+=13)for(let m=v;n*w(r)+m*w(s)<=B;m+=13)for(let o=h;n*w(r)+m*w(s)+o*w(t)<=B;o+=13)for(let q=0;q<=Q;q++)for(let k=0;k<=Q-q;k++)for(const x of A[r][n][q])for(const y of A[s][m][k])for(const z of A[t][o][Q-q-k]){
let key=0;for(let j=1;j<=4;j++){let f=x[j]+y[j]+z[j];if(f>=M[j])f-=M[j];if(f>=M[j])f-=M[j];key=key*(M[j]/13)+Math.floor(f/13)}
let f=x[5]+y[5]+z[5];if(f>=M[5])f-=M[5];if(f>=M[5])f-=M[5];let b=Math.floor(f/13);key=key*Math.ceil(M[5]/104)+Math.floor(b/8);const set=keys[b%8];seen++;if(set.has(key)){dups++;if(bad.length<20)bad.push([r,s,t,u,v,h,key,b%8])}else set.add(key)
}}
const expected=countDP([r,s,t]);if(seen!==expected)throw Error("count mismatch "+r+","+s+","+t+" "+seen+" "+expected);rows.push([r,s,t,seen,dups]);total+=seen;duplicates+=dups;
}
return {supports:rows.length,total,duplicates,bad,rows};
}
```

## Additional reusable weighted residue-code certificate
Write f(r)=d_r mod 13 as the unique polynomial function on F13* of degree <=11. The power-sum relation gives coefficient c_j=0 for j=1..6 since sum r^m=-1 when 12 divides m and zero otherwise. Thus f belongs to span of powers 0,7,8,9,10,11. Every nonzero f has total weighted signed-lift cost at least min_f sum_r (13r-1) min(f(r),13-f(r)), as counts on the two sides dominate absolute count differences. Exact enumeration of all 13^6=4,826,809 polynomials gave minimum 638; exactly two minimizers, opposite residues [12,7,12,0,1,1,0,0,0,0,1,12] and [1,6,1,0,12,12,0,0,0,0,12,1]. Consequently if both residual budgets together are <638, each count difference is a multiple of 13 (not necessarily zero). For Q23 (13,10) none of the nonzero codewords has even a minimal signed lift fitting separate residual budgets (134,641); for (12,11) four codewords/four minimal lifts fit (303,472). This is a pruning result, not a new Q23 closure. For actual lifts of nonzero residue a one need only test a or a-13 for feasibility (larger magnitudes increase one side's cost); at a=0 use zero for the minimal representative. Do not infer that all actual lifts are minimal. More general proof use this as a necessary cost filter for all Q splits; it does not bound common residue count mass as zero.

Executed weighted code kernel, same search with reduced output:
```js
const w=Array.from({length:12},(_,i)=>13*(i+1)-1);
const pow=(r,k)=>{let x=1;while(k--)x=x*r%13;return x};
const basis=[0,7,8,9,10,11].map(k=>w.map((_,i)=>pow(i+1,k)));
const half=(offset)=>{let out=[];for(let a=0;a<13;a++)for(let b=0;b<13;b++)for(let c=0;c<13;c++){out.push(w.map((_,i)=>(a*basis[offset][i]+b*basis[offset+1][i]+c*basis[offset+2][i])%13))}return out};
const L=half(0),R=half(3), splits=[[13,10],[12,11],[13,9],[12,10],[11,11],[13,8],[12,9],[11,10]].map(([a,b])=>({a,b,P:2331-169*a,N:2331-169*b,words:0,lifts:0,min:Infinity,examples:[]}));
let min=Infinity,minCount=0,minWords=[],visited=0,zero=0,under=0;let hist={};const d=Array(12),tail=Array(13);
for(const l of L)for(const r of R){visited++;let total=0,nonzero=false;for(let i=0;i<12;i++){let a=l[i]+r[i];if(a>=13)a-=13;d[i]=a;if(a)nonzero=true;total+=Math.min(a,13-a)*w[i]}if(!nonzero){zero++;continue}if(total<min){min=total;minCount=0;minWords=[]}if(total===min){minCount++;if(minWords.length<5)minWords.push(d.slice())}
if(total>1113)continue;under++;hist[total]=(hist[total]||0)+1;tail[12]=0;for(let i=11;i>=0;i--)tail[i]=tail[i+1]+Math.min(d[i],13-d[i])*w[i];
for(const s of splits){if(total>s.P+s.N)continue;let count=0;let best=Infinity,ex=null;let lift=Array(12);
function dfs(i,P,N){if(P>s.P||N>s.N||P+N+tail[i]>s.P+s.N)return;if(i===12){count++;if(P+N<best){best=P+N;ex={P,N,d:lift.slice()}}return}let a=d[i];lift[i]=a;dfs(i+1,P+a*w[i],N);if(a){lift[i]=a-13;dfs(i+1,P,N+(13-a)*w[i])}}
dfs(0,0,0);if(count){s.words++;s.lifts+=count;s.min=Math.min(s.min,best);if(s.examples.length<2)s.examples.push({residues:d.slice(),...ex})}
}}
```
Observed visited=4826809, zero=1, min=638, minCount=2, under (<=1113)=630; split (a,b): nonzero words / minimal lifts / min admissible cost: (13,10) 0/0/none; (12,11) 4/4/638; (13,9) 2/3/794; (12,10) 17/21/638; (11,11) 26/42/638; (13,8) 27/33/794; (12,9) 89/116/638; (11,10) 145/202/638. Codeword enumeration exact (basis independent by polynomial uniqueness), lift DFS prunes only nonnegative budget/cost necessities. Weighted minima author-computed; no independent rerun of entire code or Lean claim.

## Next
For Q18(9,9) union-support >=4 remains OPEN. Extend modular-count buckets to four through six residues (Vandermonde still applies), exploiting weighted count budget and per-residue partition signature joins rather than brute rank slabs. For >=7 support retain full weighted residue-code fibers. Preserve actual partial scope and do not repeat 220 triples or the subsumed pair scope; no new native Task, owner change, or formal Result. Next worker allocation independent of this saved frontier.
