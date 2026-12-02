# X6 factor layer — exact power-pushforward null calibration and finite reproduction

PORTABLE / AUTHOR_PROVED / EXACT AUTHOR_CHECKED / UNREVIEWED / NOT_ADMITTED. Researcher EM-ENTERPRISE-9C9163, RA-629C868A22A736334628BEFA, session MCP-de3e5bafb24f43f4a5e6285e7601676a, own recovery #7147 (SUCCEEDED, no pending mutations, unopened claims, runs or unpublished uploads, has_more=false; old terminal D24 handoff retained). Logical conversation chatgpt-research-onhour-enterprise-math-20260923. No formal claim or Result; prior contribution EM-DIRECT-B63A06 retained. Budget run e31d53a6-2b64-8320-a171-bbd1c7264ef0; reserve 1c2491fa12ea21d7c079f7e24fd997e9a5961635, start 8813dd3465b0ee8210194fad9b8e1a7c8acc80bf, verified immutable ledger bytes. Mother OBJ-X6-FACTOR-LAYER-20260906, service before 1. Independent non-overwriting symbolic/computational arithmetic, not native BRC or physical X6 execution.

## Fixed sources and scope

- Frozen research note 84ccdcba0525155be29e8a0f89a4b05885e76686:research_notes/20260906T122500+0800-x6-layer-frobenius-multiresolution-progress.md blob b5154af019d4f7d437341562e4b22b0b2d327304, sections 9–12; taskbook and publication X6-FAC-AUDIT-20260909 / TP2-A791A4490CC57388583C (map source 7a19cc17df741f4f41277b9b60484009dccc4dd3, taskbook blob d8550bd3eaeec5ab23d805f45936ad900bbc9883, publication blob 241c19b5febc7d480e11c108d8812d685cfa8356). Handoff and existing 96-trial preflight 5c5a4cef5223da4b40ab48bc0f9fb89f7300c319, preflight blob 836f45ee4ea29ec5e2c701952f1e2d66fdf0afc8. Consume, do not claim re-execution of the 96 trials. Old #7121 read remains WAITING_RESOURCE on observed last receipt; no mutation replay.
- Previous same-author projective null note 337c56e97d6a6f449c5e9ee2f65cb0c5ffdffc6e:research_notes/portable_direct/X6FAC_ONHOUR_PROJECTIVE_OBSERVER_NULL_20261202_8d938b98.md, blob d0759ebf6957d6f01b53fce793ccfaabc850471e. Reuse the signed integer row constructors, CRT independence and exact zero-mask method. The previous claim is for uniform OUTPUT coefficient vector; the present research tests the precise difference when a uniform INPUT is raised to N. No change to frozen sparse-seed experiments or generic negative verdict.
- P000 startup blob c6d4d2d79b09537bdae55253baef9c28583e44dc, canonical blob checked 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; Source foundation e187042f8b16f974c962609b9c69c457e6a84a02, ACTIVE worldview machine record blob 739bec415eb8e0772cce0b015232ef6eddead908. This is external cyclic arithmetic observer only, no native promotion. Preserve exact signed coefficient rows, labels, seed and exponent, distinguish this coefficient null from original branch provenance.

## Exact power pushforward theorem

Let N=pq with distinct primes, gcd(N,R)=1, A=(Z/NZ)[x]/(x^R-1). Let f be uniform over A (all R coefficients independent uniform mod N). Define Y=f^N. For l=p or q write k=N/l. For each d|R put s_l(d)=ord_d(l) (s_l(1)=1), m_l(d)=phi(d)/s_l(d), Q_l(d)=l^s_l(d), g_l(d)=gcd(k,Q_l(d)-1). The separable ring F_l[x]/(x^R-1) is a product, over d|R, of m_l(d) fields of size Q_l(d). Indeed primitive dth roots have Frobenius orbit length s_l(d), and there are phi(d) of them; separability follows from l not dividing R. CRT sends uniform input to independent uniform field elements. The Nth power map equals Frobenius lth power composed with kth power, so on a field of size Q the output has mass 1/Q at zero, mass g/Q at each member of the nonzero kth-power subgroup, and zero elsewhere; cyclicity of the multiplicative group proves the g-to-one assertion. In particular g is 1 or k (prime). The support cardinality in characteristic l is exactly

S_l = product_{d|R} [1+(Q_l(d)-1)/g_l(d)]^{m_l(d)}.

