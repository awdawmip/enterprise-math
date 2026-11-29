# R891 — Common-anchor capacity equals universal joint residual alphabet; exact robust side-channel reduction

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Own recovered session MCP-ec17f2f30fb8409f8e664eb29ae6c08c; EM-DIRECT-82A007 / TASK_RESEARCH, RA-708BCC309CE076D8BB599B91. Recovery returned own registration SUCCEEDED, no runs, execution_authorized=false. Independent informed portable continuation, no shared Task mutation. R890 owner request r3-20261129-r890-running-read SUCCEEDED with RUNNING filter empty as of 2026-11-29T11:21:27.259317Z. R891 current read r3-20261129-r891-running-read QUEUED / READY_FOR_NATIVE on last observation before this publication; same request retained.

Sources: global canonical snapshot 792d662c7a106aad22807eaf2fe7248c21804bad (entry pair, global P000 V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, ACTIVE worldview, informed research and Activity/journal policies). Current EM control source 17527e5ef511eb9db6f0d684c2f6cc84d7e89152 (continuation, portable, residual-first and research method). Scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5, definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md, definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md, definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json. Frozen generated definitions/EM_FOUNDATION_STARTUP.json returned 404; constituent sources read, no science repin. Exact predecessor 9bbbdfea3183f7cacb31ee6daf92f47e2c766f24:research_notes/portable_direct/R890_MIXED_STAR_OPTIMAL_JOINT_RESIDUAL_ALPHABET.md (blob 6c8527d79665a597b645001038ee77df6d1b5475). Also 00ca8fed26f396f45a8fe9b87f14db60c2b65bc4:research_notes/portable_direct/R889_K4_MIXED_FRAME_CONGRUENCE_AND_SHARP_MODULAR_DEPTH.md. Reuse R883 signed N-BRC reachability, R889 exact two-line decoder, R890 optimal universal coloring. No typed native dynamics or physical side-channel availability established.

## 1. New theorem: initial-anchor knowledge cannot improve the worst-case alphabet

Edge order AB,AC,AD,BC,BD,CD. R(y) retains A,B ordered relative triples and C,D independently unordered sign-preserving relative triples, with STAR identity known. Exact signed-coordinate M-step reachability from x is B_M(x)={y: ||y-x||_1<=M and sum(y-x)=M mod 2}. Denote the largest actual report fiber in a single ball by
 A(M)=max_{x,r}|{y in B_M(x): R(y)=r}|.
In contrast to R890's universal conflict-graph clique, the witnesses below use ONE common anchor for the ENTIRE fiber.

Theorem: A(M)=C(M) for every nonnegative integer M, where D=floor(M/3),
 L=0 if M<3; L=floor((2M-6)/6)+floor((2M-6)/4)+1 if 3<=M<15; L=2D+1 if M>=15,
 C(M)=max(D+1,min(2(D+1),L+1)).
In particular for M>=15, A(M)=2(floor(M/3)+1). Even an encoder that knows x cannot reduce the worst-case number of side-channel symbols (or fixed binary bits) below R890's anchor-independent optimum. Instance-specific variable-length coding remains a different objective.

Proof, upper bound: R890 supplies a proper C(M)-coloring for every report/parity fiber, distinguishing any pair that can share an exact-step anchor. All points of a single actual fiber are pairwise adjacent, so A(M)<=C(M). Equivalently, its two line intervals each have at most D+1 points, and the two-line clique bound of R890 applies. The new content is a common-anchor lower bound, not another derivation of the old pairwise-anchor clique.

## 2. Explicit common-anchor witness and unbounded extension

Use z=(0,4,4,2,2,0). For h integer and l in {0,1}, define y_l(h)=z+h*1_6+6l*e_CD. All have the same R(y) and the same even total-sum parity: C,D see normalized sorted triples (0,2,4), A,B are unchanged by common translation. The R889 two-candidate result ensures there are no further same-parity lines for this report.

For integers 0<=j<=5 and b, choose anchor x=z+(1 repeated j times,0 repeated (5-j) times,b). The distance is
 f_l(h)=(5-j)|h|+j|h-1|+|h+6l-b|.
The parity requirement is j+b=M mod 2, independent of h,l. Each set I_l={h:f_l(h)<=M} is a finite consecutive integer interval or empty by convexity. The following finite seed table gives j,b and the two interval sizes n0,n1; all entries can be checked directly by the displayed absolute-value formula. Last column equals C(M).

M j b n0 n1 C
0 0 0 1 0 1
1 0 -1 1 0 1
2 0 -2 1 0 1
3 0 3 1 1 2
4 0 2 1 1 2
5 0 1 2 1 3
6 0 0 3 1 4
7 1 4 2 3 5
8 0 2 3 2 5
9 1 2 4 3 7
10 0 2 4 3 7
11 0 3 4 4 8
12 1 5 4 5 9
13 2 3 5 5 10
14 1 3 5 5 10
15 0 3 6 6 12
16 0 2 6 6 12
17 0 1 6 6 12
18 2 4 7 7 14
19 1 4 7 7 14
20 0 2 7 7 14

