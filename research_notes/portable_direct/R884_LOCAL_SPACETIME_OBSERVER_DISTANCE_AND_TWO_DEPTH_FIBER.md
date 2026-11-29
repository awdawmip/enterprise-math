# R884 — Local spacetime observer distance and sharp two-depth fibers

2026-11-29. AUTHOR_ANALYTIC_PROOF / EXACT_AUXILIARY_INTEGER_CHECKED / NOT_REVIEWED.
Independent informed portable coordinate research, no formal Task claim or physical dynamics. Own recovered session MCP-ec17f2f30fb8409f8e664eb29ae6c08c, Researcher EM-DIRECT-82A007, Activity RA-708BCC309CE076D8BB599B91; metadata recovery returned no runs and execution_authorized=false. Prior owner read r3-20261129-r883-running-read SUCCEEDED (RUNNING tasks empty, as_of 2026-11-29T04:19:08.715151Z). New original request r3-20261129-r884-running-read QUEUED/SOURCE_LOCK_BUSY at prepublication check; no shared ownership changes.

Sources: global canonical entry pair verified at 373939f71fe791c8c7ec48e63da2350713100a18, applicable global P000 V4/ACTIVE worldview/role rules read. Current portable and continuation protocols and research method verified at b578e60a67bea487fdd5d0e99081b91483e157e6. Scientific pin remains a72226e2430ffa4786321ac86e7f0c599d5f0389: p000_reality_foundation.json V5; definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md (especially sections 3,5,6,10-12); definitions/ENTERPRISE_JOINT_RELATION_OBSERVER_PRESERVATION_20260905.json; definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md. Read direct pinned constituents. Prior R883 at 7eaa1f8829ae60358177a53c7b19be1be58390b5:research_notes/portable_direct/R883_SIGNED_BRC_DEPTH_FIBER_AND_SAMPLING.md, verified full read; latest own Activity checkpoint. R882 static schedule and R881 signed-cut observer recovery are the preceding ideas, as cited in R883; no external novelty claim.

## 1. Exact local observation-code distance

Use the pure signed X6 coordinate graph, fixed known starting Cell, known registration of axis labels and exact primitive step count M (not physical elapsed time). Each step is +/- e_i. Endpoint candidate set B_M is precisely {z in Z^6: ||z||_1 <= M, sum z_i congruent to M mod 2}, by R883. A measurement occurrence on triple T of distinct axes reports Obs_T(x)=can3(x|T), subtracting its minimum. Schedule is a multiset of triples; separate occurrences are separate symbols. Let w_T be its multiplicity, d_i=sum_{T contains i}w_T and d=min_i d_i. Hamming distance counts the number of distinct measurement occurrences with unequal entire triple symbols, not three independent constituent errors.

**Theorem. For M=1 or M=2, the minimum Hamming distance of the endpoint observation map on B_M is exactly d.** Translation of the known starting Cell does not change the distance, because equality of two triple symbols is equivalent to constancy of their difference on that triple.

Proof: let x != y in B_M, e=x-y. Then ||e||_1<=2M<=4 and sum e_i is even. Partition the six axes by equal e_i. If every level group has size at least 3, either e is constant or it has exactly two groups of size 3. A nonzero constant has norm at least 6. In the latter case e takes distinct integer values a,b of multiplicity 3, with norm 3(|a|+|b|)<=4 and 3(a+b) even. Thus |a|+|b|<=1, but a+b even forces a=b=0, a contradiction. There is therefore a group of size 1 or 2. Every triple containing any fixed i in that group is nonconstant in e (a triple cannot lie in a group of size <=2). At least d_i>=d measurement symbols differ. For upper bound pick i minimizing d_i and use x=+e_i and y=-e_i at M=1; for M=2 prepend the same one-step word to both. Their difference is 2e_i and exactly d_i symbols differ. This proves equality, including d=0 (noninjective).