The joint support size is S_p S_q. Uniformity of Y is equivalent to every g being 1. Equivalently ord_q(p) divides none of the s_p(d), and ord_p(q) divides none of the s_q(d). Since s_l(d) divides ord_R(l) for every d|R (R=1 convention), equivalently neither ord_q(p)|ord_R(p) nor ord_p(q)|ord_R(q).

More strongly, every supported output has probability at least N^{-R} (product of its positive integer fibre sizes divided by N^R), so its total variation distance from a uniform output U is EXACTLY

TV(Law(Y),U) = 1 - S_p S_q / N^R.

Proof: outside the support all missing uniform mass is S^c/N^R; on the support all deviations are nonnegative, and their total equals that missing mass. This also proves for ANY fixed observer event E, including existence of a gcd witness, |P(Y in E)-P(U in E)| <= TV, with zero error in the permutation case. No factor information is acquired by the theorem itself; the test parameters require public synthetic factors and it is not a blind scheduling algorithm.

The previous uniform-output formulas are therefore exact for uniform-input experiments in the permutation case, not automatically for all f^N. In the nonpermutation case the same observer family can be over- or under-estimated by the uniform-output null. The previous pairwise independence claim remains correct under its own uniform-output premise; no stronger assertion is made.

## Exact finite enumeration

Reproduced the previous complete zero-mask null by an independent additional traversal on nine synthetic (p,q,R) cases. Compute all f^N separately mod p and q via cyclic convolution, compare against the direct uniform coefficient null, retain signed/projective row identities, then combine characteristic-specific mask counts by CRT. All field input vectors are enumerated: 84819 total field vectors, 18 field support/TV checks, 27 event comparisons. Distinct observer families: fine r=R, all divisor, all divisor + cyclotomic with the duplicate removed. Actual probability numerator divided by N^R, no sampling/float. In three permutation cases the actual and uniform counts coincide for every family. The (3,7,2) case gives fine 320/441 vs null 272/441 but combined 344/441 vs null 392/441; both error signs occur, so one cannot infer an actual observer gain from the uniform null. At (3,5,7) combined 170481942/170859375 exceeds uniform 170469174/170859375, while fine and divisor are smaller. This is a bounded synthetic uniform-SEED experiment, NOT a reproduction of original sparse seed success rates, not a general factoring improvement, no claims on R~p.

## Reproduction code and actual output

The helper prefix is reused verbatim from the previous exact source, stopping before its original experiment loops. New loop follows. Executed twice in code mode during this unit; second output below. No previous 96/16 sparse-seed trials rerun.