This proves the claim through M=20 inclusive. For M>=15 use any seed m=15+((M-15) mod 6). At the same anchor both nonempty intervals extend by at least one integer on each end when M is increased by 6: |f_l(h+1)-f_l(h)|<=6 and likewise for h-1, by six triangle inequalities. The exact-step parity stays unchanged. Thus four more endpoints are feasible at M+6. On this range C(M+6)=C(M)+4. Induction and the upper bound force equality for every M. The same six anchor witnesses serve unbounded arithmetic progressions. This is an explicit common-anchor construction, not inference from a Helly property of L1 balls or from pairwise intersections.

At M=14, j=1,b=3 gives x=(1,4,4,2,2,3). Both lines have five feasible h values, so the single exact-step ball contains ten distinct endpoints with identical mixed reports. At M=15, j=0,b=3 gives twelve. Therefore the earlier 10-symbol vs 15-symbol advantage over CD-only modular readout is not weakened by an anchor-aware comparator; further worst-case compression must alter the observation model or coding objective.

## 3. Exact robust side-channel theorem, with trusted STAR reports and anchor

Fix M, let q>=2 be an integer side-channel alphabet size and n the number of its symbols transmitted. Let t be arbitrary symbol substitutions and s known-position erasures, with t+s<=n. STAR tuple R, x and M are assumed exact; no claim about contaminated STAR reports. For C(M)>1, a deterministic encoder (even one knowing x) guarantees unique recovery against these errors iff
 A_q(n,2t+s+1) >= C(M),
where A_q(n,d) is the largest size of a q-ary length-n code with minimum Hamming distance >=d (zero if d>n and two words required). For C=1 no side channel is necessary.

Necessity: use the single-anchor fiber of size C from section 2. Its side-channel words must have pairwise distance >=2t+s+1. If two words differ in at most 2t+s positions, erase up to s of those, then split the remaining disagreements into two sets of size <=t; the same received word can arise from either endpoint. Additional erasures if required can be placed on agreements. Sufficiency: assign each R890 color to a distinct word of such a code, then unique bounded-distance decode the color, and apply the exact R889/R890 interval decoder. Thus anchor-dependent and independent worst-case robust capacities agree. This reduces the robust trusted-report side-channel problem exactly to ordinary code-size optimization, without asserting a closed form for general A_q.

Example M=14, q=2, one substitution or two erasures: C=10, distance>=3. The binary radius-one balls around codewords are disjoint, so 10(n+1)<=2^n is necessary, excluding n<=6 (for smaller n, pad to n=6). The binary length-seven parity-check code with the seven nonzero columns of F_2^3 has 16 words and distance >=3 (no weight-one or weight-two nonzero kernel vector). Select any ten words. Hence the exact minimum is seven transmitted bits for either one unknown substitution or two known erasures, versus four bits without corruption. This is a side-channel reliability theorem conditional on trusted STAR reports, not joint STAR-corruption recovery.

## 4. Verification and scope

Author-side exact integer JavaScript executed in the current turn: the finite seed construction and its extension checked for every M=0..200; independent signed-unit endpoint recurrence enumerated the complete ball for witness anchors M=0..8, grouped all endpoints by actual report, and compared maximal fiber to C(M); checked all pairwise distances of the explicit length-seven parity-check code. All numeric inputs in these checks are small exact integers. Unbounded result follows from section 2, not extrapolation of the finite test. Results:

```json
{
  "horizons": 201,
  "linePointChecks": 81606,
  "completeEndpointChecks": 50445,
  "completeFiberChecks": 31050,
  "codePairChecks": 120,
  "table": [
    [
      0,
      0,
      0,
      1,
      0,
      1
    ],
    [
      1,
      0,
      -1,
      1,
      0,
      1
    ],
    [
      2,
      0,
      -2,
      1,
      0,
      1
    ],
    [
      3,
      0,
      3,
      1,
      1,
      2
    ],
    [
      4,
      0,
      2,
      1,
      1,
      2
    ],
    [
      5,
      0,
      1,
      2,
      1,
      3
    ],
    [
      6,
      0,
      0,
      3,
      1,
      4
    ],
    [
      7,
      1,
      4,
      2,
      3,
      5
    ],
    [
      8,
      0,
      2,
      3,
      2,
      5
    ],
    [
      9,
      1,
      2,
      4,
      3,
      7
    ],
    [
      10,
      0,
      2,
      4,
      3,
      7
    ],
    [
      11,
      0,
      3,
      4,
      4,
      8
    ],
    [
      12,
      1,
      5,
      4,
      5,
      9
    ],
    [
      13,
      2,
      3,
      5,
      5,
      10
    ],
    [
      14,
      1,
      3,
      5,
      5,
      10
    ],
    [
      15,
      0,
      3,
      6,
      6,
      12
    ],
    [
      16,
      0,
      2,
      6,
      6,
      12
    ],
    [
      17,
      0,
      1,
      6,
      6,
      12
    ],
    [
      18,
      2,
      4,
      7,
      7,
      14
    ],
    [
      19,
      1,
      4,
      7,
      7,
      14
    ],
    [
      20,
      0,
      2,
      7,
      7,
      14
    ]
  ]
}
```

