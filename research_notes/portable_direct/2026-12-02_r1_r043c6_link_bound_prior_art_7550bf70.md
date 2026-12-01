# R043C6: root-link exposure bound and scoped prior-art audit

Date: 2026-12-02 (Asia/Shanghai). Author: EM-DIRECT-0C386E; TASK_RESEARCH, independent PORTABLE; no CLAIM or formal Result asserted. Mother OBJ-R043-G0-STATIONARY-FUTURE-SUFFICIENCY-CLOSURE. Review NOT_REVIEWED. Scope: frozen FCC/HCP 12-contact mathematical graph model, not a new native P000 result.

## Immutable inputs

Source 0c3e4f3a4e83ee3ae5b3065aa7e0b71cacdcc4eb:
- research_tasks/R043C6_ROOTED_SUCCESSOR_EXTERNAL_PRIOR_ART_DUPLICATION_AUDIT_20260828.md (blob b81e6d0541795cefbdd9aa86dcee03fa2bea98af; publication TP2-F92C19B4A40963360BA6).
- research_returns/R043C6_SINGLE_COMPONENT_ROOTED_SUCCESSOR_EXTENSION_RIGIDITY_RETURN_20260827.md (blob 6a02cf96b209c7260eb1f79bb92d37a2e326d5a8), accepted predecessor RR-8D9FB5AF4B6388F62765; driver_reviews/R043C6_SINGLE_COMPONENT_ROOTED_SUCCESSOR_EXTENSION_RIGIDITY_DRIVER_REVIEW_20260828.md (blob ad80142c723baf2562e073cc4b73a0e88358f3bd).
- scripts/check_r043c6_rooted_successor.py (blob a84d3adc5d3f4f454f8f9d94090039273bcf5423, matches Result manifest). Neighbors used exactly as in that checker, independently reimplemented in JS below.

## New theorem: sharpened exposure bound and high-root-weight closure

Let C be a finite connected occupied set, Omega an unoccupied component, F the frontier in Omega, G its induced weighted graph with weight w(y)=|N(y) intersect C|, and x in F. Put I=N(x) intersect C, A=N(x) intersect F, Z=N(x) minus (C union F). All unoccupied neighbors of x are in Omega. Thus these partition its twelve neighbors and |I|=w(x), |A|=deg_G(x). The accepted C6 identity is |Z|=12-w(x)-deg_G(x); its earlier uniform bound was 11. C6 reconstructs the new graph from rooted G and J_x (all edges within Z and from Z to surviving F).

Let H be the graph induced on N(x) in the frozen ambient graph. H is 4-regular on 12 vertices: the code below generates the complete neighbor sets and verifies every degree at the FCC root and the two HCP layer parities; translations reduce all roots to these representatives. If z in Z were adjacent to an i in I, z would already have been in F (same Omega), contradiction. Therefore Z is a subset of V(H) minus the union of the closed H-neighborhoods of I. Since I is nonempty, one i excludes 5 vertices, proving |Z|<=7 for every admissible C, x. Sharp: take C={i} for a neighbor i of x. Precisely the 7 neighbors of x outside the closed link neighborhood of i are not occupied and not in F. Hence the old 11 bound improves to the exact uniform maximum 7.

For any z in Z, none of its four H-neighbors is in I. At most 7 other shell vertices can be in I, so w(x)>=8 implies Z is empty. In that case rooted G alone determines the successor exactly: delete x, increment old weights on A by one, and retain all surviving edges. This is a one-step theorem on the declared high-weight root class, not a general all-horizon result. For weight seven, the exact finite upper bound below is one new vertex.

Every z has four H-neighbors, all in A or Z. Thus e_H(Z,A)+2e_H(Z)=4|Z|. Each z has 12 ambient neighbors: x, four in the shell, seven beyond it. Consequently at most 7|Z| new edges connect Z to old frontier outside the shell. Given the embedding/matching identities of local old frontier vertices, all of J_x is determined by occupancy in the ambient graph ball B_3(x): candidate neighbors y of z lie in B_2; deciding whether unoccupied y has an occupied neighbor uses B_3; the unoccupied path x-z-y proves component membership. This does not recover the matching of old frontier labels from abstract G alone.

## Exact finite enumeration

Enumerate every nonempty I mask, and every Z subset of the complement of the union of its closed neighborhoods. This is a necessary local relaxation, not a census of globally realizable connected C. A is the complement of I union Z. FCC and HCP parity representatives are separately checked; all 36 link degrees equal four. There are 12,285 I masks and 25,881 (I,Z) patterns including the all-occupied-shell relaxation. All satisfy the incidence identity. For each w=1,...,12 the maxima are upper bounds on actual exposure; only w=1 sharpness is proved here. At w=8,...,12 they are zero. The counts are not counts of actual embedded states, and no global C7 uniqueness claim follows.