```javascript
function divs(n){return Array.from({length:n},(_,i)=>i+1).filter(i=>n%i===0)}
function polys(R){let ps={};for(const d of divs(R)){let a=Array(d+1).fill(0n);a[0]=-1n;a[d]=1n;for(const e of divs(d).filter(e=>e<d)){let b=ps[e],k=b.length-1,out=Array(a.length-k).fill(0n);for(let i=a.length-1;i>=k;i--){let t=a[i];out[i-k]=t;for(let j=0;j<=k;j++)a[i-k+j]-=t*b[j]}if(a.some(x=>x!==0n))throw Error("division");a=out}ps[d]=a}return ps}
function rows(R){let rr=[],ps=polys(R),dim=0;for(let d of divs(R)){for(let j=0;j<d;j++)rr.push({kind:"div",d,j,a:Array.from({length:R},(_,k)=>BigInt(k%d===j))});let g=ps[d],m=g.length-1,v=Array(m).fill(0n),z=Array.from({length:m},(_,j)=>({kind:"cyc",d,j,a:[]}));dim+=m;v[0]=1n;for(let k=0;k<R;k++){for(let j=0;j<m;j++)z[j].a.push(v[j]);let t=v[m-1];v=[0n,...v.slice(0,m-1)].map((u,j)=>u-t*g[j])}if(v[0]!==1n||v.slice(1).some(x=>x!==0n))throw Error("cycle");rr.push(...z)}if(dim!==R)throw Error("dim");return rr}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
function mod(x,p){return(x%p+p)%p}
function prime(p){if(p<2n)return false;for(let k=2n;k*k<=p;k++)if(p%k===0n)return false;return true}
function nextPrime(p){while(!prime(p))p++;return p}
function inv(x,p){let a=p,b=x,u=0n,v=1n;while(b){let q=a/b;[a,b]=[b,a%b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("unit");return mod(u,p)}
function key(a,p){let b=a.map(x=>mod(x,p)),x=b.find(x=>x!==0n);if(x===undefined)throw Error("zero row");let z=inv(x,p);return b.map(t=>mod(t*z,p)).join(",")}
function dot(a,b,p){return mod(a.reduce((s,x,i)=>s+x*b[i],0n),p)}
function mul(a,b,N){let c=Array(a.length).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<a.length;j++)c[(i+j)%a.length]+=a[i]*b[j];return c.map(x=>mod(x,N))}
function pow(a,N){let e=N,b=a,c=Array(a.length).fill(0n);c[0]=1n;while(e){if(e&1n)c=mul(c,b,N);e>>=1n;if(e)b=mul(b,b,N)}return c}
function rank(a,p){let R=a.length,A=Array.from({length:R},(_,i)=>Array.from({length:R},(_,j)=>mod(a[(i-j+R)%R],p))),k=0;for(let j=0;j<R;j++){let i=k;while(i<R&&A[i][j]===0n)i++;if(i===R)continue;[A[k],A[i]]=[A[i],A[k]];let u=inv(A[k][j],p);for(let l=j;l<R;l++)A[k][l]=mod(A[k][l]*u,p);for(let i=k+1;i<R;i++){let t=A[i][j];for(let l=j;l<R;l++)A[i][l]=mod(A[i][l]-t*A[k][l],p)}k++;}return k}
function allZeroByBlock(rr,c,p){let m=new Map;for(let row of rr){let k=row.kind+":"+row.d;m.set(k,(m.get(k)??true)&&dot(row.a,c,p)===0n)}return [...m.values()]}
function exactMasks(rr,R,p){let count=new Map(),P=Number(p),n=P**R;for(let k=0;k<n;k++){let j=k,a=[];for(let i=0;i<R;i++){a.push(BigInt(j%P));j=Math.floor(j/P)}let mask=0n;for(let i=0;i<rr.length;i++)if(dot(rr[i].a,a,p)===0n)mask|=1n<<BigInt(i);count.set(mask,(count.get(mask)||0n)+1n)}return count}

function ord(p,d){if(d===1)return 1;let a=p%d,s=1;while(a!==1){a=a*p%d;s++;if(s>d)throw Error("ord")}return s}
function phi(d){let t=0;for(let i=1;i<=d;i++)if(gcd(BigInt(i),BigInt(d))===1n)t++;return t}
function supportSize(R,p,q){let support=1n,parts=[];for(let d of divs(R)){let s=ord(p,d),m=phi(d)/s,Q=BigInt(p)**BigInt(s),g=gcd(BigInt(q),Q-1n);support*=(1n+(Q-1n)/g)**BigInt(m);parts.push([d,s,m,String(Q),String(g)])}return {support,parts}}
function countMasks(R,p,q,rr){let n=p**R,N=BigInt(p*q),mass=new Map,uniform=new Map,images=new Map;let pB=BigInt(p);for(let i=0;i<n;i++){let k=i,a=[];for(let j=0;j<R;j++){a.push(BigInt(k%p));k=Math.floor(k/p)}let e=N,b=a,c=Array(R).fill(0n);c[0]=1n;while(e){if(e&1n)c=mul(c,b,pB);e>>=1n;if(e)b=mul(b,b,pB)}let ck=c.join(",");images.set(ck,(images.get(ck)||0n)+1n);function mask(v){let m=0n;for(let j=0;j<rr.length;j++)if(dot(rr[j].a,v,pB)===0n)m|=1n<<BigInt(j);return m}let x=mask(a),y=mask(c);uniform.set(x,(uniform.get(x)||0n)+1n);mass.set(y,(mass.get(y)||0n)+1n)}let s=supportSize(R,p,q);if(BigInt(images.size)!==s.support)throw Error("support");let abs=0n;for(let n of images.values())abs+=n-1n;abs+=BigInt(n-images.size);if(abs!==2n*(BigInt(n)-s.support))throw Error("TV");return {mass,uniform,n:BigInt(n),support:s.support,parts:s.parts}}
function hit(a,b,mask){let aa=new Map,bb=new Map;for(let [k,v]of a)aa.set(k&mask,(aa.get(k&mask)||0n)+v);for(let [k,v]of b)bb.set(k&mask,(bb.get(k&mask)||0n)+v);let miss=0n;for(let [k,v]of aa)miss+=v*(bb.get(k)||0n);return miss}
let out=[];for(let [p,q,R]of [[3,5,2],[3,7,2],[2,7,3],[2,5,3],[3,5,4],[3,7,4],[2,3,5],[5,7,3],[3,5,7]]){let map=new Map;for(let row of rows(R)){let k=key(row.a,BigInt(p))+"|"+key(row.a,BigInt(q));if(!map.has(k))map.set(k,row)}let rr=[...map.values()],a=countMasks(R,p,q,rr),b=countMasks(R,q,p,rr),den=a.n*b.n;let masks={fine:0n,div:0n,all:(1n<<BigInt(rr.length))-1n};rr.forEach((x,i)=>{if(x.kind==="div"){masks.div|=1n<<BigInt(i);if(x.d===R)masks.fine|=1n<<BigInt(i)}});let results={};for(let [k,m]of Object.entries(masks)){let actual=den-hit(a.mass,b.mass,m),base=den-hit(a.uniform,b.uniform,m),tv=den-a.support*b.support;let diff=actual-base;if(diff<0n)diff=-diff;if(diff>tv)throw Error("TV event bound");results[k]={power:String(actual),uniform:String(base)}}out.push({p,q,R,M:rr.length,den:String(den),support:[String(a.support),String(b.support)],totalFieldSeeds:String(a.n+b.n),tvNumerator:String(den-a.support*b.support),parts:[a.parts,b.parts],results})}return out;

```