Reproduce:
```javascript
function verify(){
 const seed=[[0,0],[0,-1],[0,-2],[0,3],[0,2],[0,1],[0,0],[1,4],[0,2],[1,2],[0,2],[0,3],[1,5],[2,3],[1,3],[0,3],[0,2],[0,1],[2,4],[1,4],[0,2]];
 const C=M=>{const D=Math.floor(M/3),L=M<3?0:M<15?Math.floor((2*M-6)/6)+Math.floor((2*M-6)/4)+1:2*D+1;return Math.max(D+1,Math.min(2*(D+1),L+1))};
 const z=[0,4,4,2,2,0],point=(h,l)=>z.map((v,i)=>v+h+(i===5?6*l:0)), norm=(x,y)=>x.reduce((s,v,i)=>s+Math.abs(v-y[i]),0), sum=x=>x.reduce((s,v)=>s+v,0);
 const report=y=>{const u=a=>{a=a.sort((x,y)=>x-y);return a.map(v=>v-a[0])};return JSON.stringify([y.slice(0,5).map(v=>v-y[0]),u([y[1],y[3],y[5]]),u([y[2],y[4],y[5]])])};
 const key=report(z),assert=(p,s)=>{if(!p)throw Error(s)};
 let out={horizons:0,linePointChecks:0,completeEndpointChecks:0,completeFiberChecks:0,codePairChecks:0,table:[]};
 for(let M=0;M<=200;M++){
  const m=M<=20?M:15+(M-15)%6,[j,b]=seed[m],x=z.map((v,i)=>v+(i===5?b:i<j?1:0));
  assert((sum(x)-sum(z)-M)%2===0,"parity");
  let sizes=[0,0];
  for(let l=0;l<2;l++)for(let h=-M-1;h<=M+1;h++){
   let y=point(h,l);out.linePointChecks++;if(norm(x,y)<=M){assert(report(y)===key&&(sum(y)-sum(x)-M)%2===0,"witness");sizes[l]++}
  }
  assert(sizes[0]+sizes[1]===C(M),"capacity "+M);
  out.horizons++;if(M<=20)out.table.push([M,j,b,...sizes,C(M)]);
 }
 let reach=new Map([["0,0,0,0,0,0",[0,0,0,0,0,0]]]);
 for(let M=0;M<=8;M++){
  const [j,b]=seed[M],x=z.map((v,i)=>v+(i===5?b:i<j?1:0)),groups=new Map();
  for(const d of reach.values()){const y=x.map((v,i)=>v+d[i]),k=report(y);groups.set(k,(groups.get(k)||0)+1);out.completeEndpointChecks++}
  assert(groups.get(key)===C(M)&&Math.max(...groups.values())===C(M),"complete ball");
  out.completeFiberChecks+=groups.size;
  let next=new Map();for(const d of reach.values())for(let i=0;i<6;i++)for(const s of [-1,1]){const v=d.slice();v[i]+=s;next.set(v.join(","),v)}reach=next;
 }
 const code=[];for(let n=0;n<128;n++){let s=0;for(let i=0;i<7;i++)if(n>>i&1)s^=i+1;if(s===0)code.push(n)}
 assert(code.length===16,"Hamming size");
 for(let i=0;i<code.length;i++)for(let j=i+1;j<code.length;j++){let n=code[i]^code[j],d=0;while(n){d+=n&1;n>>=1}assert(d>=3,"Hamming distance");out.codePairChecks++}
 assert(C(14)*7>64,"sphere bound");
 return out;
}
console.log(JSON.stringify(verify(),null,2));
```

## 5. Next

Study simultaneous corrupted STAR reports and side-channel symbols: derive the exact confusion graph with partially equal reports, not the same-report graph alone. Find attainable distance/overhead tradeoffs using R881/R887 observer distances and the common-anchor witnesses. In particular, whether the joint side-channel can protect against one wrong STAR without repeating all STARs is unresolved. Preserve original ordered N-BRC word, local-frame witnesses, branch multiplicity/weights and future-relevant decorations separately. Typed Port/BRC readout, TRIADIC_CLOSURE_E and physical time correspondence remain open.
