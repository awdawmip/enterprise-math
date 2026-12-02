# GEO6 — direct permutation-gauge orbit recheck of decorated-carrier evidence

2026-12-02. Mother OBJ-EXTERNAL-GEOMETRY-STRUCTURAL-TRANSFER-20260830. Informed PORTABLE author: ChatGPT; native Researcher-ID unconfirmed. Independent reproduction of an existing mathematical result for GEO6 evidence/type review, not an official Driver review, new successor mathematics, or selector promotion. Reserve 236a2a9efa6205d62da9c77b73f70fbbc0c9da8c and start b8241ff1d45ae31cf3e7e9491aad306656a51996 verified. Frozen GEO6 Gen3 taskbook d569f16b4ec12478e73305bb30bff979fc54b6a8:research_tasks/GEO6_OBJECTIVE_SEMANTIC_SELECTOR_SYNTHESIS_PUBLICATION_ENVELOPE_REPAIR_V3_20261011.md. Predecessor bd31b4ca872b135b5a82893864bc9f7e2dcbba68:research_notes/portable_direct/GEO6_Q29_DUAL_DIGEST_AND_TYPED_FINITE_RECHECK_20261201_e5d6a589.md and ad1f379061e82a96c21eef337b8145348c1e5f36:research_notes/portable_direct/GEO6_ONHOUR_EFFECTIVE_REVIEW_AUTHORITY_20261201.md. Do not redo Q29. P000 and ACTIVE worldview read; this is external finite group mathematics, not a native X6 or BRC operation.

## Scope and exact inputs

Read immutable cut 50b8420e03b8c281fe1238dde3182c6bee6ee0e2:
- research_result_records/RS-DECORATED-CARRIER-MINIMAL-AUGMENTATION-ATOM-TRANSPORT/RR-AA2C14AA62C19342EB97.json blob 945c619cd2d8959d3ae16d5d6446ceb326958c01
- research_returns/DECORATED_CARRIER_MINIMAL_AUGMENTATION_ATOM_TRANSPORT_RETURN_20260901.md blob 12a88ef6d9624082c0512a107f775d481d7e6ae8
- driver_reviews/DECORATED_CARRIER_MINIMAL_AUGMENTATION_ATOM_TRANSPORT_DRIVER_REVIEW_20260902.md blob 63aa6569f44b137b8f33e9bb73487208e3177c89
- research_execution_records/RS-DECORATED-CARRIER-MINIMAL-AUGMENTATION-ATOM-TRANSPORT/ER-DEB4D6566F79BCBC451B.json blob f35d69559cbc72784b6665e8a94816fdb78fed4b
- research_tasks/DECORATED_CARRIER_MINIMAL_AUGMENTATION_ATOM_TRANSPORT_20260831.md blob 3755ca131b4dc340daf89f7c3d47aa5ff8bff64f
- research_artifacts/GEO6_OBJECTIVE_SEMANTIC_SELECTOR_SYNTHESIS/selector_atlas.json blob d68ec32c4c19c98b706dbd82d86f12082a4f61b2.

Current DR-5AD5991225D69E8C1F56 read at main (blob 174129d35d07222b1b2209ad7c9cb2bcc621bf8a), raw ACCEPTED, archived terminal, binds the above RR and review Git blobs; RR and ER exact task/publication/claim/researcher agree. ER is historical CLAIM_INTENT, not current authority. Full effective Driver/dependency validation and recomputation of SHA256 are not claimed here. No other owner's task acquired. Prior author EM-DCTRMIN-7BC444 and Driver EM-DVR-P8H4Q2 retain attribution.

## Mathematical evidence: direct gauge quotient, not rank-matrix reuse

For free-rank beta the generators independently range over each fixed lower holonomy fibre. Construct the actual symmetric groups by all permutations and multiplication by composition; S4 acts on the three matchings of four atoms, inducing S3; its kernel is V4. C3 is the sign kernel of S3. For each lower tuple, enumerate the entire Cartesian product of inverse images (3^beta or 4^beta), then canonically represent each simultaneous kernel-conjugation orbit by its lexicographically smallest tuple. This is exact quotient enumeration: two lifts are equivalent iff they are in the same group orbit. Thus no matrix rank assumption or cohomology formula is used by the quotient counter. The reference formulas are checked against that independent count.

Why the reference formula holds: after choosing a fixed split, a lift of a free group F_beta to A semidirect H is specified by beta arbitrary kernel coordinates in A^beta. Kernel conjugation by t changes each coordinate by t-rho_i(t) (opposite sign convention gives the same image). The common fixed kernel is precisely the nullspace of this coboundary map. Hence the quotient has |A|^beta / (|A|/|A^rho|) points. For C3, the fixed subgroup has size 3 for trivial lower holonomy and size 1 otherwise, recovering d2=beta or beta-1. For V4, d3=2beta-2+dim(V4^rho), including beta=0 with fixed dimension 2. The remaining full S3 conjugation over a fixed sign tuple induces inversion on the C3 relative quotient; only 0 is self-inverse in characteristic 3, so the orbit count is (3^d2+1)/2. This last full quotient is NOT applied to the V4 case, as the frozen Driver review explicitly reserves inherited lower centralizer action.