Equivalent cut form: minimum over singleton cuts and 2:4 cuts of the total crossing multiplicity; the latter cannot lower the minimum since any triple meeting a two-element set crosses it and includes the incident triples of either member. More generally every endpoint pair disagreement mask contains a singleton cut mask for M<=2. The computation below checks the slightly weaker singleton-or-pair mask containment and realizes all such cut masks, sufficient to independently verify the distance formula for all nonnegative schedules.

For arbitrary t corrupted occurrences and s known erased occurrences (nonnegative integers), universal unique endpoint decoding is possible exactly when d>2t+s (unless only a single candidate, as at M=0). Sufficiency by Hamming triangle inequality on the non-erased positions. Necessity choose two endpoints with d disagreements; erase min(s,d) of them and split remaining <=2t positions between two competing symbols. Repeated measurement counts refer to arbitrary individual occurrence errors, not a guaranteed independent physical noise model. Decode by direct comparison of candidate endpoints: 12 at M=1 and 73 at M=2, with at most the schedule length in symbol comparisons for each. This does not require the unrestricted L1 optimization of R881, and retains occurrence identities.

## 2. Sharp two-observer dynamic schedule and temporal lower bound

If there are m measurement occurrences, sum_i d_i=3m, hence d<=floor(m/2). For m=2k or 2k+1 choose k copies each of two complementary triples A,B and, if odd, one extra arbitrary triple. Then d>=k and the bound is attained. Consequently the exact optimum is floor(m/2) for ALL m>=0 on M=1 or 2, including m=2. In contrast, the unrestricted static coordinate problem of R882 needed at least three triples even without errors. Here the finite primitive-step constraint supplies the missing information; neither a single raw triple nor the pair determines an arbitrary X6 relative coordinate.

For target distance d0>=1 the sharp minimum per sample is 2d0 occurrences. For arbitrary t,s at that sample choose d0=2t+s+1; the minimum is 4t+2s+2. For a fixed horizon of J sampled endpoints with gaps M_j in {1,2}, known initial Cell, only relative triple occurrences at each sample, define d_j=min_i d_{j,i}. The minimum Hamming distance of the entire sampled ENDPOINT HISTORY code is exactly min_j d_j. For the lower bound, at the first differing sampled endpoint the two preceding full endpoints coincide; apply section 1 to that interval, and later observations can only increase total disagreement. For the upper bound at any sample j and axis i, take identical preceding paths, a common M_j-1 prefix then opposite last steps +/- e_i. At j+1 if present, use the opposite first steps to meet again then a common M_{j+1}-1 suffix. Thus all sample endpoints except j agree, and distance equals d_{j,i}. Endpoints at the final time use the same construction without rejoining. The result uses all signed coordinate words, not a constrained physical update law. For uniform adversarial budget across the full observed history, the exact minimum fixed, nonadaptive schedule size is 2J(2t+s+1). This follows separately at each time from the degree bound and is attained by complementary repeated triples at every time; a direct joint decoder can minimize Hamming cost by dynamic programming on reachable sampled endpoints and predecessor transitions. For fixed J this graph is finite; at total primitive count L the number of possible states is bounded by (2L+1)^6, and each gap has at most 73 possible endpoint increments. Cost is polynomial in L and occurrence count (not log L), with ordinary integer comparisons. Retain ties or report ambiguity rather than guessing. The theorem concerns sampled endpoints, not ordered words within a two-step interval.

If any gap M>=3 is allowed, no amount of relative triple observation alone guarantees recovery of all full sampled endpoints: use common prefix length M-3, then complementary three positive steps versus three negative steps on the other axes. The endpoints differ by the full diagonal 1, invisible to all 20 relative observers. Continue both paths with identical subsequent steps so all future relative observations also agree. Extra absolute or depth information, or stronger path restrictions, is necessary for a uniform guarantee in this model.

