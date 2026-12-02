# R1160A — all-height support-two Pareto filtration, 7 <= H <= 10^6

Author: EM-DVR-DEBB5E, existing Activity RA-F4BCAF5C06964965C91555CF. Date 2026-12-03 (+0800). PORTABLE, author-checked conditional finite theorem using the frozen external Gaussian rational-turn carrier; no native BRC calculation, no assertion of new native plane, formal CLAIM, Result, independent review or mathematical admission. Mother EM-OBJ-1160-GREGORY-MACHIN-DISCRETE-WINDING. The exact formal publication TP2-5921B8980D65DE72B6E5 is provenance only. No change to its owner.

## Frozen inputs and credit
- 49c4cee4e4bb5f26121f89c3125a43e003fe1f7d:research_notes/driver/2026-12-02_portfolio_e37119_rotation2/winding.md (blob 1d0c07de9c4fa2e9baf24483f9add8f5c65e53cd), four fixed-height frontiers and explicit open intermediate-height question.
- Same commit:research_notes/GREGORY_MACHIN_RATIONAL_DIRECTION_GENERATOR_H1M_PARETO_20260904.md (blob fbf3e9d97a36b874e810b5781fe9a91752f134ae), EM-FREE-B2817C Gaussian seed completeness and complement dominance.
- Same commit:research_notes/portable_direct/2026-12-02_r1_r1160a_exact_octant_pareto_a544ba41.md (blob 1b2894ff9c1d732a3539a6f45a50f109bcd145c6), EM-DIRECT-0C386E exact lift, certified cost and earlier eight-height census. Exact grid code at 626af9b729553cda2a57188cdb6ff05f95affcbe:research_notes/portable_direct/2026-12-02_r1_r1160a_winding_certified_pareto_a544ba41.js. Retain their original credits and the previous cross-power reduction at 2b0567d947a66e94b15f18153e5211fc5601f9e9. No priority claim for individual Machin identities.
- Reserve 49c4cee4e4bb5f26121f89c3125a43e003fe1f7d and start bb00f39ad981db84a8241f146104e09936f69051 were exact readbacks. Start 2026-12-02T22:03:13.910Z. Prior queue receipt dvr-queue-6bd6aafa SUCCEEDED; prior own-session recovery terminal requests checked.

## Theorem (relative to the frozen generator and complement-domination lemmas)
For each integer H in [7,10^6], strict primitive atoms 0<a<b<=H, support exactly two distinct atoms with nonzero integral coefficients, minimize the two original resources B=bitlen(b1)+bitlen(b2), mu=sum 1/log10(b/a). The endpoint target and principal unit-lift target have identical Pareto atom-pair sets at EVERY such H. No temporary frontier point enters and subsequently leaves. The frontier at height H is the prefix of the final nine pairs containing all rows with activation height <= H:

| activation H | pair | B | principal coefficients in listed atom order |
|---:|---|---:|---|
| 3 | 1/3,1/2 | 4 | 1,1 |
| 7 | 1/7,1/3 | 5 | 1,2 |
| 11 | 1/7,2/11 | 7 | 3,2 |
| 79 | 3/79,1/7 | 10 | 2,5 |
| 239 | 1/239,1/5 | 11 | -1,4 |
| 239 | 1/239,9/46 | 14 | 3,4 |
| 278 | 3/79,29/278 | 16 | 7,5 |
| 22049 | 3/79,1457/22049 | 22 | 12,5 |
| 873121 | 24478/873121,3/79 | 27 | 5,17 |

The first Euler pair activates at 3; the theorem begins at 7, so this is not a certification for all smaller H. Relative to the previous fixed boxes, the new information is simultaneous coverage of 999,994 integer heights, precise entry thresholds and the absence of transient Pareto points. 2,790 nonprincipal cross-power endpoint pairs are present at H=10^6 but none contributes to either Pareto frontier at any H>=7.