Every homomorphic S3->S4 section occurs among 4^6 assignments, with identity constrained and all multiplication pairs tested. Four sections found, all in the same free V4 conjugation orbit. This confirms section choice is gauge rather than an independently observable nonzero structural class.

Executed direct enumeration result (all assertions passed):
```json
{
  "assertions": 3944,
  "sections": 4,
  "c3": [
    {
      "rank": 0,
      "lower": 1,
      "lifts": 1,
      "relativeClasses": 1,
      "fullClasses": 1
    },
    {
      "rank": 1,
      "lower": 2,
      "lifts": 6,
      "relativeClasses": 4,
      "fullClasses": 3
    },
    {
      "rank": 2,
      "lower": 4,
      "lifts": 36,
      "relativeClasses": 18,
      "fullClasses": 11
    },
    {
      "rank": 3,
      "lower": 8,
      "lifts": 216,
      "relativeClasses": 90,
      "fullClasses": 49
    },
    {
      "rank": 4,
      "lower": 16,
      "lifts": 1296,
      "relativeClasses": 486,
      "fullClasses": 251
    },
    {
      "rank": 5,
      "lower": 32,
      "lifts": 7776,
      "relativeClasses": 2754,
      "fullClasses": 1393
    },
    {
      "rank": 6,
      "lower": 64,
      "lifts": 46656,
      "relativeClasses": 16038,
      "fullClasses": 8051
    }
  ],
  "v4": [
    {
      "rank": 0,
      "lower": 1,
      "lifts": 1,
      "relativeClasses": 1,
      "byFixedDimension": {
        "2": 1
      }
    },
    {
      "rank": 1,
      "lower": 6,
      "lifts": 24,
      "relativeClasses": 12,
      "byFixedDimension": {
        "0": 2,
        "1": 3,
        "2": 1
      }
    },
    {
      "rank": 2,
      "lower": 36,
      "lifts": 576,
      "relativeClasses": 192,
      "byFixedDimension": {
        "0": 26,
        "1": 9,
        "2": 1
      }
    },
    {
      "rank": 3,
      "lower": 216,
      "lifts": 13824,
      "relativeClasses": 3840,
      "byFixedDimension": {
        "0": 194,
        "1": 21,
        "2": 1
      }
    },
    {
      "rank": 4,
      "lower": 1296,
      "lifts": 331776,
      "relativeClasses": 86016,
      "byFixedDimension": {
        "0": 1250,
        "1": 45,
        "2": 1
      }
    }
  ]
}
```
The C3 check covers every lower sign tuple through beta=6, V4 every S3 tuple through beta=4 (including empty tuple); previous Driver finite verification covered nonempty V4 tuples through beta=3 by a rank method. This is additional reproducibility and a larger bounded direct-orbit verification, not a new general theorem. Counts sum over fixed lower representatives; not a count of absolute lower-gauge orbits.

## GEO6 type disposition

Use zero-based indices in the frozen atlas: 2 ROTATION_CLOSURE_SELECTOR, 9 SELF_DUAL_IDENTIFICATION_SELECTOR, 11 REFINEMENT_TRANSPORT_SELECTOR. The accepted scope only concerns fixed-complex group extensions over a given lower holonomy. For beta=1 and trivial lower S3 holonomy, identity and any nonidentity double transposition lie in separate V4-conjugation classes; even all of S4 conjugation cannot identify identity with a nonidentity element. Therefore the lower holonomy does not force a nonzero atom lift, and the full-support physical refinement map or native cell-support identification is not supplied by these data. TYPE_MAP_REJECTED for 9 and 11 without additional typed maps, CONTEXT_ONLY for 2. This corroborates predecessor classification without creating a selector successor. Preserve 12 selectors, 66 pairs, 7 edges, 6 roots, historical atlas statuses and V17 authority obstruction. No new claim of operational acceptance, novelty or native dynamical law.

## Reproduction

Standalone JavaScript. The caller can evaluate verify() to reproduce the above JSON; there is no IO, random input, or arithmetic approximation of group products. Math.log2 is used only on fixed-group orders 1,2,4.

