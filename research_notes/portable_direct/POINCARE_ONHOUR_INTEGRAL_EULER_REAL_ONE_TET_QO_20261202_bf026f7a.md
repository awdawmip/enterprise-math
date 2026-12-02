# Integral Euler representatives and an explicit one-tetrahedron QO certificate

Date 2026-12-02. Author EM-ENTERPRISE-9C9163 / MCP-de3e5bafb24f43f4a5e6285e7601676a, Activity RA-629C868A22A736334628BEFA. Mother POINCARE-BRC-RECOGNITION-20260909. PORTABLE, author proof + exact finite verification, NOT_REVIEWED, no formal Task CLAIM/Result/Review. Own recovery #7144; verified reservation 12e43c17ac0b17947f7d9834631e4f12329869fa and start eff28b97fd6b02e035afb1e199d04a4e970e8c7f; run bf026f7a-2bc8-8326-ac70-879765a09016. External classical normal surface algebra, not a native X6 claim. No Regina runtime available (local import regina returned ModuleNotFoundError); the independent construction below is a combinatorial triangulation check, NOT a Regina export or benchmark.

## Frozen inputs and provenance

Consume EM-DIRECT-0C386E's 2d50d8ce60dac850337a4ac76f7812a2a146361a:research_notes/portable_direct/2026-12-02_r1_p3r_integral_forest_gauge_affine_qo_84794acd.md (blob 594e07035aff5a5a4183eaea830d0f41690c8b97). Frozen taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/P3R-ALMOST-NORMAL-CERTIFICATE.md (5194fd0f4c55c1e6bbe100ac2721d25f110c8b3e); TP2-67A0D169F01CFF865430 (1098539460ac22cf01bfb5a433f73fbf3b7a8f52). Handoff 3359de19ffb776ebfaa59bc7443b171b23d35f4d:research_notes/POINCARE_BRC_CORRECTED_FRONTIER_HANDOFF_20260909.md and 8acfeac504eee85f6fbb66018470ad233ef33ff7:knowledge/projects/enterprise-math/poincare-brc-normal-surface-arithmetic-observer-20260905.md. Regina docs (definition of octagon type, normal and almost normal coordinate systems): https://regina-normal.github.io/engine-docs/classregina_1_1NormalSurface.html# and https://regina-normal.github.io/docs/surfaces.html . Keep original forest proof, gcd/Smith and affine obstruction; do not re-prove.

## 1. Integral Euler row directly from representative face and edge incidence

For a valid closed nonideal 3-manifold triangulation let x be the full vector of triangle, quad and octagon disc counts. For each paired face choose exactly one local face representative f; for each global edge choose one local edge representative e. Let A_f be the sum of its three local normal arc counts and W_e the local intersection count, both integral linear forms in x. Then on matching solutions representing closed surfaces,

chi(x)=sum_discs x - sum_face_reps A_f(x) + sum_edge_reps W_e(x).

Each normal or exceptional disk gives a 2-cell, each paired boundary arc a 1-cell, each edge intersection a 0-cell; a valid edge cycle and matching ensure weights agree. This produces an integral row on the whole coordinate lattice, not a rational degree-averaged row that may have denominators. For a different face representative, the difference of the two A_f forms is the sum of its three raw arc matching rows (with sign). For an edge representative changed through one face pairing, W_e equals the sum of the two face arc counts at the endpoints of that edge; the difference is therefore the sum of the corresponding two raw matching rows. Along a chain around a global edge, telescope. Thus any two choices of Euler row differ by an INTEGER combination of raw matching rows, not merely by a rational functional vanishing on the solution space. This remains true over every modulus and for every restriction by deleting columns, provided the fixed octagon contribution is retained as the corresponding affine RHS. In particular this supplies the integral e_T premise of the previous forest gauge theorem without clearing denominators and preserves the actual BRC observer under representative changes. The two Euler rows need not agree away from matching solutions. On each vertex-link vector e evaluates to 2. No novelty asserted relative to classical software construction.

## 2. Explicit geometric one-tetrahedron witness, no synthetic replacement