Only the coordinate-observer maps are used here. The complementary triples are not asserted to be a pair of existing FCC/K4 STAR carrier realizations (two distinct K4 stars share an edge axis). For the four fixed STARs, the local distance is still min degree, equal to the sum of the two smallest usage counts, as each native axis is an edge incident to two of the four stars. The optimal fixed-STAR formula of R882 thus remains valid for the local model as well.

## 3. Sharp two-depth fibers for arbitrary gap

Consider only two complementary triples A,B, now arbitrary exact M>=0. Read the relative DISPLACEMENT triples r_A,r_B from the known initial Cell by subtracting initial relative readings and canonicalizing each block, and write the full endpoint displacement as z=(r_A+a*1_3,r_B+b*1_3). Set r=(r_A,r_B), P=(M-sum r_i) mod 2 in {0,1}. Exact two-depth fiber is
 F_M(r)={(a,b) in Z^2 : sum_{i in A}|r_i+a|+sum_{i in B}|r_i+b|<=M, a+b congruent to P mod 2}.
This follows directly from R883 reachability; M=0 is covered.

Define integer coordinates p=(a+b-P)/2, q=(a-b-P)/2; inverse a=p+q+P, b=p-q. For two feasible pairs, triangle inequality gives 3(|delta a|+|delta b|)<=2M. The exact identity |delta a|+|delta b|=2 max(|delta p|,|delta q|) gives both coordinate widths <=D=floor(M/3). Therefore
  |F_M(r)| <= (D+1)^2.
This is SHARP for every M. Write M=3D+j (j=0,1,2), choose r=0 for j even and r=(0,0,1,0,0,0) for j odd. All pairs with |a|+|b|<=D and a+b congruent to D mod 2 are feasible: their norm after the possible added unit is <=3D+(j mod2)<=M and parity holds. In coordinates (a+b)/2,(a-b)/2 these pairs form the square [-D/2,D/2]^2 on the integer or half-integer lattice of spacing one according to parity D. There are exactly (D+1)^2 points. This proves equality of the worst-case fiber size and identifies a maximal witness. For M=3 and both r blocks zero, the four possible endpoints correspond to (a,b)=(1,0),(-1,0),(0,1),(0,-1). A single bit cannot distinguish them.

The optimal additional alphabet for endpoint repair from the two readings and M is exactly (D+1)^2 by pigeonhole and the injective message (p mod(D+1),q mod(D+1)). For fixed r,P the coordinate widths bound prevents any two feasible pairs from colliding. Worst-case fixed-length binary cost is ceil(log2((D+1)^2)). A direct decoder enumerates a,b in [-M,M], which suffices because each min-zero block has a zero coordinate, tests norm/parity and retains the unique pair matching the message. Cost O(M^2) tests, arithmetic on input-size integers. At M=3 the two bits can equivalently be a mod2 and (a+b-P)/2 mod2; these are an invertible linear re-expression of p,q modulo2 with known P. The single global reverse-count parity from R883 does not separate the four zero-block endpoints (e.g. positive displacement on either block gives the same reverse count). Recovering both block depths is distinct from recovering the single global depth after a fully connected relative observation. The two-depth construction generalizes the R883 single-depth information bound without deleting the inter-block relation.

For ordered coordinate-word counting one may attach the exact R883 N_M(z) to each feasible (a,b) and retain a bivariate Laurent polynomial. Under independently concatenable intervals with known relative displacement blocks, products count paths by aggregate two block shifts, with separate variables needed for intermediate shifts and path/branch provenance retained for observers not factoring through endpoint and aggregate multiplicity. This scope does not promote relative readout, compressed counts, or coordinate-step counts into full decorated packet identity, TRIADIC_CLOSURE_E, physical time or native physical BRC execution.

## 4. Exact author computation

