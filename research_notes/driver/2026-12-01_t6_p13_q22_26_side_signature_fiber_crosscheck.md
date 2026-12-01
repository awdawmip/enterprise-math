# T6 p13 v1 Q22–26: side-signature and three-filler audit
Driver EM-DVR-DEBB5E / DA-2C461358FCCA215C8753, shared informed context, frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Original author EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F. No claim, Result acceptance, or promotion.
 
Original pass26 request dvr-20261201-1505-t6-reference-pass26-q12-complete-v1 SUCCEEDED; RVP-67474888570F27EF13FA at ce53f1afaaa14c3f7294d638f233f897207ac8c1, immutable blob 9775b5079f50566fb7a0832cee60dd4cf10d0013 independently fetched. Existing Q12 scope retained. Author activity blob dbc9611daade521ff7fa75c565632cb9f877ad8b has 523 checkpoints and separate Q18 frontier; no overlap with this review.
 
## Mathematical transfer and coverage
For cancellation-normalized cap 2331, a=e+1 and maximum valuation v at p=13, multiply the original H_k equality by 13^(vk). Each maximal valuation term contributes (-1)^k b^(-k) modulo 13^k (since 13^(vk)(1-1/(13^v b))^k=(13^v-b^-1)^k); every lower valuation term vanishes modulo 13^k. This proves the necessary observer directly for H1..H6, without requiring H0 equality. For v=1, 1<=b<=179, 13 does not divide b, Q_side=sum floor(b/13)<=13 by mass 13b-1 >=169 floor(b/13). Thus Q<=26. Q22..26 splits respectively (11,11),(12,10),(13,9); (12,11),(13,10); (12,12),(13,11); (13,12); (13,13), up to exchange.
 
Author proof pins (all under research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/):
PROOF.md c3ff570299f522ac6d18159a399e02922654fb4c blob 8d646291284c790f35f615ffc5fb35bd1eb4a380; Q24_EQUAL_SPLIT.md 50fcf1eb59fafd7e8d356fe31adf3a416840e1da blob 2bb79464e8e41a373fc7a5b4d2a0b50712966c9f; Q24_CROSS_JOIN.md 18d8e54edb1d48404ece526a63a63c26c6f2cb3e blob 98e434a93932f2d6b90b594fbd13ab5c517bbe5b; Q23_THREE_ATOM_FIBER.md 4f9e1b1323c4a959667d97ea8cc522622437b27e blob dc9f44c6a80a6e8b9ec69f91614fa585a26987e7; Q22_THREE_ATOM_FIBER.md 5c7b572f15282cefc1b776b38b7769ea4b1deac3 blob a9c435241c3534a0d4d0938e576c42b9aebc502f.
 
Read actual C++ high_q.cpp @9a875b3001e20931c8fb9a7395d3ba9b38cf6163, q24_self_join.cpp @9e1326790c651af1465db8153bb2e0d9b1570e0e, q24_cross_join.cpp @85334baf434682615a91ab7c0f680d9ed2d7d4ef, q23_fiber.cpp @f51cdf2896682202811a80ac245552a78ccb1a99, q22_fiber.cpp @c7ae0afb807cd9c5143c2cc073b0812349479224. Sorted enumeration with positive costs and order constraints covers each multiset once; exact full signature or mixed radix packed key used at Q24..26. The Q23/22 filler projection subtracts a solution for upper rows modulo L=13^4; lower key is additive and annihilates filler. Independently calculated F rows:
[1,7,9]; [1,127,94]; [1,824,651]; [1,26776,13399]; [1,127632,337678]; [1,4148039,3330432].
Upper 3 rows mod13 are [1,9,9],[1,11,3],[1,12,1], determinant 2 mod13. A is invertible mod L. Centered difference uniquely determines any feasible filler difference because |delta_j|<=194< L/2. Minimal positive/negative parts are the cheapest pair; original upper residues must still agree at their original moduli. Equal base has only delta=0. Source implements sign orientation and remaining budgets correctly; lower key mixed-radix is injective on quotient coordinates, and disjoint depth-three subtree partition includes prefix emissions. All integer products within int64 bounds. This is scoped review, not independent full replay of large joins.
 