Reproduction (plain ECMAScript; function body, returns JSON):
~~~js
const dirs=[];for(let k=0;k<3;k++)for(let a of [-1,1])for(let b of [-1,1]){let v=[0,0,0],j=[0,1,2].filter(x=>x!==k);v[j[0]]=a;v[j[1]]=b;dirs.push(v)}
const tri=[[1,0],[-1,0],[0,1],[0,-1],[1,-1],[-1,1]];
const fcc=p=>dirs.map(d=>p.map((x,i)=>x+d[i]));
const hcp=([i,j,k])=>[...tri.map(([a,b])=>[i+a,j+b,k]),...[-1,1].flatMap(d=>(k%2===0?[[0,0],[-1,0],[0,-1]]:[[0,0],[1,0],[0,1]]).map(([a,b])=>[i+a,j+b,k+d]))];
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const rows=[];
for(let [name,fn,root] of [["FCC",fcc,[0,0,0]],["HCP-even",hcp,[0,0,0]],["HCP-odd",hcp,[0,0,1]]]){
 const shell=fn(root),keys=shell.map(p=>p.join(",")),ad=shell.map(p=>fn(p).reduce((m,q)=>{let i=keys.indexOf(q.join(","));return i<0?m:m|(1<<i)},0));
 if(ad.some(x=>pop(x)!==4))throw Error("degree");
 let max=Array(13).fill(-1),counts=Array(13).fill(0),byw=Array.from({length:13},()=>Array(13).fill(0)),minDom=Array(13).fill(12),pairs=0;
 for(let I=1;I<4096;I++){let N=I;for(let j=0;j<12;j++)if(I>>j&1)N|=ad[j];let M=4095^N,w=pop(I),z=pop(M);max[w]=Math.max(max[w],z);minDom[w]=Math.min(minDom[w],pop(N));counts[w]+=2**z;pairs+=2**z;
 for(let Z=M;;Z=(Z-1)&M){byw[w][pop(Z)]++;const A=4095^(I|Z);let cross=0,twice=0;for(let j=0;j<12;j++)if(Z>>j&1){cross+=pop(ad[j]&A);twice+=pop(ad[j]&Z)}if(cross+twice!==4*pop(Z))throw Error("incidence");if(!Z)break}}
 rows.push({name,ad,max:max.slice(1),counts:counts.slice(1),pairs,byw:byw.slice(1),minDom:minDom.slice(1)});
}
return rows;
~~~

Exact output:
~~~json
[{"name":"FCC","ad":[1360,1440,2640,2720,773,778,3077,3082,51,60,195,204],"max":[7,5,4,4,2,1,1,0,0,0,0,0],"counts":[1536,1176,1104,1077,1068,1008,804,495,220,66,12,1],"pairs":8567,"byw":[[12,84,252,420,420,252,84,12,0,0,0,0,0],[66,252,390,312,132,24,0,0,0,0,0,0,0],[220,420,312,128,24,0,0,0,0,0,0,0,0],[495,420,132,24,6,0,0,0,0,0,0,0,0],[792,252,24,0,0,0,0,0,0,0,0,0,0],[924,84,0,0,0,0,0,0,0,0,0,0,0],[792,12,0,0,0,0,0,0,0,0,0,0,0],[495,0,0,0,0,0,0,0,0,0,0,0,0],[220,0,0,0,0,0,0,0,0,0,0,0,0],[66,0,0,0,0,0,0,0,0,0,0,0,0],[12,0,0,0,0,0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0,0,0,0,0,0]],"minDom":[5,7,8,8,10,11,11,12,12,12,12,12]},{"name":"HCP-even","ad":[596,1192,609,2322,2313,1158,389,354,216,3077,2594,1560],"max":[7,6,4,3,2,2,1,0,0,0,0,0],"counts":[1536,1236,1110,1086,1080,1011,804,495,220,66,12,1],"pairs":8657,"byw":[[12,84,252,420,420,252,84,12,0,0,0,0,0],[66,252,396,330,153,36,3,0,0,0,0,0,0],[220,420,330,122,18,0,0,0,0,0,0,0,0],[495,420,153,18,0,0,0,0,0,0,0,0,0],[792,252,36,0,0,0,0,0,0,0,0,0,0],[924,84,3,0,0,0,0,0,0,0,0,0,0],[792,12,0,0,0,0,0,0,0,0,0,0,0],[495,0,0,0,0,0,0,0,0,0,0,0,0],[220,0,0,0,0,0,0,0,0,0,0,0,0],[66,0,0,0,0,0,0,0,0,0,0,0,0],[12,0,0,0,0,0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0,0,0,0,0,0]],"minDom":[5,6,8,9,10,10,11,12,12,12,12,12]},{"name":"HCP-odd","ad":[1172,616,2337,594,1161,2310,394,337,228,3082,2577,1572],"max":[7,6,4,3,2,2,1,0,0,0,0,0],"counts":[1536,1236,1110,1086,1080,1011,804,495,220,66,12,1],"pairs":8657,"byw":[[12,84,252,420,420,252,84,12,0,0,0,0,0],[66,252,396,330,153,36,3,0,0,0,0,0,0],[220,420,330,122,18,0,0,0,0,0,0,0,0],[495,420,153,18,0,0,0,0,0,0,0,0,0],[792,252,36,0,0,0,0,0,0,0,0,0,0],[924,84,3,0,0,0,0,0,0,0,0,0,0],[792,12,0,0,0,0,0,0,0,0,0,0,0],[495,0,0,0,0,0,0,0,0,0,0,0,0],[220,0,0,0,0,0,0,0,0,0,0,0,0],[66,0,0,0,0,0,0,0,0,0,0,0,0],[12,0,0,0,0,0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0,0,0,0,0,0]],"minDom":[5,6,8,9,10,10,11,12,12,12,12,12]}]
~~~

