# X6 R332 — zero-germ factor-product reduction and exact residual census

2026-11-29. Independent informed TASK_RESEARCH, author proof and exact computation, NOT_REVIEWED. Native original read r2-20261129T0810-x6-read SUCCEEDED, observation 2026-11-29T08:10:58.956191Z at 56715d701da3d2eee9f4be2e93cde8c95903293f: NO_CANONICAL_PUBLICATION_DIRECTORY; owner not evaluated, own researcher binding unconfirmed. No CLAIM, Result, review or shared task mutation. Global entries at ee1db509f8a086d4d8927a2f39411a0cc3e27f56 (both read by immutable ref). P000 global V4 blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 blob bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, ACTIVE worldview, joint and residual preservation read. Auxiliary coefficient observer algebra, not a new native spatial or BRC arithmetic model.

## Scope and provenance

Frozen R247@7e54892a45579bdc497c27e061399339d1fb3512:research_notes/portable_direct/2026-11-27_r2_x6_r247_two_anchor_signed_primary_faces.md, blob fdbef2ee6e6c32573f3a1ccd171cb5337de520fa (input carrier, linear suffix bank, necessary capacity recursion); R327 blob 511f6e69f73a2d7617e21216f64e30db83d16f44 (same bank construction); R331@f0b4ee433597a82f0fb15dadb1ae954b9a30fadc:research_notes/portable_direct/2026-11-29_r2_x6_r331_rank_four_final5.md, blob 30351b80b37b80e3fc3bb1df2907b505f880cb62 (prior double-mixed closure). Retain Port 10, 1935 integer directions, strict 3/2, weights (17t,B,22t,D), 47 labeled supports, 51 endpoints, 98 directed germs and 2225 linear suffix masks. Do not repeat R316 or R319-R331. The six remaining single mixed strata with all germs nonzero are still open; this is a parallel, disjoint branch within the same question. Earlier factorized work may overlap; no novelty assertion for the factorization identity. The present finite census is author-checked, not independently reviewed.

## Factor-product lemma

Let Q be a nonzero real homogeneous quadratic in auxiliary coordinates (t,B,D). A directed germ (p,q) is identically zero exactly when the polynomial Q((1-e)p+eq) vanishes identically. Its two endpoints are independent and span the two-dimensional linear subspace ker(n) for the tagged support normal n. Homogeneity implies Q vanishes on ker(n): in coordinates with first two basis vectors p,q, restriction is a binary homogeneous quadratic, and the identity on (1-e,e) forces all three coefficients zero. Equivalently choose invertible linear coordinates with last coordinate n dot x; the restriction to last coordinate zero has no terms, so Q=(n dot x)(m dot x) for some nonzero real m. This includes repeated factors and c=0 as a relaxation; when the D-squared coefficient c=1, both D coefficients of the factors must be nonzero. No strict endpoint or mixed-count assumption is needed. Conversely such a product is zero on all germs of the support n.

For a linear form L let (A_L,B_L) be its positive and negative directed germ masks, determined by the first nonzero coefficient in L(p+e(q-p)); all other bits are exactly its zero germs. For Q=L M, the exact product signs obey
A_Q=(A_L intersect A_M) union (B_L intersect B_M),
B_Q=(A_L intersect B_M) union (B_L intersect A_M).
This follows by multiplication of leading nonzero coefficients of the two scalar polynomials; zero in either factor makes the whole germ zero. The zero mask is the complement of A_Q union B_Q, not deleted or interpreted as either sign. Simultaneous sign exchange of a factor only exchanges the two root branches, leaving the inherited necessary test symmetric. The support mask and all 98 directed identities are retained. Thus the full zero-germ family is covered for this necessary test by 47 fixed support normals times the frozen complete bank of 2225 second-factor germ masks, without enumerating a five-dimensional coefficient arrangement. Use R247's can(A,5) and can(B,5) as a necessary test, including the saturated-wall bank restriction. Its inherited completeness and necessary-wall premise are not independently re-proved here. In particular a pass is not a tree, and no zero-branch capacity or global sufficiency is inferred.