```js
function verify(){
 const perms=n=>{let a=[];function p(v,left){if(!left.length){a.push(v);return}for(const x of left)p([...v,x],left.filter(y=>y!==x))}p([],Array.from({length:n},(_,i)=>i));return a};
 const G=perms(4),H=perms(3),idx=(P,x)=>P.findIndex(y=>y.every((v,i)=>v===x[i])),mul=(P,a,b)=>idx(P,P[a].map((_,i)=>P[a][P[b][i]])),tab=P=>P.map((_,a)=>P.map((_,b)=>mul(P,a,b))),T=tab(G),U=tab(H),inv=T.map(row=>row.indexOf(0)),iv=U.map(row=>row.indexOf(0));
 const pairings=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]], key=p=>p.map(x=>x.slice().sort().join("")).sort().join("|"),keys=pairings.map(key);
 const quotient=G.map(g=>idx(H,pairings.map(p=>keys.indexOf(key(p.map(pair=>pair.map(x=>g[x]))))))),K=G.map((_,i)=>i).filter(i=>quotient[i]===0),fib=H.map((_,i)=>G.map((_,j)=>j).filter(j=>quotient[j]===i));
 let assertions=0;function ck(v,s){assertions++;if(!v)throw Error(s)}
 ck(K.length===4&&fib.every(f=>f.length===4),"quotient fibres");
 for(let i=0;i<24;i++)for(let j=0;j<24;j++)ck(quotient[T[i][j]]===U[quotient[i]][quotient[j]],"homomorphism");
 const tuples=(sets,fn,i=0,a=[])=>{if(i===sets.length){fn(a.slice());return}for(const x of sets[i]){a.push(x);tuples(sets,fn,i+1,a);a.pop()}};
 let sections=[];tuples(fib,s=>{if(s[0]!==0)return;for(let i=0;i<6;i++)for(let j=0;j<6;j++)if(T[s[i]][s[j]]!==s[U[i][j]])return;sections.push(s)});
 ck(sections.length===4,"section count");
 ck(new Set(K.map(k=>sections[0].map(g=>T[T[k][g]][inv[k]]).join(","))).size===4,"section orbit");
 ck(K.every(k=>sections.some(s=>s.every((g,i)=>g===T[T[k][sections[0][i]]][inv[k]]))),"conjugacy");
 const sign=H.map(p=>p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2),A=H.map((_,i)=>i).filter(i=>sign[i]===0),f2=[A,H.map((_,i)=>i).filter(i=>sign[i]===1)];
 function orbitCount(fibres,group,table,inverses){let reps=new Set(),lifts=0;tuples(fibres,a=>{lifts++;let least=null;for(let k of group){let b=a.map(g=>table[table[k][g]][inverses[k]]).join(",");if(least===null||b<least)least=b}reps.add(least)});return {lifts,count:reps.size}}
 let c3=[],v4=[];
 for(let n=0;n<=6;n++){let row={rank:n,lower:0,lifts:0,relativeClasses:0,fullClasses:0};tuples(Array.from({length:n},()=>[0,1]),h=>{let f=h.map(x=>f2[x]),r=orbitCount(f,A,U,iv),a=orbitCount(f,[0,1,2,3,4,5],U,iv),d=n-(h.some(Boolean)?1:0);ck(r.count===3**d,"C3 relative classes");ck(a.count===(3**d+1)/2,"C3 full classes");row.lower++;row.lifts+=r.lifts;row.relativeClasses+=r.count;row.fullClasses+=a.count});c3.push(row)}
 for(let n=0;n<=4;n++){let row={rank:n,lower:0,lifts:0,relativeClasses:0,byFixedDimension:{}};tuples(Array.from({length:n},()=>[0,1,2,3,4,5]),rho=>{let f=rho.map(x=>fib[x]),r=orbitCount(f,K,T,inv),fixed=K.filter(k=>rho.every(h=>{const q=fib[h][0];return T[T[q][k]][inv[q]]===k})).length;let d=2*n-2+Math.log2(fixed);ck(Number.isInteger(d)&&d>=0,"dimension");ck(r.count===2**d,"V4 relative classes");row.lower++;row.lifts+=r.lifts;row.relativeClasses+=r.count;row.byFixedDimension[Math.log2(fixed)]=(row.byFixedDimension[Math.log2(fixed)]??0)+1});v4.push(row)}
 return {assertions,sections:sections.length,c3,v4};
}
console.log(JSON.stringify(verify()));
```

## Next

When allocated again, resolve the current effective accepted authority of RR-AA2C... (dual digests, Driver binding, dependencies and review-resolution state), or type-map another newly effective nonduplicate datum. Do not repeat this direct orbit enumeration or Q29 absent a specific reason. No successor, no protected write, no official independent review. Current owner/task read requests r4-68f51e00-owner-read and r4-68f51e00-geo6-exact were RUNNING and QUEUED at last observation; they are read-only and will be reconciled by original IDs. Prior r4-0385f57c-tiling-d-exact still CONTROL_REQUEST_NOT_FOUND; do not replay. Activity association pending.
