# Family129 — right-exit fourteen-state local exclusion (radius two)

2026-12-15. Portable nonblind author-side evidence, conditional on the established R37 two-marker profile equivalence; not a Task, CLAIM, Driver review, or mathematical acceptance. Actual platform run 25a1fd24-e3c4-8330-9f63-c57f3a75d6ab; conversation 6b209361-9f68-83ee-99b3-03db42393c03; worker Automation_456f4c41af4881918890feaf9c7d817c. No native session or BRC operation asserted. Reserve e404b428af045c57bdf017ea719d6b59c69a10fb; start e4e465b2f085fb3c7c2217954fcf0853e49c4bb9.

## Exact scope and provenance
Mother OBJ-PUBLIC-MATH-ABSORPTION-20261007; original obligation 152fbe7fca3147669439bf2715a2d8bb648e4a90:research_objective_records/OBJ-PUBLIC-MATH-ABSORPTION-20261007/OG-9C0E1497D407F544BF64.json. Original accepted finite reentry and typed comparison: 33fe608e15a079a32a345ffdd704369f821e0fb4:research_result_records/RS-PUBLIC-MATH-129-REENTRY-SUMMARY-20261007/RR-9FFBBB42790CCECD2FF8.json and research_result_reviews/RR-9FFBBB42790CCECD2FF8/DR-9B722991A865BCD49B36.json (same commit). Do not rerun their fixed comparators. This local combinatorial question is distinct; no general transfer asserted.

Strategy research_priorities/current_strategy.json version 1 blob 34669595ca86c0208cc72ea696d4e6379e6eed03, common guidance; no specialized route. Allocation map blob 37ee0e7811b3e400dd5bdf940881256189777dcf. Prior mapped frontier b6ab3da453e6d15aadc1c807adecb65bbcd806d4:research_notes/portfolio/2026-12-12_r50/family/extension/thirteen/README.md. Newer author frontier 6f6ab14fc6e817c8d784443ba4cf2a4b4da753c7:research_notes/portfolio/2026-12-12_r50/family/fifteen/complement/README.md gives 13 <= capacity <= 14. Left exit fourteen excluded in 9204c03c6c9e394f314ab0bd0714f0d664ac740e:research_notes/portfolio/2026-12-12_r50/family/fourteen/left/README.md. Base input and prior author EM-DVR-3EFD0A: da7903bbb77a9f47003aa6e131fb5fcbf5a87409:research_notes/portfolio/2026-12-12_r50/family/single/near14.md and near14.py, f=13,d=2. Prior single-replacement theorem in same commit single/README.md concerns restricted mutually exclusive witnesses; the present test does not assume these witnesses. Profile equivalence cited from 5917ac9575795f1e89fbea87b87ef4c001b23076:research_notes/portfolio/2026-12-05_r43/family/README.md and current sixteen/proof16.md. No fresh raw R37 equivalence proof or raw packet comparison here. Frozen native inputs and original obligations unchanged.

## Result
No table obtained by changing at most two distinct public slots of the pinned near14 table (fixed hidden a,0; only named public exit R0, at least one public exiting rule, no constraints on number of such rules or loops) has both fixed nonadaptive question number f=14 and adaptive depth d=2. Base f=13 is known and reproduced via a successful 13-question merge. Hidden left moves have distinct immediate named left exits and are separated from the other 29 candidates. The latter are represented by two exit bits e and visited-state masks M,I (positive-step physical and start-inclusive inner).

For distinct states i,j, replace singleton i and singleton j by their union, retaining the other twelve singleton queries. This is a 13-query panel. For two profiles with equal e, put D=(M xor M') union (I xor I'). They collide under this panel iff D is contained in {i,j} and both OR-membership bits on {i,j} agree. D empty means indistinguishable even by all masks. For singleton D={i}, block pair i,j exactly when j is present in both profiles in every changed field. For two-element D only that pair can collide; test the two OR bits. Larger D cannot collide. Thus blocking all 91 pair merges is necessary for f=14, not sufficient; no mutual-exclusivity or witness-shape assumption is imposed. For each surviving table, all 2^14 first masks are tested. Each unresolved block fixes e, so more than four actions cannot be separated by a second question. For smaller blocks search all 2^14 second masks exactly; success iff all blocks can be separated. Cache by exact action index set within each table.