Tetrahedron vertices 0,1,2,3; face i is opposite i. Glue face 0 to face 1 by permutation [1,0,2,3] and face 2 to face 3 by [1,2,3,0] (array maps old vertex index to new). Both permutations odd, hence oriented face gluings. Vertex equivalence is one class. Global edges: E0={01,02,03,12,13}, E1={23}. Directed edge-end equivalence yields four link vertices in the one vertex link, no edge is identified to itself reversed; the link has 4 triangles, 6 paired edges, 4 vertices. The incident edge-link walks are cycles (the face-pairing relation gives two incident transitions per local edge and is connected by the definition of an edge class); no reversal, so each link vertex has circular neighborhood. The vertex link is connected, closed and orientable with Euler characteristic 2, hence a sphere. This is a valid closed orientable one-tetrahedron 3-manifold triangulation, without claiming its homeomorphism type by recognition software.

Use type 0 octagon (double intersections on edges 01 and 23, single on the remaining edges), one octagon, no quadrilaterals, triangles (0,0,1,1). In each face an octagon has one arc at each endpoint of the doubled edge, zero at the other vertex. A quad of type i has its single arc in face f at the partner of f in the opposite-edge pair. The matching matrix is the difference of these counts under the exact permutations. Full x=(t0,t1,t2,t3,q0,q1,q2,o0,o1,o2)=(0,0,1,1,0,0,0,1,0,0). The exact matrix and Euler row are in the output below. Choose faces 0,2 and edges 01,23 as representatives: e_T=(1,0,1,0), e_Q=(-1,1,1), e_O=(1,-1,-1) (all entries are integral). In particular fixed o0=1 contributes +1 to the direct Euler row. There are three disks, seven paired arcs and six edge intersections (2 on E0, 4 on E1); chi=3-7+6=2. Local admissibility holds (one octagon, only triangles elsewhere in this tetrahedron). Matching + admissibility gives an embedded closed almost-normal surface. It is connected: a component not containing the unique octagon would be triangles-only; its triangle counts are constant on each vertex equivalence class by matching, hence a positive multiple of a vertex link, impossible because the full vector has zeros in that sole class. Thus this witness is an almost-normal 2-sphere by classification of closed connected surfaces.

The four repair roots have gauge triangles (0,0,1,1) at roots 0,1 and (-1,-1,0,0) at roots 2,3. Gauge Euler values 2,2,0,0. All Q columns are forbidden by the octagon in this one tetrahedron. The correct affine target 2-c_tau is zero at 0,1, two at 2,3; cycle compatibility holds for the fixed O column. Therefore roots 0 and 1 survive, roots 2 and 3 are killed by any odd prime. The old homogeneous zero-Q row-span obstruction would kill all four, including the actual sphere. This is a geometric, exact demonstration of the importance of preserving the affine octagon correction and overlapping repair labels. It is not a new proof of 3-sphere recognition or simple connectivity.

## 3. Finite independent check

Enumerate all three pairings of four faces, each gluing an odd permutation with the specified face image (three choices per gluing), 27 labelled orientable pairings. For each, compute directed edge and vertex equivalences, check no reversed edge and link Euler 2. For each of three fixed octagon types (all Q zero), solve incidence equations by propagation with canonical minima, verify complete matching and local edge weights, compare representative Euler with explicit cell count, and test every repair root tuple. Small integers bounded by the finite one-tetrahedron input, exact in JS Number arithmetic. Counts are labelled configurations, not isomorphism classes. No claim that this enumerates other almost-normal surfaces or all triangulations.