## Executed results and verification

Two runs agreed on all first-run aggregate counts, the 9 factor-local passes, and recursion totals; the second run also materialized an integer second-factor witness for each factor-local pass using a finite rational flag representative, then independently evaluated all 98 quadratic jets by direct expansion. The exact sample construction chooses an integer t exceeding twice every relevant dot-product magnitude plus one, and evaluates the flag as a base-t Horner vector. Leading sign is preserved because the absolute tail is strictly less than the leading nonzero term. Include D evaluation in this bound. Canonical sign exchange is harmless to the capacity test. A nonzero product D coefficient supplies a real monic witness by dividing the product by that coefficient; a sign reversal is again only a branch exchange. A zero witness coefficient does not prove the mask has no monic realization.

The per-factor deduplication counts are not globally disjoint. The reported globalDistinct and globalPass deduplicate exact canonical pairs across all factors; a mask passing capacity in one factor cannot fail in another because capacity depends only on the pair. Each input product is tested or matched to an identical local pair. The zero-root factor support bits were checked for every pair. These counts are exact in the frozen carrier, not counts of conics.

```json
{
  "pairs": 104575,
  "globalDistinct": 100111,
  "globalPass": 7,
  "monicWitnessMasks": 7,
  "totals": {
    "distinct": 101192,
    "direct": 88569,
    "recursive": 12614,
    "pass": 9
  },
  "rows": [
    {
      "k": 0,
      "n": [
        "187",
        "12",
        "-1"
      ],
      "distinct": 2160,
      "direct": 1840,
      "recursive": 320,
      "pass": 0
    },
    {
      "k": 1,
      "n": [
        "204",
        "11",
        "-1"
      ],
      "distinct": 2173,
      "direct": 1781,
      "recursive": 392,
      "pass": 0
    },
    {
      "k": 2,
      "n": [
        "5",
        "-2",
        "0"
      ],
      "distinct": 2179,
      "direct": 2116,
      "recursive": 63,
      "pass": 0
    },
    {
      "k": 3,
      "n": [
        "9",
        "-1",
        "0"
      ],
      "distinct": 2195,
      "direct": 1978,
      "recursive": 217,
      "pass": 0
    },
    {
      "k": 4,
      "n": [
        "85",
        "7",
        "-2"
      ],
      "distinct": 2225,
      "direct": 2069,
      "recursive": 156,
      "pass": 0
    },
    {
      "k": 5,
      "n": [
        "51",
        "2",
        "-1"
      ],
      "distinct": 2108,
      "direct": 1883,
      "recursive": 225,
      "pass": 0
    },
    {
      "k": 6,
      "n": [
        "0",
        "1",
        "-1"
      ],
      "distinct": 2153,
      "direct": 2104,
      "recursive": 49,
      "pass": 0
    },
    {
      "k": 7,
      "n": [
        "34",
        "1",
        "-1"
      ],
      "distinct": 2122,
      "direct": 1992,
      "recursive": 130,
      "pass": 0
    },
    {
      "k": 8,
      "n": [
        "187",
        "20",
        "-9"
      ],
      "distinct": 2094,
      "direct": 2045,
      "recursive": 49,
      "pass": 0
    },
    {
      "k": 9,
      "n": [
        "68",
        "1",
        "-3"
      ],
      "distinct": 2112,
      "direct": 2053,
      "recursive": 59,
      "pass": 0
    },
    {
      "k": 10,
      "n": [
        "176",
        "22",
        "-9"
      ],
      "distinct": 2092,
      "direct": 2028,
      "recursive": 64,
      "pass": 0
    },
    {
      "k": 11,
      "n": [
        "22",
        "0",
        "-1"
      ],
      "distinct": 2208,
      "direct": 1881,
      "recursive": 326,
      "pass": 1
    },
    {
      "k": 12,
      "n": [
        "61",
        "0",
        "-1"
      ],
      "distinct": 2178,
      "direct": 1936,
      "recursive": 242,
      "pass": 0
    },
    {
      "k": 13,
      "n": [
        "74",
        "0",
        "-1"
      ],
      "distinct": 2214,
      "direct": 1697,
      "recursive": 511,
      "pass": 6
    },
    {
      "k": 14,
      "n": [
        "126",
        "0",
        "-1"
      ],
      "distinct": 2178,
      "direct": 1778,
      "recursive": 400,
      "pass": 0
    },
    {
      "k": 15,
      "n": [
        "4",
        "-1",
        "0"
      ],
      "distinct": 2196,
      "direct": 1975,
      "recursive": 221,
      "pass": 0
    },
    {
      "k": 16,
      "n": [
        "17",
        "-1",
        "0"
      ],
      "distinct": 2137,
      "direct": 1701,
      "recursive": 436,
      "pass": 0
    },
    {
      "k": 17,
      "n": [
        "156",
        "-1",
        "-1"
      ],
      "distinct": 2186,
      "direct": 2102,
      "recursive": 84,
      "pass": 0
    },
    {
      "k": 18,
      "n": [
        "69",
        "0",
        "-1"
      ],
      "distinct": 2210,
      "direct": 1912,
      "recursive": 298,
      "pass": 0
    },
    {
      "k": 19,
      "n": [
        "9",
        "0",
        "-1"
      ],
      "distinct": 2171,
      "direct": 1794,
      "recursive": 377,
      "pass": 0
    },
    {
      "k": 20,
      "n": [
        "235",
        "0",
        "-3"
      ],
      "distinct": 2163,
      "direct": 1707,
      "recursive": 456,
      "pass": 0
    },
    {
      "k": 21,
      "n": [
        "87",
        "0",
        "-1"
      ],
      "distinct": 2166,
      "direct": 1741,
      "recursive": 425,
      "pass": 0
    },
    {
      "k": 22,
      "n": [
        "104",
        "-1",
        "-1"
      ],
      "distinct": 2109,
      "direct": 1991,
      "recursive": 118,
      "pass": 0
    },
    {
      "k": 23,
      "n": [
        "38",
        "0",
        "-3"
      ],
      "distinct": 2158,
      "direct": 1779,
      "recursive": 379,
      "pass": 0
    },
    {
      "k": 24,
      "n": [
        "5",
        "0",
        "-2"
      ],
      "distinct": 2183,
      "direct": 1767,
      "recursive": 416,
      "pass": 0
    },
    {
      "k": 25,
      "n": [
        "39",
        "-1",
        "-1"
      ],
      "distinct": 2131,
      "direct": 1851,
      "recursive": 280,
      "pass": 0
    },
    {
      "k": 26,
      "n": [
        "40",
        "0",
        "-3"
      ],
      "distinct": 2168,
      "direct": 1821,
      "recursive": 346,
      "pass": 1
    },
    {
      "k": 27,
      "n": [
        "26",
        "-1",
        "-1"
      ],
      "distinct": 2114,
      "direct": 1887,
      "recursive": 227,
      "pass": 0
    },
    {
      "k": 28,
      "n": [
        "25",
        "0",
        "-3"
      ],
      "distinct": 2168,
      "direct": 1788,
      "recursive": 380,
      "pass": 0
    },
    {
      "k": 29,
      "n": [
        "83",
        "0",
        "-2"
      ],
      "distinct": 2176,
      "direct": 1726,
      "recursive": 450,
      "pass": 0
    },
    {
      "k": 30,
      "n": [
        "102",
        "-7",
        "-1"
      ],
      "distinct": 2184,
      "direct": 1830,
      "recursive": 354,
      "pass": 0
    },
    {
      "k": 31,
      "n": [
        "204",
        "-11",
        "1"
      ],
      "distinct": 2173,
      "direct": 2045,
      "recursive": 128,
      "pass": 0
    },
    {
      "k": 32,
      "n": [
        "395",
        "0",
        "-2"
      ],
      "distinct": 2161,
      "direct": 1811,
      "recursive": 350,
      "pass": 0
    },
    {
      "k": 33,
      "n": [
        "289",
        "18",
        "-1"
      ],
      "distinct": 2099,
      "direct": 1755,
      "recursive": 344,
      "pass": 0
    },
    {
      "k": 34,
      "n": [
        "66",
        "2",
        "-1"
      ],
      "distinct": 2164,
      "direct": 1754,
      "recursive": 410,
      "pass": 0
    },
    {
      "k": 35,
      "n": [
        "132",
        "5",
        "-1"
      ],
      "distinct": 2120,
      "direct": 1760,
      "recursive": 360,
      "pass": 0
    },
    {
      "k": 36,
      "n": [
        "44",
        "1",
        "-1"
      ],
      "distinct": 2168,
      "direct": 1999,
      "recursive": 169,
      "pass": 0
    },
    {
      "k": 37,
      "n": [
        "88",
        "3",
        "-1"
      ],
      "distinct": 2116,
      "direct": 1804,
      "recursive": 312,
      "pass": 0
    },
    {
      "k": 38,
      "n": [
        "88",
        "7",
        "-3"
      ],
      "distinct": 2225,
      "direct": 2041,
      "recursive": 184,
      "pass": 0
    },
    {
      "k": 39,
      "n": [
        "132",
        "-7",
        "-1"
      ],
      "distinct": 2188,
      "direct": 1939,
      "recursive": 248,
      "pass": 1
    },
    {
      "k": 40,
      "n": [
        "153",
        "8",
        "-1"
      ],
      "distinct": 2105,
      "direct": 1754,
      "recursive": 351,
      "pass": 0
    },
    {
      "k": 41,
      "n": [
        "153",
        "5",
        "-4"
      ],
      "distinct": 2100,
      "direct": 1943,
      "recursive": 157,
      "pass": 0
    },
    {
      "k": 42,
      "n": [
        "117",
        "-2",
        "-2"
      ],
      "distinct": 2130,
      "direct": 1893,
      "recursive": 237,
      "pass": 0
    },
    {
      "k": 43,
      "n": [
        "198",
        "8",
        "-1"
      ],
      "distinct": 2109,
      "direct": 1752,
      "recursive": 357,
      "pass": 0
    },
    {
      "k": 44,
      "n": [
        "198",
        "5",
        "-4"
      ],
      "distinct": 2106,
      "direct": 1991,
      "recursive": 115,
      "pass": 0
    },
    {
      "k": 45,
      "n": [
        "306",
        "17",
        "-1"
      ],
      "distinct": 2110,
      "direct": 1763,
      "recursive": 347,
      "pass": 0
    },
    {
      "k": 46,
      "n": [
        "234",
        "-1",
        "-1"
      ],
      "distinct": 2107,
      "direct": 2012,
      "recursive": 95,
      "pass": 0
    }
  ],
  "survivors": [
    {
      "k": 11,
      "j": 13,
      "x": "33cf3303c4c003300cff3fd0",
      "y": "3cc30ccfc3b3ffccfc000c02f",
      "zero": "33000000",
      "counts": [
        22,
        26
      ],
      "zeroLabels": [
        11,
        13
      ],
      "factor": [
        "22",
        "0",
        "-1"
      ],
      "second": [
        "74",
        "0",
        "-1"
      ],
      "cNumerator": "1"
    },
    {
      "k": 13,
      "j": 11,
      "x": "33cf3303c4c003300cff3fd0",
      "y": "3cc30ccfc3b3ffccfc000c02f",
      "zero": "33000000",
      "counts": [
        22,
        26
      ],
      "zeroLabels": [
        11,
        13
      ],
      "factor": [
        "74",
        "0",
        "-1"
      ],
      "second": [
        "22",
        "0",
        "-1"
      ],
      "cNumerator": "1"
    },
    {
      "k": 13,
      "j": 26,
      "x": "33cf3303c4c003300fff3fd0",
      "y": "3cc30ccfc383ffccfc000c02f",
      "zero": "300000030000000",
      "counts": [
        23,
        25
      ],
      "zeroLabels": [
        13,
        26
      ],
      "factor": [
        "74",
        "0",
        "-1"
      ],
      "second": [
        "40",
        "0",
        "-3"
      ],
      "cNumerator": "3"
    },
    {
      "k": 13,
      "j": 753,
      "x": "33cf3303fbdc0f300f033fd0",
      "y": "3cc30ccfc0423f0cfc0fcc02f",
      "zero": "30000000",
      "counts": [
        25,
        25
      ],
      "zeroLabels": [
        13
      ],
      "factor": [
        "74",
        "0",
        "-1"
      ],
      "second": [
        "3609743213070863",
        "-325538134797636",
        "-106168918031530"
      ],
      "cNumerator": "106168918031530"
    },
    {
      "k": 13,
      "j": 754,
      "x": "33cf3303fbdc0f300f013fd0",
      "y": "3cc30ccfc0423f0cfc0fec02f",
      "zero": "30000000",
      "counts": [
        25,
        26
      ],
      "zeroLabels": [
        13
      ],
      "factor": [
        "74",
        "0",
        "-1"
      ],
      "second": [
        "3609743213070865",
        "-325538134797636",
        "-106168918031462"
      ],
      "cNumerator": "106168918031462"
    },
    {
      "k": 13,
      "j": 782,
      "x": "33cf3303f9dc0f300f033fd0",
      "y": "3cc30ccfc0623f0cfc0fcc02f",
      "zero": "30000000",
      "counts": [
        25,
        26
      ],
      "zeroLabels": [
        13
      ],
      "factor": [
        "74",
        "0",
        "-1"
      ],
      "second": [
        "134283004364511",
        "-6324353081308",
        "-3949500128402"
      ],
      "cNumerator": "3949500128402"
    },
    {
      "k": 13,
      "j": 1713,
      "x": "33cf3303c4c003300fff3fd0",
      "y": "3cc30ccfc3b3ffccfc000c02f",
      "zero": "30000000",
      "counts": [
        23,
        26
      ],
      "zeroLabels": [
        13
      ],
      "factor": [
        "74",
        "0",
        "-1"
      ],
      "second": [
        "576047",
        "0",
        "-26206"
      ],
      "cNumerator": "26206"
    },
    {
      "k": 26,
      "j": 13,
      "x": "33cf3303c4c003300fff3fd0",
      "y": "3cc30ccfc383ffccfc000c02f",
      "zero": "300000030000000",
      "counts": [
        23,
        25
      ],
      "zeroLabels": [
        13,
        26
      ],
      "factor": [
        "40",
        "0",
        "-3"
      ],
      "second": [
        "74",
        "0",
        "-1"
      ],
      "cNumerator": "3"
    },
    {
      "k": 39,
      "j": 1862,
      "x": "33c3f313f1d7f532ef003e00",
      "y": "3cc300cec0e280acd10ffc1ff",
      "zero": "c00000000000000000000",
      "counts": [
        28,
        28
      ],
      "zeroLabels": [
        39
      ],
      "factor": [
        "132",
        "-7",
        "-1"
      ],
      "second": [
        "36",
        "3",
        "-1"
      ],
      "cNumerator": "1"
    }
  ],
  "checks": 32413220,
  "calls": 468359,
  "jetChecks": 882,
  "carrier": [
    51,
    98,
    47,
    2225
  ]
}
```

