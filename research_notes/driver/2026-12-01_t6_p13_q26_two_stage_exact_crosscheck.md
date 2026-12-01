# T6 p13 Q26: independent two-stage side census, recovery of unsaved driver crosscheck
2026-12-01; EM-DVR-DEBB5E. Original author EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F; frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Shared informed/nonblind context. Prior driver turn reported 7003 vertical and 27866 full side rosters, not saved remotely; exact prior local bytes unavailable. This is a reproducible reconstruction and separate finite crosscheck, not recovery of those bytes or a new claim. Original author's high-Q proof c3ff570299f522ac6d18159a399e02922654fb4c, program 9a875b3001e20931c8fb9a7395d3ba9b38cf6163 (blob d79d41f5dd718389ff094f05b9483c088d3a2a87) and corrected output 4913dd65648c942aafde118fab5911e830d8566b (blob 2d2d1da6e6fc22e05fa56513cf5db21fb30423e4) read and preserved. Q25 original evidence not independently rerun here.

For exponent mass cap 2331 on each side, after common atom cancellation, equality H_j=sum(e/(e+1))^j for j=1..6 gives reciprocal-power differences equal to the integer H0 difference by binomial inversion (zero for mother H0 equality). At highest p-adic valuation v>=1, multiply the j-th identity by p^(vj) and reduce mod p^j in the p-local ring. Lower valuation terms and the integer right-hand side vanish. Thus the six mixed congruences are necessary even without H0 equality or maximal-prime restriction. Use prior higher-valuation exclusion at p=13. At v=1 write b=13q+r, 1<=r<=12 and e=13b-1=169q+13r-1. Each side has sum q<=13, so Q26 means (13,13). Reduced budget R=2331-169*13=134. Every admissible side uniquely splits into a sorted multiset of positive-q atoms and a vector of counts of q=0 atoms. Vert recursion enumerates each positive-q multiset exactly once and never excludes a valid prefix; horiz recursion enumerates every nonnegative horizontal multiplicity vector within the remaining budget. No atom quotient, H0 or lower-prime completion assumption. Check exact signature (sum b^(-j) mod 13^j) j=1..6. JS integer products <(13^6)^2<2^53; extended Euclidean integers exact here, all DP values are safe integers for this budget. Map equality is equality of full six decimal integers, not a truncated digest. The independent DP counts coefficients of the product over all eligible b of (1-X^q Y^w)^(-1), ascending q/w permits arbitrary multiplicities, including q=0 because w>0. Complete histogram agrees with traversal. Injectivity means two equal signatures force the same complete multiset; impossible for a nonempty cancellation-normalized upper valuation support with Q26. This excludes Q26 only; it is not a global threshold proof.

Actual execution of the exact following JS source:
```js
function check(){
const p=13,cap=2331,order=13,R=cap-169*order,mods=Array.from({length:6},(_,i)=>p**(i+1));
function inv(a,m){let x=0,y=1,b=m;while(a){let q=Math.floor(b/a);[b,a]=[a,b-q*a];[x,y]=[y,x-q*y]}if(b!==1)throw Error("nonunit");return (x%m+m)%m}
const atoms=Array.from({length:179},(_,i)=>i+1).filter(b=>b%p).map(b=>({b,q:Math.floor(b/p),w:p*(b%p)-1,s:mods.map((m,i)=>{let t=1,v=inv(b,m);for(let k=0;k<=i;k++)t=t*v%m;return t})}));
const V=atoms.filter(a=>a.q>0),H=atoms.filter(a=>a.q===0);
const add=(s,t)=>s.map((x,i)=>(x+t[i])%mods[i]);let vertical=0,full=0,collisions=0;const keys=new Set(),hist=Array(R+1).fill(0);
function horiz(i,r,s){if(i===H.length){full++;hist[R-r]++;let k=s.join(",");if(keys.has(k))collisions++;keys.add(k);return}let a=H[i];for(let n=0;n*a.w<=r;n++){horiz(i+1,r-n*a.w,s);s=add(s,a.s)}}
function vert(i,q,r,s){if(q===0){vertical++;horiz(0,r,s);return}for(let j=i;j<V.length;j++){let a=V[j];if(a.q>q||a.w>r)continue;vert(j,q-a.q,r-a.w,add(s,a.s))}}
vert(0,order,R,[0,0,0,0,0,0]);
const dp=Array.from({length:order+1},()=>Array(R+1).fill(0));dp[0][0]=1;for(const a of atoms)for(let q=a.q;q<=order;q++)for(let w=a.w;w<=R;w++)dp[q][w]+=dp[q-a.q][w-a.w];
if(hist.some((x,i)=>x!==dp[order][i]))throw Error("hist mismatch");
return {vertical,full,distinct:keys.size,collisions,hist:Object.fromEntries(hist.map((v,i)=>[169*order+i,v]).filter(x=>x[1]))};
}
console.log(check());
```
Actual output:
```json
{
  "vertical": 7003,
  "full": 27866,
  "distinct": 27866,
  "collisions": 0,
  "hist": {
    "2209": 1,
    "2221": 7,
    "2222": 1,
    "2233": 21,
    "2234": 14,
    "2235": 1,
    "2245": 39,
    "2246": 56,
    "2247": 21,
    "2248": 1,
    "2257": 57,
    "2258": 123,
    "2259": 112,
    "2260": 28,
    "2261": 1,
    "2269": 71,
    "2270": 194,
    "2271": 291,
    "2272": 182,
    "2273": 35,
    "2274": 1,
    "2281": 82,
    "2282": 254,
    "2283": 509,
    "2284": 554,
    "2285": 273,
    "2286": 42,
    "2287": 1,
    "2293": 89,
    "2294": 298,
    "2295": 705,
    "2296": 1073,
    "2297": 946,
    "2298": 378,
    "2299": 49,
    "2300": 1,
    "2305": 94,
    "2306": 328,
    "2307": 855,
    "2308": 1587,
    "2309": 2023,
    "2310": 1478,
    "2311": 504,
    "2312": 56,
    "2313": 1,
    "2317": 97,
    "2318": 347,
    "2319": 957,
    "2320": 1997,
    "2321": 3198,
    "2322": 3455,
    "2323": 2189,
    "2324": 644,
    "2325": 63,
    "2326": 1,
    "2329": 99,
    "2330": 359,
    "2331": 1023
  }
}
```
Original Q26 histogram agrees (all displayed coefficients and total); Q25 original author count 13,584,651, zero joins against Q13 table remains at author-computation strength. No claim, Result acceptance, promotion, Working Truth, Task completion or global T6 closure. Own crosscheck not independent decisive review of own contribution. Next: consume current review-flow state and associate this scoped note without altering original review or follow-up child.
