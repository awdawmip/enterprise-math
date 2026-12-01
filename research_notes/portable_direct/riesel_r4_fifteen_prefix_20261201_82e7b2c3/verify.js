// R4 budget 15: exact finite incidence and rational capacity proof replay.
// Pure ECMAScript; no external deps. Counts on inherited exponent observer only.
function solve(reverse=false) {
const H=[0,1,3,6,9,10,15,16,21,30,31,33,36,45,48,49,51,54,55,63,64,66,69,70,75,76,78,79,84,85,90,91,93,96,99,100];
const gs=[1,3,5,7,15,21,35,105],lo0=[16,33,25,28,45,42,35,105],lo1=[17,33,25,28,45,42,35,105];
const gcd=(a,b)=>b?gcd(b,a%b):a, lcm=(a,b)=>a/gcd(a,b)*b;
const bg=(a,b)=>b?bg(b,a%b):a<0n?-a:a;
function F(a,b=1){a=BigInt(a);b=BigInt(b);let g=bg(a,b);return [a/g,b/g]}
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],max=(a,b)=>cmp(a,b)>=0n?a:b,fmt=a=>a.join("/");
const arr=n=>{let a=Array.from({length:n},(_,i)=>i);return reverse?a.reverse():a}, pop=m=>(m&1)+((m>>1)&1);
const check=(x,m)=>{if(!x)throw Error(m)};
const phi=new Map();function C(d){if(!phi.has(d)){let n=(1n<<BigInt(d))-1n;for(let j=1;j<d;j++)if(d%j===0)n/=C(j);phi.set(d,n)}return phi.get(d)}
function prime(q){for(let p=2n;p*p<=q;p++)if(q%p===0n)return false;return q>=2n}
for(const [d,ps] of [[33,[599479n]],[66,[67n,20857n]],[72,[433n,38737n]],[108,[246241n,279073n]],[80,[4278255361n]]]){check(ps.every(prime)&&ps.reduce((a,b)=>a*b,1n)===C(d),"inventory "+d)}
function geom(eps,wm,r,y){let single=eps!==null,L=315;if(single&&r)L=lcm(L,18);if(single&&y)L=lcm(L,27);
const R=arr(L).filter(x=>{let u=single?eps+2*x:x;return H.includes(u%105)&&!((wm&1)&&u%9===4)&&!((wm&2)&&u%9===1)&&!(r&&u%36===34)&&!(y&&u%54===34)});
return {L,R,norm:single?L/105:L/105*36}}
function mass(geo,t){let {L,R,norm}=geo,g=gcd(t,L),cnt=Array(g).fill(0);for(const x of R)cnt[x%g]++;return F(Math.max(...cnt)*g,t*norm)}
function caps(geo,single,exclude33){let {L,R,norm}=geo,out=[F(0),F(0)];
for(const g of arr(L+1).filter(g=>g>0&&L%g===0)){
let lo=(single?lo1:lo0)[gs.indexOf(gcd(g,105))];for(const sh of [0,1]){let t=g;while(t<lo||gcd(t,L)!==g||Number(gcd(t,143)>1)!==sh||single&&[20,27].includes(t)||exclude33&&t===33)t+=g;
out[sh]=max(out[sh],mass(geo,t))}}
return out}
let total=0,records=[],mins={both:null,even:null,odd:null};
for(const eps of [null,0,1])for(const wm of arr(4))for(const r of arr(eps===0?2:1))for(const y of arr(eps===0?2:1)){
let single=eps!==null,geo=geom(eps,wm,r,y),C=caps(geo,single,!single),best=null,arg=null;
for(const j of arr(single?6:4))for(const k of arr(single?6:3))for(const z of arr(single?2:1))for(const c of arr(single?1:4)){
let rem=(single?14:15)-j-k-pop(wm)-r-y-z-c;if(rem<0)continue;
const D=F((11-j)*(13-k),143),need=mul(F(geo.R.length,geo.norm),D);
const U=max(mul(C[0],D),C[1]),Z=z?mul(mass(geo,20),D):F(0),T=c?mul(mass(geo,33),F(c)):F(0);
const gap=sub(need,add(add(mul(U,F(rem)),Z),T));total++;
if(best===null||cmp(gap,best)<0n){best=gap;arg=[j,k,z,c]}}
check(best!==null&&cmp(best,F(0))>0n,"nonpositive gap "+[eps,wm,r,y]);
const key=eps===null?"both":eps===0?"even":"odd";if(mins[key]===null||cmp(best,mins[key])<0n)mins[key]=best;
records.push({eps,wm,r,y,L:geo.L,residual:geo.R.length,capCoprime:fmt(C[0]),capShared:fmt(C[1]),gap:fmt(best),arg});
}
const shared=[];for(let j=0;j<=10;j++)for(let z=0;z<=3;z++){let rem=13-j-z;if(rem<0)continue;let D=F(11-j,11);let U=add(add(F(j,11),mul(mul(D,F(z)),F(5,52))),mul(F(rem),max(mul(D,F(1,13)),F(1,22))));if(cmp(U,F(1))>=0n)shared.push({j,z,cap:fmt(U),orderUpper:j===0?12*(140/(4-z)):12*lcm(35,z?220:11)*2**(rem-1)})}
const sharedMax=Math.max(...shared.map(s=>s.orderUpper));
check(sharedMax===36960,"shared upper");
return {branches:total,geometryCount:records.length,minGaps:Object.fromEntries(Object.entries(mins).map(([k,v])=>[k,fmt(v)])),records,shared,sharedMax,canonicalTailUpper:36*35*2**10};
}
const forward=solve(false),reverse=solve(true);if(JSON.stringify(forward.minGaps)!==JSON.stringify(reverse.minGaps)||forward.branches!==reverse.branches||forward.geometryCount!==reverse.geometryCount)throw Error("reverse replay");
const sortRows=a=>a.map(({arg,...r})=>r).sort((x,y)=>JSON.stringify(x).localeCompare(JSON.stringify(y)));
if(JSON.stringify(sortRows(forward.records))!==JSON.stringify(sortRows(reverse.records)))throw Error("reverse geometry mismatch");
return forward;