## External prior-art: bounded audit (2026-12-02)

Search strings included: FCC HCP kissing configuration contact graph cuboctahedron triangular orthobicupola four common neighbors; Arrighi Dowek causal graph dynamics local rule union graph dynamics theorem local graphs arxiv; graph transformation double pushout gluing condition dangling condition graph rewriting theorem graph replacement; rooted graph reconstruction local neighborhood extension graph isomorphism lattice close packed FCC HCP graph rigidity local recognition theorem; Ehrig Habel Padberg Prange double pushout graph transformation revisited pdf gluing condition 2001; Benjamini Ellis local lattice graph rigidity; graph rewriting double pushout uniqueness pushout complement injective match graph transformation theorem pdf; Habel Muller Plump 2001 gluing condition Lemma. This is a finite targeted literature audit, not exhaustive novelty clearance.

Habel, Müller, Plump, Double-pushout graph transformation revisited (2001), DOI 10.1017/S0960129501003425, section 2 pp.639–640 and appendix A.3/A.5: https://doi.org/10.1017/S0960129501003425 . The graph gluing part of C6 is an instance of standard double-pushout rewriting with a specified rule and injective match. To map it, choose discrete interface K of A together with old endpoints of J_x; L=K+x with all incident root edges x-A; R=K+Z with all J_x edges. The dangling condition holds because all edges incident to the deleted x are in L; D=G-x. Gluing R along K produces exactly C6 unweighted successor. Weight increments on A and weight one on Z are deterministic separate relabeling operations. This comparison is limited to the graph assembly given J_x. The rule R depends on the missing profile: the general uniqueness for a fixed rule/match does not recover it or show all realizable completions equivalent. Thus not a duplicate of the full C6/C7 problem.

Benjamini and Ellis, On the structure of graphs which are locally indistinguishable from a lattice (2016), theorem 4 and claim 2: https://arxiv.org/abs/1409.7587 ; DOI 10.1017/fms.2016.30. The theorem assumes a connected graph weakly 3-locally the square lattice of dimension at least 3 and yields a normal lattice covering; the proof uses local opposite-pair consistency. This is a partial methodological analogue only. C6 observes an induced weighted frontier, not a graph with those complete local lattice neighborhoods; neither frozen FCC/HCP nor C7 meets the theorem's stated hypotheses.

Arrighi and Dowek, Causal graph dynamics (2012 preprint), https://arxiv.org/abs/1202.1098 : abstract-level comparison only, labeled evolving graphs and bounded local information; no exact C6 match established. Periodic arrangements of closely packed spheres (2024), https://doi.org/10.1007/s40828-024-00199-8 : search result describes 12 neighbors and cubic/twisted cuboctahedral contact configurations with 24 edges. Full text not verified; the proof here uses the frozen coordinate checker instead. No claim of novel graph rewriting or comprehensive literature priority.

## Continuation

C7 remains open. Next discriminate compatible shell masks using rooted neighbor subgraph isomorphism and weights from G, then explicit near-shell occupancy/old-frontier matching and realizability in frozen FCC/HCP; seek a genuine pair with same rooted G and inequivalent successor, or a theorem eliminating them. The new local bound limits J to seven new vertices and supplies exact weight-indexed filters and high-weight closure. Do not repeat the accepted C6 reconstruction or finite star census. Formal Task/Result, independent review and comprehensive novelty audit are not asserted.