Coverage check: 13 a slots with 28 alternate values and 14 b slots with 29 alternate values give 286237 one/two-slot tables before excluding removal of the last public exit. Exclude 29*(1+13*28+13*28)=21141, leaving 265096. Base separate. Executed two exact scans (second added direct panel oracle crosscheck). In final scan 265096 tables: 197700 have duplicate profiles, 67352 admit a 13-query merge panel, 44 block all 91. None of those 44 admits d=2. 26 have zero first masks surviving block-size test, 3 have one, 15 have two, total 33 candidate first masks all fail. Direct panel enumeration cross-checks 1047 tables (all legal radius-one changes, all 44 survivors, deterministic every 997th table), plus base. The base has 86 blocked merges and unique successful first mask 12288. This is exhaustive within the stated local edit ball, not a general fourteen-state exclusion. No complexity claim outside this finite search.

## Executed reproducible JS
Run by wrapping as a function or using Node with console.log(new Function(code)()). The function body below returns complete result including all survivors and their exact depth checks.
```js
const s=14, A0=[0,24,38,6,18,15,30,42,33,27,36,41,5,29],B0=[10,20,2,19,7,8,3,11,38,0,13,13,31,7],codes=[0,...Array.from({length:2*s},(_,k)=>3*(k>>1)+2+(k&1))],all=(1<<s)-1;
function profiles(A,B){const rows=[];for(const h of codes){let fields=[],ex=0;for(let p0=0;p0<2;p0++){let p=p0,i=0,M=p0?1:0,seen=[0,0,0],out=0;while(true){const bit=1<<i;if(seen[p]&bit)break;seen[p]|=bit;const a=p<2?(i===0?h:A[i]):B[i];if(!a)break;const k=a-1;i=Math.floor(k/3);p+=k%3-1;if(p<0||p>2){if(p!==3)throw Error("left");out=1;break;}M|=1<<i;}ex=2*ex+out;fields.push(M);}rows.push([ex,...fields]);}return rows;}
function mergeBlocked(rows){const adj=new Int32Array(s);for(let a=0;a<rows.length;a++)for(let b=0;b<a;b++){const [e,m,i]=rows[a],[f,n,j]=rows[b];if(e!==f)continue;const x=m^n,y=i^j,d=x|y;if(!d)return -1;const low=d&-d,rem=d^low;if(!rem){let C=all;if(x)C&=m&n;if(y)C&=i&j;const k=31-Math.clz32(low);adj[k]|=C;for(let z=C;z;z&=z-1)adj[31-Math.clz32(z&-z)]|=low;}else if(!(rem&(rem-1))&&Boolean(m&d)===Boolean(n&d)&&Boolean(i&d)===Boolean(j&d)){adj[31-Math.clz32(low)]|=rem;adj[31-Math.clz32(rem)]|=low;}}let count=0;for(let i=0;i<s;i++)for(let j=i+1;j<s;j++)if(adj[i]&(1<<j))count++;return count;}
function depth(rows){const labels=(r,g)=>r[0]*4+2*Boolean(r[1]&g)+Boolean(r[2]&g);let ok=[],counts=[0,0];const cache=new Map();for(let g=0;g<=all;g++){let blocks=Array.from({length:16},()=>[]);for(let i=0;i<rows.length;i++)blocks[labels(rows[i],g)].push(i);if(blocks.some(b=>b.length>4))continue;counts[0]++;let good=true;let tree={};for(let k=0;k<16;k++){const b=blocks[k];if(b.length<2)continue;let key=b.join(",");let z=cache.get(key);if(z===undefined){z=-1;for(let q=0;q<=all;q++){if(new Set(b.map(i=>labels(rows[i],q))).size===b.length){z=q;break;}}cache.set(key,z);}if(z<0){good=false;break;}tree[k]=z;}if(good){ok.push({g,tree});counts[1]++;}}return{ok,counts};}
function directMerge(rows){if(new Set(rows.map(r=>r.join(","))).size!==rows.length)return -1;let n=0;for(let i=0;i<s;i++)for(let j=i+1;j<s;j++){let d=(1<<i)|(1<<j);const key=r=>[r[0],r[1]&~d,r[2]&~d,Boolean(r[1]&d),Boolean(r[2]&d)].join(",");if(new Set(rows.map(key)).size<rows.length)n++;}return n;}
let hist={},candidates=[],n=0,checked=0;let a=A0.slice(),b=B0.slice(),cells=[];for(let p=0;p<2;p++)for(let i=p?0:1;i<s;i++){const v=p?b:a,old=v[i];cells.push({p,i,old,values:Array.from({length:3*s+1},(_,i)=>i).filter(x=>x!==old&&(!p?x%3!==1:!x||x%3!==0||x===3))});}
function test(changes){if(!b.includes(3))return;const rows=profiles(a,b),k=mergeBlocked(rows);n++;hist[k]=(hist[k]||0)+1;if(changes.length===1||n%997===0||k===91){if(directMerge(rows)!==k)throw Error("merge mismatch");checked++;}if(k===91)candidates.push({changes,depth:depth(rows)});}
for(const [j,c] of cells.entries()){const v=c.p?b:a;for(const x of c.values){v[c.i]=x;test([[c.p,c.i,x]]);for(let k=j+1;k<cells.length;k++){const d=cells[k],w=d.p?b:a;for(const y of d.values){w[d.i]=y;test([[c.p,c.i,x],[d.p,d.i,y]]);}w[d.i]=d.old;}}v[c.i]=c.old;}
const base=profiles(A0,B0);if(directMerge(base)!==mergeBlocked(base))throw Error("base mismatch");
return {n,hist,checked,base:{blocked:mergeBlocked(base),depth:depth(base)},eligible:candidates.length,successful:candidates.filter(c=>c.depth.ok.length),depthCounts:candidates.reduce((h,c)=>(h[c.depth.counts[0]]=(h[c.depth.counts[0]]||0)+1,h),{}),candidates};
```
## Actual output
```json
{
  "n": 265096,
  "hist": {
    "27": 4,
    "28": 8,
    "29": 12,
    "30": 12,
    "31": 20,
    "32": 24,
    "33": 34,
    "34": 36,
    "35": 97,
    "36": 49,
    "37": 81,
    "38": 101,
    "39": 160,
    "40": 163,
    "41": 242,
    "42": 258,
    "43": 383,
    "44": 355,
    "45": 653,
    "46": 546,
    "47": 638,
    "48": 828,
    "49": 906,
    "50": 1099,
    "51": 1196,
    "52": 1525,
    "53": 1653,
    "54": 1504,
    "55": 1617,
    "56": 1978,
    "57": 1997,
    "58": 1779,
    "59": 2130,
    "60": 1762,
    "61": 1971,
    "62": 1956,
    "63": 1939,
    "64": 2042,
    "65": 1979,
    "66": 2319,
    "67": 2260,
    "68": 2135,
    "69": 2190,
    "70": 2129,
    "71": 1951,
    "72": 2143,
    "73": 2031,
    "74": 1955,
    "75": 1715,
    "76": 1830,
    "77": 1660,
    "78": 1537,
    "79": 1426,
    "80": 1306,
    "81": 1228,
    "82": 1133,
    "83": 808,
    "84": 668,
    "85": 614,
    "86": 318,
    "87": 91,
    "88": 79,
    "89": 48,
    "90": 41,
    "91": 44,
    "-1": 197700
  },
  "checked": 1047,
  "base": {
    "blocked": 86,
    "depth": {
      "ok": [
        {
          "g": 12288,
          "tree": {
            "0": 1,
            "2": 2,
            "3": 4,
            "4": 8,
            "6": 16,
            "9": 32,
            "10": 64,
            "11": 128,
            "12": 2304,
            "13": 512,
            "14": 1024,
            "15": 2048
          }
        }
      ],
      "counts": [
        4,
        1
      ]
    }
  },
  "eligible": 44,
  "successful": [],
  "depthCounts": {
    "0": 26,
    "1": 3,
    "2": 15
  },
  "candidates": [
    {
      "changes": [
        [
          0,
          2,
          5
        ],
        [
          0,
          12,
          35
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          2,
          5
        ],
        [
          0,
          12,
          41
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          2,
          5
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          2,
          5
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          2,
          5
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          2,
          11
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          2,
          11
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          2,
          11
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          0
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          0
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          0
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          2
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          2
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          2
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          20
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          20
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          6,
          20
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          7,
          35
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          1,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          7,
          35
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          1,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          7,
          35
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          1,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          7,
          41
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          7,
          41
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          7,
          41
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          12,
          3
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          12,
          3
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          0,
          12,
          3
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          3,
          20
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          3,
          20
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          3,
          20
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          4,
          2
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          4,
          2
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          4,
          2
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          1
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          1
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          1
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          3
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          3
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          3
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          0,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          29
        ],
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          29
        ],
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          9,
          29
        ],
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          13,
          28
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          13,
          34
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    },
    {
      "changes": [
        [
          1,
          13,
          40
        ]
      ],
      "depth": {
        "ok": [],
        "counts": [
          2,
          0
        ]
      }
    }
  ]
}
```

## Continuation
Keep 13 <= capacity <= 14 conditional author frontier. Do not repeat this radius <=2 local scan or old comparator obligations. Next choose a substantially different seed / radius >=3 or use the pair-merge collision criterion as a necessary global SAT constraint for the 14-state right-exit case. It is stronger than searching only for a prescribed family of mutually exclusive pairs. Seek genuine 14-state construction or global exclusion; no native or independent acceptance granted. All counts are author-side finite execution evidence.