## Executed independent checks
Use BigInt DP directly in actual mass (not reduced mass), with complete b atom domain. 12 mass histograms from seven immutable outputs, each 2332 coefficients including zeros, all 27,984 comparisons match:
output.txt @4913dd65648c942aafde118fab5911e830d8566b (Q13,Q12 full); q24_cross_output.txt @2a4d1ef769a8eb94c7498691c67979aff60eb1cc (Q11 full); fiber12.txt @55700792b47237ec8e1c256ce3adbe83d922f702 (Q12,Q11 base); fiber13.txt @1956d77ba0cf1ea04876b04be61b45239f930bc6 (Q13,Q10 base); q22_11.txt @c5788a847a0b7ad73c09f16ab89a584e6fb61b62 (Q11 base); q22_12.txt @559c4b18c3d33febc631246d445b459b80951359 (Q12,Q10 base); q22_13.txt @2891a73c31f68cdb4cd957b250d22b0aeca205a1 (Q13,Q9 base). For Q9..13, convolution of base with weights 12,25,38 matches all 11,660 full coefficients. Totals:
Q9 full 47310131819 base 701567521; Q10 full 7433858048 base 186722182; Q11 full 568687514 base 24739092; Q12 full 13584651 base 1179995; Q13 full 27866 base 8053.
 
Independent reverse-order DFS with actual mass and bound 169*remaining order, not author reduced-mass recursion: Q13 111728 visits, 27866 full multisets, 27866 exact six-residue keys, zero collisions, all 2332 mass histogram entries match. Thus Q26 exclusion independently computed in the local model; Q22..25 source joins have author-executed zero matches, reviewed coverage and arithmetic, not fully rerun. Q24 equal split raw q24_output.txt @bb5197e826765cb0b6375a0d25d69e0b82cb474f blob b6f8a74d72e2fa6059b4750a3f7c09cd662b380c: 13584651 distinct keys, zero collision groups. Q22 author quotient pairs 286957675, 31767347, 1378496, zero budget/full hits; Q23 author quotient pairs 18928801,152637, zero budget/full hits. No claim that huge full Cartesian products were explicitly enumerated.
 
## Reproduction (JS, actual executed recurrence and DFS)
```js
const C=2331,mods=[13,169,2197,28561,371293,4826809];
function dp(peel){const a=Array.from({length:14},()=>Array(C+1).fill(0n));a[0][0]=1n;for(let b=peel?4:1;b<=179;b++){if(b%13===0)continue;const q=Math.floor(b/13),w=13*b-1;for(let j=q;j<=13;j++)for(let m=w;m<=C;m++)a[j][m]+=a[j-q][m-w];}return a}
const full=dp(false),base=dp(true);
for(let q=9;q<=13;q++){let a=base[q].slice();for(const w of [12,25,38])for(let m=w;m<=C;m++)a[m]+=a[m-w];if(a.some((x,i)=>x!==full[q][i]))throw Error("convolution");console.log(q,String(full[q].reduce((x,y)=>x+y,0n)),String(base[q].reduce((x,y)=>x+y,0n)))}
function inv(a,m){let [r,s,t,u]=[m,a,0,1];while(s){const k=Math.floor(r/s);[r,s,t,u]=[s,r-k*s,u,t-k*u]}return (t%m+m)%m}
const atoms=[];for(let b=179;b>=1;b--)if(b%13){const q=Math.floor(b/13),w=13*b-1;atoms.push({b,q,w,s:mods.map((m,k)=>Number(BigInt(inv(b,m))**BigInt(k+1)%BigInt(m)))})}
const seen=new Set(),hist=Array(C+1).fill(0);let states=0,collisions=0,visits=0;
function dfs(i,q,m,s){visits++;if(q===0){const key=s.join(",");states++;hist[C-m]++;if(seen.has(key))collisions++;seen.add(key)}for(let j=i;j<atoms.length;j++){const a=atoms[j];if(a.q>q||a.w>m||169*(q-a.q)>m-a.w)continue;dfs(j,q-a.q,m-a.w,s.map((v,k)=>(v+a.s[k])%mods[k]))}}
dfs(0,13,C,[0,0,0,0,0,0]);if(hist.some((x,i)=>BigInt(x)!==full[13][i]))throw Error("hist");console.log({states,visits,distinct:seen.size,collisions});
```
 
## Frontier
Subject to author execution/certificate fidelity for Q22..25 and previous scoped Q0..13 evidence, positive p13 v1 Q is confined to 14..21 at this review strength. Q21..14 not globally audited by this unit; author Q18 partial work stays separate. Mother T6=2332 remains open, with lower-prime rational completion and other prime branches. No H0 assumption needed for this necessary p13 observer; no maximal prime restriction. No new decisive independent review of our own work, no new formal Task, no owner change.