Executed deterministic integer JavaScript twice (the second execution produces the evidence below). Enumerated all reachable endpoint sets at M=0..8 by independent coordinate-step recurrence; grouped by two complementary block observations. Checked exact maximal fiber, coordinate widths, modular injectivity; compared every unordered endpoint pair at M=1,2 to singleton/pair cut masks, checked each cut realized. Enumerated all 2^20 distinct triple schedules, using popcount on exact cut masks. All schedules' minimum over singleton/pair cuts (equal to local distance by section 1) checked against floor(m/2); optimum attained for each m=0..20. Sharp witness construction separately checked at every M=0..200. No floating approximation (all operations on exact integers within safe range; no large path multiplicities computed). Analytic proofs cover unbounded M and repeated schedules. Computation does not test a native physical trajectory or general unknown registration.

Actual output:
```json
{
  "rows": [
    {
      "M": 0,
      "endpoints": 1,
      "fibers": 1,
      "maxFiber": 1
    },
    {
      "M": 1,
      "endpoints": 12,
      "fibers": 12,
      "maxFiber": 1
    },
    {
      "M": 2,
      "endpoints": 73,
      "fibers": 73,
      "maxFiber": 1
    },
    {
      "M": 3,
      "endpoints": 304,
      "fibers": 253,
      "maxFiber": 4
    },
    {
      "M": 4,
      "endpoints": 985,
      "fibers": 661,
      "maxFiber": 4
    },
    {
      "M": 5,
      "endpoints": 2668,
      "fibers": 1441,
      "maxFiber": 4
    },
    {
      "M": 6,
      "endpoints": 6321,
      "fibers": 2773,
      "maxFiber": 9
    },
    {
      "M": 7,
      "endpoints": 13504,
      "fibers": 4873,
      "maxFiber": 9
    },
    {
      "M": 8,
      "endpoints": 26577,
      "fibers": 7993,
      "maxFiber": 9
    }
  ],
  "masksByM": [
    {
      "M": 1,
      "pairs": 66,
      "distinctMasks": 21
    },
    {
      "M": 2,
      "pairs": 2628,
      "distinctMasks": 42
    }
  ],
  "pairChecks": 2694,
  "fiberChecks": 18080,
  "endpointChecks": 50445,
  "scheduleChecks": 1048576,
  "optimum": [
    0,
    0,
    1,
    1,
    2,
    2,
    3,
    3,
    4,
    4,
    5,
    5,
    6,
    6,
    7,
    7,
    8,
    8,
    9,
    9,
    10
  ],
  "numOptimal": [
    1,
    20,
    10,
    480,
    75,
    3792,
    330,
    13980,
    780,
    26280,
    1044,
    26280,
    780,
    13980,
    330,
    3792,
    75,
    480,
    10,
    20,
    1
  ],
  "sharpChecks": 201,
  "assertionFailures": 0
}
```