## Proof and finite certificate
For Hmax=10^6, the frozen primitive root norm completeness theorem restricts unequal-power pairs to M<sqrt(2)Hmax. Enumerate all coprime strict positive odd-norm roots with non-perfect-power M, then all powers up to M^k<=2Hmax^2 and both ramified branches; fold exactly, retain denominators <=Hmax. The inherited octant lifting formula gives primitive signed kernel (c1,c2) and integer lift J; feasible iff J odd and principal iff |J|=1. Choose signed endpoint scaling J mod 8 in {-3,-1,1,3}. No angular numerical evaluation. Same-power complements except Euler are dominated by Hutton at every H>=7 by the cited lemma; include both Euler and Hutton explicitly. Hutton also appears in generated unequal powers; deduplicate identical unordered pair. No claim for different resources or larger support.

Every candidate has exact activation height max(b1,b2); cost and bits do not depend on H. Thus sorting the entire finite candidate population by activation height and processing each group simultaneously is complete for every smaller box. For each of two modes and each bit bucket retain its least cost among arrived candidates. A strictly dominated candidate in its own bit bucket can never become useful later (its dominator remains available). Any different candidate with overlapping exact interval is recorded as ambiguous; do not infer a winner from approximations. Since the observed ambiguity count is zero, the per-bucket minimum is exact. Scan buckets in increasing B, retaining a point iff its cost is strictly smaller than every cheaper-bit minimum. If no bucket changes at a height, the entire frontier is unchanged; between activation heights no candidate enters. This proves the all-height reduction without separately running nearly a million censuses. At each changed height the two frontiers are compared as sets in bit order. All comparisons use the predecessor's outward 2^64 grid for C=mu/ln(10): normalize b/a by powers of two, evaluate the 24-term geometric-integral log expansion with floor/ceil bounds, pay the omitted tail by one unit (18Q<392*3^49), and invert positive bounds outward. Thus every recorded strict comparison is rigorous. The enumeration uses exact BigInt coordinates, exact safe integer indices and norm-bound adjustment; only the initial approximate square root is corrected by exact inequalities.

Actual execution: 624650 cross-power pairs, 259956 endpoint-feasible, 257166 principal, 259958 events including two explicit seeds (one duplicate), 521697 comparisons, 109 changed bucket-height observations >=7, 139/113 endpoint/principal bucket updates (including initial insertions), zero overlapping distinct comparison intervals, zero mismatching Pareto sets. Seven height groups change the frontier, including the initial H=7 observation, and H=239 contributes two points. No later point displaces an earlier frontier point.

## Reproducible checker
Invoke scan() in ordinary JS. Compare complete deterministic JSON with the result block. The code below is the actual implementation executed, an adaptation of the cited frozen generator and interval checker with a new activation-event sweep; no independent review claimed.