```json
{
  "all": 27,
  "valid": 27,
  "octCases": 81,
  "compatible": 21,
  "hist": {
    "0": 6,
    "2": 15
  },
  "rootChecks": 84,
  "representativeChecks": 168,
  "example": {
    "glue": [
      [
        0,
        1,
        [
          1,
          0,
          2,
          3
        ]
      ],
      [
        2,
        3,
        [
          1,
          2,
          3,
          0
        ]
      ]
    ],
    "links": [
      {
        "corners": [
          0,
          1,
          2,
          3
        ],
        "vertices": 4,
        "faces": 4,
        "edges": 6
      }
    ],
    "classes": {
      "1,6": [
        [
          0,
          1
        ],
        [
          0,
          2
        ],
        [
          0,
          3
        ],
        [
          1,
          2
        ],
        [
          1,
          3
        ]
      ],
      "8,11": [
        [
          2,
          3
        ]
      ]
    },
    "rows": [
      [
        1,
        0,
        0,
        1
      ],
      [
        2,
        2,
        0,
        1
      ],
      [
        3,
        3,
        0,
        1
      ],
      [
        0,
        1,
        2,
        3
      ],
      [
        1,
        2,
        2,
        3
      ],
      [
        3,
        0,
        2,
        3
      ]
    ],
    "M": [
      [
        -1,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        1,
        -1,
        0,
        -1,
        1
      ],
      [
        0,
        0,
        0,
        0,
        0,
        -1,
        1,
        0,
        1,
        -1
      ],
      [
        1,
        -1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        1,
        -1,
        0,
        -1,
        0,
        1,
        1,
        0,
        -1
      ],
      [
        -1,
        0,
        0,
        1,
        1,
        0,
        -1,
        -1,
        0,
        1
      ]
    ],
    "e": [
      1,
      0,
      1,
      0,
      -1,
      1,
      1,
      1,
      -1,
      -1
    ],
    "x": [
      0,
      0,
      1,
      1,
      0,
      0,
      0,
      1,
      0,
      0
    ],
    "chi": 2,
    "weights": [
      [
        2,
        2,
        2,
        2,
        2
      ],
      [
        4
      ]
    ],
    "rootRows": [
      {
        "roots": [
          0
        ],
        "triangles": [
          0,
          0,
          1,
          1
        ],
        "chi": 2,
        "nonnegative": true
      },
      {
        "roots": [
          1
        ],
        "triangles": [
          0,
          0,
          1,
          1
        ],
        "chi": 2,
        "nonnegative": true
      },
      {
        "roots": [
          2
        ],
        "triangles": [
          -1,
          -1,
          0,
          0
        ],
        "chi": 0,
        "nonnegative": false
      },
      {
        "roots": [
          3
        ],
        "triangles": [
          -1,
          -1,
          0,
          0
        ],
        "chi": 0,
        "nonnegative": false
      }
    ]
  }
}
```
```js
function check(){
 const V=[0,1,2,3],P=[];for(const a of V)for(const b of V)for(const c of V)for(const d of V)if(new Set([a,b,c,d]).size===4)P.push([a,b,c,d]);
 const odd=p=>p.flatMap((v,i)=>p.slice(i+1).filter(w=>v>w)).length%2===1;
 const E=V.flatMap(a=>V.filter(b=>b>a).map(b=>[a,b]));
 const D=n=>{let p=Array.from({length:n},(_,i)=>i);return {f(i){while(p[i]!==i)i=p[i];return i},u(a,b){p[this.f(a)]=this.f(b)}}};
 const dir=V.flatMap(a=>V.filter(b=>a!==b).map(b=>[a,b])),di=(a,b)=>dir.findIndex(x=>x[0]===a&&x[1]===b);
 const types=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
 const arc=(f,a)=>[...V.map(v=>Number(v===a)),...types.map(s=>Number(s[a]===f)),...types.map(s=>Number(s[a]!==f))];
 const edge=(a,b)=>[...V.map(v=>Number(v===a||v===b)),...types.map(s=>Number(s[a]!==b)),...types.map(s=>1+Number(s[a]===b))];
 const sub=(a,b)=>a.map((v,i)=>v-b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),assert=(b,m)=>{if(!b)throw Error(m)};
 let all=0,valid=0,octCases=0,compatible=0,hist={},rootChecks=0,representativeChecks=0,example=null;
 for(let g=1;g<=3;g++){let [f2,g2]=V.filter(x=>x!==0&&x!==g);
 for(const p of P.filter(p=>odd(p)&&p[0]===g))for(const q of P.filter(q=>odd(q)&&q[f2]===g2)){
 all++;const glue=[[0,g,p],[f2,g2,q]],vd=D(4),ed=D(12);let rows=[];
 for(const [f,h,s] of glue)for(const a of V.filter(a=>a!==f)){vd.u(a,s[a]);rows.push([a,s[a],f,h]);for(const b of V.filter(b=>b!==a&&b!==f))ed.u(di(a,b),di(s[a],s[b]));}
 if(E.some(([a,b])=>ed.f(di(a,b))===ed.f(di(b,a))))continue;
 let comps=[...new Set(V.map(a=>vd.f(a)))].map(r=>V.filter(a=>vd.f(a)===r));
 let links=comps.map(c=>({corners:c,vertices:new Set(dir.filter(([a])=>c.includes(a)).map(([a,b])=>ed.f(di(a,b)))).size,faces:c.length,edges:3*c.length/2}));
 if(links.some(l=>l.vertices-l.edges+l.faces!==2))continue;valid++;
 const classes={};for(const [a,b] of E){let k=[ed.f(di(a,b)),ed.f(di(b,a))].sort((a,b)=>a-b).join(",");(classes[k]??=[]).push([a,b]);}
 const M=rows.map(([a,c,f,h])=>sub(arc(f,a),arc(h,c)));
 let e=Array(10).fill(1);
 for(const [f] of glue)for(const a of V.filter(a=>a!==f))e=sub(e,arc(f,a));
 for(const es of Object.values(classes)){const r=edge(...es[0]);e=e.map((v,i)=>v+r[i]);}
 for(const c of comps)assert(c.reduce((s,a)=>s+e[a],0)===2,"vertex link Euler");
 for(let k=0;k<3;k++){octCases++;let b=M.map(r=>-r[7+k]),t=Array(4).fill(null);
 for(const c of comps){t[c[0]]=0;for(let i=0;i<4;i++)rows.forEach(([a,c],j)=>{if(t[a]!==null&&t[c]===null)t[c]=t[a]-b[j];if(t[c]!==null&&t[a]===null)t[a]=t[c]+b[j]});assert(c.every(a=>t[a]!==null),"connected corners");let mn=Math.min(...c.map(a=>t[a]));for(const a of c)t[a]-=mn;}
 if(rows.some(([a,c],j)=>t[a]-t[c]!==b[j]))continue;compatible++;
 const x=[...t,0,0,0,...types.map((_,i)=>Number(i===k))];assert(M.every(r=>dot(r,x)===0),"matching");
 let weights=Object.values(classes).map(es=>es.map(z=>dot(edge(...z),x)));
 assert(weights.every(w=>new Set(w).size===1),"edge weights");
 for(const [f,h,s] of glue){let a=V.filter(a=>a!==f).reduce((s,a)=>s+dot(arc(f,a),x),0),b=V.filter(a=>a!==h).reduce((s,a)=>s+dot(arc(h,a),x),0);assert(a===b,"face representative");representativeChecks++}
 for(const w of weights)representativeChecks+=w.length;
 const chi=dot(e,x),chi2=weights.reduce((s,w)=>s+w[0],0)-(3*t.reduce((a,b)=>a+b,0)+8)/2+t.reduce((a,b)=>a+b,0)+1;assert(chi===chi2,"Euler count");hist[chi]=(hist[chi]||0)+1;
 let rootRows=[];function roots(i,R){if(i===comps.length){let z=t.slice();for(let j=0;j<R.length;j++)for(const a of comps[j])z[a]-=t[R[j]];let xx=[...z,...x.slice(4)];assert(M.every(r=>dot(r,xx)===0),"gauge matching");assert(dot(e,xx)===chi-2*R.reduce((s,a)=>s+t[a],0),"gauge chi");rootChecks++;rootRows.push({roots:R,triangles:z,chi:dot(e,xx),nonnegative:z.every(a=>a>=0)});return}for(const a of comps[i])roots(i+1,[...R,a]);}roots(0,[]);
 if(g===1&&p.join(",")==="1,0,2,3"&&q.join(",")==="1,2,3,0"&&k===0)example={glue,links,classes,rows,M,e,x,chi,weights,rootRows};
 }
 }}
 assert(example&&example.chi===2&&example.x.join(",")==="0,0,1,1,0,0,0,1,0,0","example");
 return {all,valid,octCases,compatible,hist,rootChecks,representativeChecks,example};
}
console.log(JSON.stringify(check(),null,2));
```

## 4. Highest remaining frontier

The previous synthetic regression is retained with original authorship; the new explicit face-pairing witness independently realizes its essential kill/survive mechanism geometrically. Exact Regina export and version-pinned native QO comparison remain NOT_EXECUTED; support path should construct the exact gluing above, test validity and the specified surface, export raw matching and Euler rows (compare representative choices modulo raw matching row span), and verify four root outcomes. No independent review or formal Task/Result. Next: extend the exact affine checker to multiple tetrahedra and compare Regina on this fixed instance and prior planned control examples; test actual costs separately. The non-circular simple-connectivity-to-recognition bridge stays OPEN. No shared task state changed.