## Reproduction

Exact BigInt function executed with the input extracted from R247's literal data array; input is also embedded here. Run in JavaScript (Node or equivalent). No floating-point geometry or external source changes.

```javascript
function sweep(data){
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a),nz=a=>a.some(Boolean),sg=x=>x>0n?1:x<0n?-1:0,scale=(a,c)=>a.map(x=>x*c),norm=(a,un=false)=>{let g=a.reduce(gcd,0n);return g?a.map(x=>x/(un&&a.find(Boolean)<0n?-g:g)):a},sub=(a,b)=>a.map((x,i)=>x-b[i]),unique=xs=>[...new Map(xs.filter(nz).map(x=>{let y=norm(x,true);return [y.join(),y]})).values()];
 let P=[],G=[],idx=new Map(),tag=Array(47).fill(0n),N=data.map(e=>e.normal.map(BigInt));function id(p){p=norm(p.map(BigInt));let k=p.join();if(!idx.has(k)){idx.set(k,P.length);P.push(p)}return idx.get(k)}
 for(let [k,e] of data.entries()){let parts=e.normal.join()==="51,2,-1"?[[["1","9","69"],["3","17","187"]],[["2","5","112"],["1","0","51"]]]:e.normal.join()==="17,-1,0"?[[["0","0","1"],["1","17","391"]],[["1","17","69"],["1","17","22"]]]:[e.endpoints];for(let [a,b] of parts){let u=id(a),v=id(b);if(dot(N[k],P[u])||dot(N[k],P[v])||u===v||!nz(cross(P[u],P[v])))throw Error("incidence");for(let [i,j] of [[u,v],[v,u]]){let bit=1n<<BigInt(G.length);G.push([i,j,bit]);tag[k]|=bit}}}
 if(P.length!==51||G.length!==98)throw Error("carrier");
 const ALL=(1n<<98n)-1n,canon=(a,b)=>a<b?[a,b]:[b,a],lin=G.map(([u,v])=>[P[u],sub(P[v],P[u])]),prim=unique(lin.map(rs=>rs.find(nz))),raw=[];
 function mask(rows,vs){let a=0n,b=0n;for(let i=0;i<rows.length;i++){let s=0;outer:for(let r of rows[i])for(let v of vs){s=sg(dot(r,v));if(s)break outer}if(s>0)a|=G[i][2];if(s<0)b|=G[i][2]}return canon(a,b)}
 for(let i=0;i<prim.length;i++)for(let j=i+1;j<prim.length;j++)raw.push(cross(prim[i],prim[j]));
 let bank=new Map();function add(rows,vs){let [a,b]=mask(rows,vs),key=a+","+b;let old=bank.get(key);if(!old||!old.vs.some(v=>v[2])&&vs.some(v=>v[2]))bank.set(key,{a,b,vs})}
 const first=lin.map(rs=>[rs.find(nz)]);for(let v of unique(raw))for(let r of prim)if(!dot(v,r)){let w=cross(v,r);for(let x of [-1n,1n])for(let y of [-1n,1n])add(first,[v,scale(w,x),scale(r,y)])}
 for(let r of prim){let cuts=unique(lin.map(rs=>{let s=rs.find(x=>nz(cross(r,x)));return s?cross(r,s):[0n,0n,0n]}));for(let v of cuts){let w=cross(r,v);add(lin,[v]);add(lin,[v,w]);add(lin,[v,scale(w,-1n)])}}
 const S=N.map(n=>mask(lin,[n])),ordered=[...new Map([...S,...[...bank.values()].map(({a,b})=>[a,b])].map(([a,b])=>[a+","+b,[a,b]])).values()];if(bank.size!==2225||ordered.length!==2225)throw Error("bank");
 let cc=new Map(),memo=Array.from({length:6},()=>new Map()),checks=0,calls=0;function count(s){let n=cc.get(s);if(n!==undefined)return n;n=0;for(let t of tag)if(t&s)n++;if(cc.size<500000)cc.set(s,n);return n}
 function can(s,d){calls++;let c=count(s);if(c>2**d-1)return false;if(c<=d)return true;if(memo[d].has(s))return memo[d].get(s);let lib=c===2**d-1?S:ordered,cap=2**(d-1)-1;for(let [a,b] of lib){checks++;let x=a&s,y=b&s,cx=count(x),cy=count(y);if(cx>cap||cy>cap)continue;if(cx<cy)[x,y]=[y,x];if(can(x,d-1)&&can(y,d-1)){memo[d].set(s,true);return true}}memo[d].set(s,false);return false}
 function materialize(vs){let m=1n;for(let v of vs){for(let r of [...lin.flat(),[0n,0n,1n]]){let x=abs(dot(v,r));if(x>m)m=x}}let t=2n*m+2n,q=[0n,0n,0n];for(let v of vs)q=q.map((x,i)=>x*t+v[i]);return norm(q)}
 let rows=[],global=new Set(),surv=[],pairs=0,jetChecks=0,monic=new Set();for(let k=0;k<N.length;k++){let [a,b]=S[k],local=new Set(),direct=0,recursive=0,pass=0;for(let j=0;j<ordered.length;j++){let [c,d]=ordered[j],[x,y]=canon((a&c)|(b&d),(a&d)|(b&c));pairs++;if((x|y)&tag[k])throw Error("zero factor");let key=x+","+y;if(local.has(key))continue;local.add(key);global.add(key);if(count(x)>31||count(y)>31)direct++;else if(!can(x,5)||!can(y,5))recursive++;else{pass++;let vs=bank.get(c+","+d).vs,q=materialize(vs),n=N[k],qmask=mask(lin,[q]);if(qmask[0]!==c||qmask[1]!==d)throw Error("factor witness");
 let A=0n,B=0n;for(let [u,v,bit] of G){let p=P[u],h=sub(P[v],p),np=dot(n,p),nh=dot(n,h),qp=dot(q,p),qh=dot(q,h),s=sg([np*qp,np*qh+nh*qp,nh*qh].find(Boolean)||0n);if(s>0)A|=bit;if(s<0)B|=bit;jetChecks++}let [X,Y]=canon(A,B);if(X!==x||Y!==y)throw Error("product witness");
 if(n[2]*q[2])monic.add(key);let z=ALL^(x|y),labels=tag.flatMap((t,i)=>t&z?[i]:[]);surv.push({k,j,x:x.toString(16),y:y.toString(16),zero:z.toString(16),counts:[count(x),count(y)],zeroLabels:labels,factor:n.map(String),second:q.map(String),cNumerator:String(n[2]*q[2])})}}rows.push({k,n:N[k].map(String),distinct:local.size,direct,recursive,pass});if(direct+recursive+pass!==local.size)throw Error("partition")}
 let totals=Object.fromEntries(["distinct","direct","recursive","pass"].map(k=>[k,rows.reduce((s,r)=>s+r[k],0)]));return {pairs,globalDistinct:global.size,globalPass:new Set(surv.map(r=>r.x+","+r.y)).size,monicWitnessMasks:monic.size,totals,rows,survivors:surv,checks,calls,jetChecks,carrier:[P.length,G.length,tag.length,ordered.length]};
}
const data=[{"normal":["187","12","-1"],"segments":9,"endpoints":[["0","1","12"],["1","17","391"]]},{"normal":["204","11","-1"],"segments":9,"endpoints":[["0","1","11"],["1","17","391"]]},{"normal":["5","-2","0"],"segments":51,"endpoints":[["2","5","73"],["2","5","5"]]},{"normal":["9","-1","0"],"segments":4,"endpoints":[["1","9","74"],["1","9","69"]]},{"normal":["85","7","-2"],"segments":10,"endpoints":[["1","9","74"],["3","17","187"]]},{"normal":["51","2","-1"],"segments":9,"endpoints":[["1","9","69"],["1","0","51"]]},{"normal":["0","1","-1"],"segments":2,"endpoints":[["2","5","5"],["1","0","0"]]},{"normal":["34","1","-1"],"segments":7,"endpoints":[["2","5","73"],["1","0","34"]]},{"normal":["187","20","-9"],"segments":5,"endpoints":[["6","15","158"],["1","1","23"]]},{"normal":["68","1","-3"],"segments":8,"endpoints":[["2","5","47"],["3","0","68"]]},{"normal":["176","22","-9"],"segments":4,"endpoints":[["6","15","154"],["19","28","440"]]},{"normal":["22","0","-1"],"segments":47,"endpoints":[["0","1","0"],["1","17","22"]]},{"normal":["61","0","-1"],"segments":78,"endpoints":[["0","1","0"],["1","17","61"]]},{"normal":["74","0","-1"],"segments":14,"endpoints":[["1","9","74"],["1","4","74"]]},{"normal":["126","0","-1"],"segments":103,"endpoints":[["0","1","0"],["1","30","126"]]},{"normal":["4","-1","0"],"segments":35,"endpoints":[["1","4","152"],["1","4","74"]]},{"normal":["17","-1","0"],"segments":44,"endpoints":[["0","0","1"],["1","17","22"]]},{"normal":["156","-1","-1"],"segments":46,"endpoints":[["1","4","152"],["1","30","126"]]},{"normal":["69","0","-1"],"segments":16,"endpoints":[["1","17","69"],["1","9","69"]]},{"normal":["9","0","-1"],"segments":47,"endpoints":[["0","1","0"],["1","17","9"]]},{"normal":["235","0","-3"],"segments":84,"endpoints":[["0","1","0"],["3","77","235"]]},{"normal":["87","0","-1"],"segments":107,"endpoints":[["0","1","0"],["1","17","87"]]},{"normal":["104","-1","-1"],"segments":60,"endpoints":[["1","4","100"],["3","77","235"]]},{"normal":["38","0","-3"],"segments":57,"endpoints":[["0","1","0"],["3","40","38"]]},{"normal":["5","0","-2"],"segments":72,"endpoints":[["0","1","0"],["2","5","5"]]},{"normal":["39","-1","-1"],"segments":50,"endpoints":[["3","1","116"],["1","17","22"]]},{"normal":["40","0","-3"],"segments":63,"endpoints":[["0","1","0"],["3","38","40"]]},{"normal":["26","-1","-1"],"segments":39,"endpoints":[["2","5","47"],["3","53","25"]]},{"normal":["25","0","-3"],"segments":52,"endpoints":[["0","1","0"],["3","53","25"]]},{"normal":["83","0","-2"],"segments":69,"endpoints":[["0","1","0"],["2","34","83"]]},{"normal":["102","-7","-1"],"segments":14,"endpoints":[["1","4","74"],["3","17","187"]]},{"normal":["204","-11","1"],"segments":51,"endpoints":[["0","1","11"],["1","30","126"]]},{"normal":["395","0","-2"],"segments":119,"endpoints":[["0","1","0"],["2","73","395"]]},{"normal":["289","18","-1"],"segments":10,"endpoints":[["0","1","18"],["1","17","595"]]},{"normal":["66","2","-1"],"segments":11,"endpoints":[["1","4","74"],["1","0","66"]]},{"normal":["132","5","-1"],"segments":16,"endpoints":[["1","17","217"],["1","0","132"]]},{"normal":["44","1","-1"],"segments":9,"endpoints":[["1","17","61"],["1","11","55"]]},{"normal":["88","3","-1"],"segments":7,"endpoints":[["1","4","100"],["1","0","88"]]},{"normal":["88","7","-3"],"segments":5,"endpoints":[["1","17","69"],["1","11","55"]]},{"normal":["132","-7","-1"],"segments":14,"endpoints":[["1","9","69"],["1","11","55"]]},{"normal":["153","8","-1"],"segments":7,"endpoints":[["1","9","225"],["1","0","153"]]},{"normal":["153","5","-4"],"segments":1,"endpoints":[["3","1","116"],["4","0","153"]]},{"normal":["117","-2","-2"],"segments":42,"endpoints":[["2","5","112"],["2","34","83"]]},{"normal":["198","8","-1"],"segments":5,"endpoints":[["1","4","230"],["1","0","198"]]},{"normal":["198","5","-4"],"segments":11,"endpoints":[["2","8","109"],["2","0","99"]]},{"normal":["306","17","-1"],"segments":8,"endpoints":[["1","17","595"],["1","0","306"]]},{"normal":["234","-1","-1"],"segments":43,"endpoints":[["1","4","230"],["2","73","395"]]}];
console.log(JSON.stringify(sweep(data),null,2));
```

## Next

The seven global surviving root masks must be tested against stronger necessary observations (in particular actual zero-event/support-label ownership and exact suffix tree constraints beyond the optimistic capacity recurrence). Retain all seven until excluded by an actual proof; a witness of a product is not a successful depth-six tree. Continue the six single-mixed no-zero families separately, then strict-pencil endpoint zeros with no identically zero germ. Unrestricted mother budget remains 1 <= K6 <= 2. No Activity association or independent review established.