```javascript
function scan(){
const H=1000000,Q=1n<<64n,N=2n*BigInt(H)**2n,ceil=(x,y)=>(x+y-1n)/y,abs=x=>x<0n?-x:x,bit=x=>x.toString(2).length;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
function oct(x,y){for(let j=0;j<4;j++){if(x>0n&&y>=0n)return 2*j+(y>=x?1:0);[x,y]=[y,-x]}throw Error("zero")}
function lnpart(n,d){let lo=Q*n/d,hi=ceil(Q*n,d),n2=n*n,d2=d*d,L=0n,U=0n;for(let i=0;i<24;i++){let k=BigInt(2*i+1);L+=2n*lo/k;U+=ceil(2n*hi,k);lo=lo*n2/d2;hi=ceil(hi*n2,d2)}return [L,U+1n]}
if(!(18n*Q<392n*3n**49n))throw Error("tail");
const L2=lnpart(1n,3n);
function invlog(a,b){let j=bit(b)-bit(a),a2=a<<BigInt(j);if(a2>b){a2>>=1n;j--}let [l,u]=lnpart(b-a2,b+a2);l+=BigInt(j)*L2[0];u+=BigInt(j)*L2[1];if(l<=0n)throw Error("log");return [Q*Q/u,ceil(Q*Q,l)]}
let B=Math.floor(Math.SQRT2*H);while(BigInt(B+1)**2n<=N)B++;while(BigInt(B)**2n>N)B--;
const pp=new Uint8Array(B+1);for(let a=2;a*a<=B;a++)for(let n=a*a;n<=B;n*=a){pp[n]=1;if(n>B/a)break}
const events=[];let cross=0,ep=0,pr=0;
function offer(u,v,J,c1,c2){if(u.a*v.b>v.a*u.b){[u,v]=[v,u];[c1,c2]=[c2,c1]}events.push({u,v,height:Number(u.b>v.b?u.b:v.b),bits:bit(u.b)+bit(v.b),key:u.a+"/"+u.b+","+v.a+"/"+v.b,J,c:[c1,c2]})}
offer({a:1n,b:2n},{a:1n,b:3n},1,1,1);
offer({a:1n,b:3n},{a:1n,b:7n},1,2,1);
for(let b=2;b*b+1<=B;b++)for(let a=1;a<b&&a*a+b*b<=B;a++){
let M=a*a+b*b;if((M&1)===0||gcd(a,b)!==1||pp[M])continue;
let x=1n,y=0n,n=1n,k=0,q=0,atoms=[],A=BigInt(a),C=BigInt(b),m=BigInt(M);
while(n*m<=N){n*=m;k++;[x,y]=[x*C-y*A,x*A+y*C];let diff=(oct(x,y)-q%8+8)%8;if(diff>1)throw Error("step");q+=diff;
if(x*x+y*y!==n||x===0n||y===0n||abs(x)===abs(y))throw Error("root invariant");
for(let e=0;e<=1;e++){let X=e?x-y:x,Y=e?x+y:y,aq=q+e;if(aq%8!==oct(X,Y))throw Error("octant");let U=abs(X),V=abs(Y),aa=U<V?U:V,bb=U<V?V:U;if(bb>BigInt(H))continue;atoms.push({a:aa,b:bb,t:aq%2?-k:k,j:aq%2?aq+1-e:e-aq,k})}}
for(let i=0;i<atoms.length;i++)for(let j=i+1;j<atoms.length;j++){let u=atoms[i],v=atoms[j];if(u.k===v.k)continue;cross++;let d=gcd(u.k,v.k),c1=v.t/d,c2=-u.t/d,J=c1*u.j+c2*v.j;if(J%2===0)continue;ep++;if(Math.abs(J)===1)pr++;let z=(J%8+8)%8,lambda=z>4?z-8:z;offer(u,v,lambda*J,lambda*c1,lambda*c2)}
}
events.sort((a,b)=>a.height-b.height||a.bits-b.bits||a.key.localeCompare(b.key));
const best=[new Map(),new Map()];let records=0,comparisons=0,amb=[],changes=[],distinct=[],old=["",""],updates=[0,0];
function interval(p){if(!p.l){let [l,h]=invlog(p.u.a,p.u.b),[l2,h2]=invlog(p.v.a,p.v.b);p.l=l+l2;p.h=h+h2}return p}
function strict(a,b){comparisons++;if(a.key===b.key)return 0;interval(a);interval(b);if(a.h<b.l)return -1;if(b.h<a.l)return 1;amb.push([a.height,a.key,b.height,b.key]);return null}
function frontier(m){let out=[],prev=null;for(let b of [...m.keys()].sort((a,b)=>a-b)){let v=m.get(b);if(!prev||strict(v,prev)===-1){out.push(v);prev=v}}return out}
function report(p){interval(p);return {height:p.height,bits:p.bits,atoms:p.key,J:p.J,c:p.c,L:p.l.toString(),U:p.h.toString()}}
for(let i=0;i<events.length;){let height=events[i].height,j=i,changed=false;while(j<events.length&&events[j].height===height){let p=events[j++];for(let mode=0;mode<2;mode++){if(mode&&p.J!==1)continue;let prior=best[mode].get(p.bits);if(!prior||strict(p,prior)===-1){best[mode].set(p.bits,p);updates[mode]++;changed=true}}}
if(changed&&height>=7){let F=best.map(frontier),keys=F.map(f=>f.map(x=>x.key).join(";"));if(keys[0]!==old[0]||keys[1]!==old[1]){changes.push({height,endpoint:F[0].map(report),principal:F[1].map(report)});old=keys}if(keys[0]!==keys[1])distinct.push(height);records++}i=j}
return {H,B,cross,ep,pr,events:events.length,records,updates,comparisons,amb,distinct,changes};
}
```