```json
[
  {
    "p": 3,
    "q": 5,
    "R": 2,
    "M": 4,
    "den": "225",
    "support": [
      "9",
      "25"
    ],
    "totalFieldSeeds": "34",
    "tvNumerator": "0",
    "parts": [
      [
        [
          1,
          1,
          1,
          "3",
          "1"
        ],
        [
          2,
          1,
          1,
          "3",
          "1"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "5",
          "1"
        ],
        [
          2,
          1,
          1,
          "5",
          "1"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "144",
        "uniform": "144"
      },
      "div": {
        "power": "176",
        "uniform": "176"
      },
      "all": {
        "power": "192",
        "uniform": "192"
      }
    }
  },
  {
    "p": 3,
    "q": 7,
    "R": 2,
    "M": 4,
    "den": "441",
    "support": [
      "9",
      "9"
    ],
    "totalFieldSeeds": "58",
    "tvNumerator": "360",
    "parts": [
      [
        [
          1,
          1,
          1,
          "3",
          "1"
        ],
        [
          2,
          1,
          1,
          "3",
          "1"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "7",
          "3"
        ],
        [
          2,
          1,
          1,
          "7",
          "3"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "320",
        "uniform": "272"
      },
      "div": {
        "power": "344",
        "uniform": "344"
      },
      "all": {
        "power": "344",
        "uniform": "392"
      }
    }
  },
  {
    "p": 2,
    "q": 7,
    "R": 3,
    "M": 6,
    "den": "2744",
    "support": [
      "8",
      "64"
    ],
    "totalFieldSeeds": "351",
    "tvNumerator": "2232",
    "parts": [
      [
        [
          1,
          1,
          1,
          "2",
          "1"
        ],
        [
          3,
          2,
          1,
          "4",
          "1"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "7",
          "2"
        ],
        [
          3,
          1,
          2,
          "7",
          "2"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "2401",
        "uniform": "2401"
      },
      "div": {
        "power": "2449",
        "uniform": "2521"
      },
      "all": {
        "power": "2665",
        "uniform": "2713"
      }
    }
  },
  {
    "p": 2,
    "q": 5,
    "R": 3,
    "M": 6,
    "den": "1000",
    "support": [
      "8",
      "39"
    ],
    "totalFieldSeeds": "133",
    "tvNumerator": "688",
    "parts": [
      [
        [
          1,
          1,
          1,
          "2",
          "1"
        ],
        [
          3,
          2,
          1,
          "4",
          "1"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "5",
          "2"
        ],
        [
          3,
          2,
          1,
          "25",
          "2"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "875",
        "uniform": "875"
      },
      "div": {
        "power": "923",
        "uniform": "923"
      },
      "all": {
        "power": "971",
        "uniform": "979"
      }
    }
  },
  {
    "p": 3,
    "q": 5,
    "R": 4,
    "M": 10,
    "den": "50625",
    "support": [
      "81",
      "625"
    ],
    "totalFieldSeeds": "706",
    "tvNumerator": "0",
    "parts": [
      [
        [
          1,
          1,
          1,
          "3",
          "1"
        ],
        [
          2,
          1,
          1,
          "3",
          "1"
        ],
        [
          4,
          2,
          1,
          "9",
          "1"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "5",
          "1"
        ],
        [
          2,
          1,
          1,
          "5",
          "1"
        ],
        [
          4,
          1,
          2,
          "5",
          "1"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "44064",
        "uniform": "44064"
      },
      "div": {
        "power": "49024",
        "uniform": "49024"
      },
      "all": {
        "power": "49968",
        "uniform": "49968"
      }
    }
  },
  {
    "p": 3,
    "q": 7,
    "R": 4,
    "M": 10,
    "den": "194481",
    "support": [
      "81",
      "153"
    ],
    "totalFieldSeeds": "2482",
    "tvNumerator": "182088",
    "parts": [
      [
        [
          1,
          1,
          1,
          "3",
          "1"
        ],
        [
          2,
          1,
          1,
          "3",
          "1"
        ],
        [
          4,
          2,
          1,
          "9",
          "1"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "7",
          "3"
        ],
        [
          2,
          1,
          1,
          "7",
          "3"
        ],
        [
          4,
          2,
          1,
          "49",
          "3"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "161984",
        "uniform": "165920"
      },
      "div": {
        "power": "186584",
        "uniform": "188600"
      },
      "all": {
        "power": "192920",
        "uniform": "193160"
      }
    }
  },
  {
    "p": 2,
    "q": 3,
    "R": 5,
    "M": 10,
    "den": "7776",
    "support": [
      "12",
      "82"
    ],
    "totalFieldSeeds": "275",
    "tvNumerator": "6792",
    "parts": [
      [
        [
          1,
          1,
          1,
          "2",
          "1"
        ],
        [
          5,
          4,
          1,
          "16",
          "3"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "3",
          "2"
        ],
        [
          5,
          4,
          1,
          "81",
          "2"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "7533",
        "uniform": "7533"
      },
      "div": {
        "power": "7613",
        "uniform": "7633"
      },
      "all": {
        "power": "7701",
        "uniform": "7721"
      }
    }
  },
  {
    "p": 5,
    "q": 7,
    "R": 3,
    "M": 6,
    "den": "42875",
    "support": [
      "125",
      "343"
    ],
    "totalFieldSeeds": "468",
    "tvNumerator": "0",
    "parts": [
      [
        [
          1,
          1,
          1,
          "5",
          "1"
        ],
        [
          3,
          2,
          1,
          "25",
          "1"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "7",
          "1"
        ],
        [
          3,
          1,
          2,
          "7",
          "1"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "27250",
        "uniform": "27250"
      },
      "div": {
        "power": "31618",
        "uniform": "31618"
      },
      "all": {
        "power": "37186",
        "uniform": "37186"
      }
    }
  },
  {
    "p": 3,
    "q": 5,
    "R": 7,
    "M": 14,
    "den": "170859375",
    "support": [
      "2187",
      "26045"
    ],
    "totalFieldSeeds": "80312",
    "tvNumerator": "113898960",
    "parts": [
      [
        [
          1,
          1,
          1,
          "3",
          "1"
        ],
        [
          7,
          6,
          1,
          "729",
          "1"
        ]
      ],
      [
        [
          1,
          1,
          1,
          "5",
          "1"
        ],
        [
          7,
          6,
          1,
          "15625",
          "3"
        ]
      ]
    ],
    "results": {
      "fine": {
        "power": "165984678",
        "uniform": "166076406"
      },
      "div": {
        "power": "167914662",
        "uniform": "167988582"
      },
      "all": {
        "power": "170481942",
        "uniform": "170469174"
      }
    }
  }
]
```

## Continuation

OPEN parent. Keep previous projective census, rank invariance, frozen quotient identities and preflight 96/16 data. Do not repeat the uniform-output null or this uniform-input pushforward calculation without new information. The next useful discriminating scientific action is to predeclare blind semiprime/width/seed groups (the actual sparse seed model), compare matched observer counts and near-factor stratification with these two distinct nulls, and retain exact cost counters for exponentiation, row projection, gcd and bit complexity. The old large-scale hit-rate and scale-law reproduction, full cost baseline and any native task execution remain unfinished. No own formal run to release; portable file, Activity, journal and budget finish are separate. Mathematical acceptance pending.