Standalone reproducible Node JavaScript:
```javascript
function verify(){
 const n=6, zero=Array(n).fill(0), key=x=>x.join(","), can=x=>x.map(v=>v-Math.min(...x));
 const steps=[];for(let i=0;i<n;i++)for(let s of [-1,1]){let x=zero.slice();x[i]=s;steps.push(x)}
 const add=(a,b)=>a.map((x,i)=>x+b[i]);
 const tri=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)tri.push([i,j,k]);
 const cutMask=U=>tri.reduce((mask,T,j)=>{let k=T.filter(i=>(U>>i)&1).length;return mask|((k>0&&k<3)?1<<j:0)},0);
 const cuts=[];for(let i=0;i<6;i++){cuts.push(cutMask(1<<i));for(let j=i+1;j<6;j++)cuts.push(cutMask((1<<i)|(1<<j)))}
 const diffMask=(x,y)=>tri.reduce((mask,T,j)=>{let d=T.map(i=>x[i]-y[i]);return mask|((Math.min(...d)!==Math.max(...d))?1<<j:0)},0);
 const assert=(b)=>{if(!b)throw Error("assertion failed")};
 let dp=new Map([[key(zero),zero]]),rows=[],pairChecks=0,fiberChecks=0,endpointChecks=0;
 const masksByM=[];
 for(let M=0;M<=8;M++){
  let D=Math.floor(M/3),fib=new Map();
  for(let z of dp.values()){
   let a=Math.min(...z.slice(0,3)),b=Math.min(...z.slice(3)),r=can(z.slice(0,3)).concat(can(z.slice(3))),P=((M-r.reduce((x,y)=>x+y,0))%2+2)%2;
   let p=(a+b-P)/2,q=(a-b-P)/2;
   assert(Number.isInteger(p)&&Number.isInteger(q));
   let k=key(r);if(!fib.has(k))fib.set(k,[]);
   fib.get(k).push([p,q]);endpointChecks++;
  }
  let max=0;
  for(let group of fib.values()){
   max=Math.max(max,group.length);
   let p=group.map(x=>x[0]),q=group.map(x=>x[1]);
   assert(Math.max(...p)-Math.min(...p)<=D&&Math.max(...q)-Math.min(...q)<=D);
   let mod=x=>((x%(D+1))+(D+1))%(D+1);
   assert(new Set(group.map(([p,q])=>key([mod(p),mod(q)]))).size===group.length);fiberChecks++;
  }
  assert(max===(D+1)**2);
  if(M===1||M===2){
   let Z=[...dp.values()],masks=new Set();
   for(let i=0;i<Z.length;i++)for(let j=i+1;j<Z.length;j++){
    let mask=diffMask(Z[i],Z[j]);masks.add(mask);pairChecks++;
    assert(cuts.some(c=>(mask&c)===c));
   }
   for(let c of cuts)assert(masks.has(c));
   masksByM.push({M,pairs:Z.length*(Z.length-1)/2,distinctMasks:masks.size});
  }
  rows.push({M,endpoints:dp.size,fibers:fib.size,maxFiber:max});
  if(M<8){let next=new Map();for(let z of dp.values())for(let s of steps){let v=add(z,s);next.set(key(v),v)}dp=next}
 }
 const pop=new Uint8Array(1<<20);for(let i=1;i<pop.length;i++)pop[i]=pop[i>>1]+(i&1);
 let optimum=Array(21).fill(-1),numOptimal=Array(21).fill(0),scheduleChecks=0;
 for(let m=0;m<pop.length;m++){
  let d=20;for(let c of cuts)d=Math.min(d,pop[m&c]);
  let k=pop[m];assert(d<=Math.floor(k/2));
  if(d>optimum[k]){optimum[k]=d;numOptimal[k]=1}else if(d===optimum[k])numOptimal[k]++;
  scheduleChecks++;
 }
 for(let k=0;k<=20;k++)assert(optimum[k]===Math.floor(k/2));
 let sharpChecks=0;
 for(let M=0;M<=200;M++){
  let D=Math.floor(M/3),j=M%3,r=[0,0,j%2,0,0,0];
  let P=((M-r.reduce((a,b)=>a+b,0))%2+2)%2,count=0;
  for(let a=-D;a<=D;a++)for(let b=-D;b<=D;b++)if(Math.abs(a)+Math.abs(b)<=D&&((a+b-P)%2===0)){
    let z=r.map((x,i)=>x+(i<3?a:b));assert(z.reduce((s,x)=>s+Math.abs(x),0)<=M);assert((M-z.reduce((s,x)=>s+x,0))%2===0);count++;
  }
  assert(count===(D+1)**2);sharpChecks++;
 }
 return {rows,masksByM,pairChecks,fiberChecks,endpointChecks,scheduleChecks,optimum,numOptimal,sharpChecks,assertionFailures:0};
}
console.log(JSON.stringify(verify(),null,2));
```

## 5. Next question

Determine whether the existing typed Port/BRC registration and path interfaces expose the required known chart registration and exact primitive step gap, rather than assuming this from timestamps. Investigate optimal adaptive/partial-axis registration with a fixed S6/S4 symmetry stabilizer and certified depth bits, and joint occurrence error models where repeated observations fail together. Preserve ordered words, path-dependent decorations and admissible native triads until an exact observer/future-operation certificate exists. No new Task or mathematical acceptance asserted.