## Exact output
```json
{
  "H": 1000000,
  "B": 1414213,
  "cross": 624650,
  "ep": 259956,
  "pr": 257166,
  "events": 259958,
  "records": 109,
  "updates": [
    139,
    113
  ],
  "comparisons": 521697,
  "amb": [],
  "distinct": [],
  "changes": [
    {
      "height": 7,
      "endpoint": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        }
      ],
      "principal": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        }
      ]
    },
    {
      "height": 11,
      "endpoint": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        }
      ],
      "principal": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        }
      ]
    },
    {
      "height": 79,
      "endpoint": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        }
      ],
      "principal": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        }
      ]
    },
    {
      "height": 239,
      "endpoint": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        },
        {
          "height": 239,
          "bits": 11,
          "atoms": "1/239,1/5",
          "J": 1,
          "c": [
            -1,
            4
          ],
          "L": "14829974429155284147",
          "U": "14829974429155284189"
        },
        {
          "height": 239,
          "bits": 14,
          "atoms": "1/239,9/46",
          "J": 1,
          "c": [
            3,
            4
          ],
          "L": "14675560439036908700",
          "U": "14675560439036908741"
        }
      ],
      "principal": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        },
        {
          "height": 239,
          "bits": 11,
          "atoms": "1/239,1/5",
          "J": 1,
          "c": [
            -1,
            4
          ],
          "L": "14829974429155284147",
          "U": "14829974429155284189"
        },
        {
          "height": 239,
          "bits": 14,
          "atoms": "1/239,9/46",
          "J": 1,
          "c": [
            3,
            4
          ],
          "L": "14675560439036908700",
          "U": "14675560439036908741"
        }
      ]
    },
    {
      "height": 278,
      "endpoint": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        },
        {
          "height": 239,
          "bits": 11,
          "atoms": "1/239,1/5",
          "J": 1,
          "c": [
            -1,
            4
          ],
          "L": "14829974429155284147",
          "U": "14829974429155284189"
        },
        {
          "height": 239,
          "bits": 14,
          "atoms": "1/239,9/46",
          "J": 1,
          "c": [
            3,
            4
          ],
          "L": "14675560439036908700",
          "U": "14675560439036908741"
        },
        {
          "height": 278,
          "bits": 16,
          "atoms": "3/79,29/278",
          "J": 1,
          "c": [
            7,
            5
          ],
          "L": "13800866547470099322",
          "U": "13800866547470099359"
        }
      ],
      "principal": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        },
        {
          "height": 239,
          "bits": 11,
          "atoms": "1/239,1/5",
          "J": 1,
          "c": [
            -1,
            4
          ],
          "L": "14829974429155284147",
          "U": "14829974429155284189"
        },
        {
          "height": 239,
          "bits": 14,
          "atoms": "1/239,9/46",
          "J": 1,
          "c": [
            3,
            4
          ],
          "L": "14675560439036908700",
          "U": "14675560439036908741"
        },
        {
          "height": 278,
          "bits": 16,
          "atoms": "3/79,29/278",
          "J": 1,
          "c": [
            7,
            5
          ],
          "L": "13800866547470099322",
          "U": "13800866547470099359"
        }
      ]
    },
    {
      "height": 22049,
      "endpoint": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        },
        {
          "height": 239,
          "bits": 11,
          "atoms": "1/239,1/5",
          "J": 1,
          "c": [
            -1,
            4
          ],
          "L": "14829974429155284147",
          "U": "14829974429155284189"
        },
        {
          "height": 239,
          "bits": 14,
          "atoms": "1/239,9/46",
          "J": 1,
          "c": [
            3,
            4
          ],
          "L": "14675560439036908700",
          "U": "14675560439036908741"
        },
        {
          "height": 278,
          "bits": 16,
          "atoms": "3/79,29/278",
          "J": 1,
          "c": [
            7,
            5
          ],
          "L": "13800866547470099322",
          "U": "13800866547470099359"
        },
        {
          "height": 22049,
          "bits": 22,
          "atoms": "3/79,1457/22049",
          "J": 1,
          "c": [
            12,
            5
          ],
          "L": "12429425109846329554",
          "U": "12429425109846329585"
        }
      ],
      "principal": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        },
        {
          "height": 239,
          "bits": 11,
          "atoms": "1/239,1/5",
          "J": 1,
          "c": [
            -1,
            4
          ],
          "L": "14829974429155284147",
          "U": "14829974429155284189"
        },
        {
          "height": 239,
          "bits": 14,
          "atoms": "1/239,9/46",
          "J": 1,
          "c": [
            3,
            4
          ],
          "L": "14675560439036908700",
          "U": "14675560439036908741"
        },
        {
          "height": 278,
          "bits": 16,
          "atoms": "3/79,29/278",
          "J": 1,
          "c": [
            7,
            5
          ],
          "L": "13800866547470099322",
          "U": "13800866547470099359"
        },
        {
          "height": 22049,
          "bits": 22,
          "atoms": "3/79,1457/22049",
          "J": 1,
          "c": [
            12,
            5
          ],
          "L": "12429425109846329554",
          "U": "12429425109846329585"
        }
      ]
    },
    {
      "height": 873121,
      "endpoint": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        },
        {
          "height": 239,
          "bits": 11,
          "atoms": "1/239,1/5",
          "J": 1,
          "c": [
            -1,
            4
          ],
          "L": "14829974429155284147",
          "U": "14829974429155284189"
        },
        {
          "height": 239,
          "bits": 14,
          "atoms": "1/239,9/46",
          "J": 1,
          "c": [
            3,
            4
          ],
          "L": "14675560439036908700",
          "U": "14675560439036908741"
        },
        {
          "height": 278,
          "bits": 16,
          "atoms": "3/79,29/278",
          "J": 1,
          "c": [
            7,
            5
          ],
          "L": "13800866547470099322",
          "U": "13800866547470099359"
        },
        {
          "height": 22049,
          "bits": 22,
          "atoms": "3/79,1457/22049",
          "J": 1,
          "c": [
            12,
            5
          ],
          "L": "12429425109846329554",
          "U": "12429425109846329585"
        },
        {
          "height": 873121,
          "bits": 27,
          "atoms": "24478/873121,3/79",
          "J": 1,
          "c": [
            5,
            17
          ],
          "L": "10800704863903245197",
          "U": "10800704863903245225"
        }
      ],
      "principal": [
        {
          "height": 3,
          "bits": 4,
          "atoms": "1/3,1/2",
          "J": 1,
          "c": [
            1,
            1
          ],
          "L": "43403976255125223095",
          "U": "43403976255125223206"
        },
        {
          "height": 7,
          "bits": 5,
          "atoms": "1/7,1/3",
          "J": 1,
          "c": [
            1,
            2
          ],
          "L": "26270701261034938910",
          "U": "26270701261034938981"
        },
        {
          "height": 11,
          "bits": 7,
          "atoms": "1/7,2/11",
          "J": 1,
          "c": [
            3,
            2
          ],
          "L": "20300554672619109654",
          "U": "20300554672619109706"
        },
        {
          "height": 79,
          "bits": 10,
          "atoms": "3/79,1/7",
          "J": 1,
          "c": [
            2,
            5
          ],
          "L": "15119516244474616388",
          "U": "15119516244474616425"
        },
        {
          "height": 239,
          "bits": 11,
          "atoms": "1/239,1/5",
          "J": 1,
          "c": [
            -1,
            4
          ],
          "L": "14829974429155284147",
          "U": "14829974429155284189"
        },
        {
          "height": 239,
          "bits": 14,
          "atoms": "1/239,9/46",
          "J": 1,
          "c": [
            3,
            4
          ],
          "L": "14675560439036908700",
          "U": "14675560439036908741"
        },
        {
          "height": 278,
          "bits": 16,
          "atoms": "3/79,29/278",
          "J": 1,
          "c": [
            7,
            5
          ],
          "L": "13800866547470099322",
          "U": "13800866547470099359"
        },
        {
          "height": 22049,
          "bits": 22,
          "atoms": "3/79,1457/22049",
          "J": 1,
          "c": [
            12,
            5
          ],
          "L": "12429425109846329554",
          "U": "12429425109846329585"
        },
        {
          "height": 873121,
          "bits": 27,
          "atoms": "24478/873121,3/79",
          "J": 1,
          "c": [
            5,
            17
          ],
          "L": "10800704863903245197",
          "U": "10800704863903245225"
        }
      ]
    }
  ]
}
```

## Next
The unbounded-height equality of the two Pareto filtrations remains open. For a future slot, investigate an arithmetic dominance condition for winding |J|>1 or a support-three exact candidate generator. This result does not establish that all future height thresholds are governed by norm five. No task publication or formal Result admission in this portable unit.
