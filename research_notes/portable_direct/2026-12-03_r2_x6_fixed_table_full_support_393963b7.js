function certificate(){
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]), neg=x=>Q(-x[0],x[1]), sub=(x,y)=>add(x,neg(y)), mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]), div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]), sq=x=>mul(x,x), cmp=(x,y)=>{let z=x[0]*y[1]-y[0]*x[1];return z<0n?-1:z>0n?1:0}, eq=(x,y)=>cmp(x,y)===0;
const O=Q(0),I=Q(1),H=Q(1,2),V=Q(1,6),K=Q(1,4),T=Q(2),F=Q(4),expected=[K,Q(1,12),K,Q(1,12),Q(1,12),K];
const G=(y,z)=>sub(K,sq(sub(y,z)));
let checks=0,pairs=0,upper=0,lower=0,minRaw=I,maxMix=O;
function verify(atoms,reflection){
let raw=O,bal=O,weight=O,mean=O,second=O;for(const [w,y,z] of atoms){weight=add(weight,w);mean=add(mean,mul(w,y));second=add(second,mul(w,sq(y)));if(z!==null){const g=G(y,z);if(cmp(z,neg(H))<0||cmp(z,H)>0||cmp(g,O)<0)throw Error('invalid pair');raw=add(raw,mul(w,g));bal=add(bal,mul(mul(w,g),z))}}
if(!eq(weight,I)||!eq(mean,O)||!eq(second,V)||!eq(bal,O)||cmp(raw,V)<0)throw Error('precondition');
const lam=div(V,raw);if(cmp(raw,minRaw)<0)minRaw=raw;if(cmp(lam,maxMix)>0)maxMix=lam;
let table=Array.from({length:6},()=>O);
function branch(w,y,z){if(reflection){y=neg(y);if(z!==null)z=neg(z)}const th=mul(add(I,y),H);let support;
if(z===null)support=[[th,I]];else{const lo=add(K,mul(z,H)),hi=add(lo,H),p=add(H,sub(z,y));support=[[lo,p],[hi,sub(I,p)]];}
for(const [a,pa] of support)for(const [b,pb] of support){const u=cmp(a,b)<=0?a:b,v=cmp(a,b)<=0?b:a,d=sub(v,u),tail=sub(I,v),mass=mul(w,mul(pa,pb));const f=[sq(u),mul(T,mul(u,d)),mul(T,mul(u,tail)),sq(d),mul(T,mul(d,tail)),sq(tail)];for(let j=0;j<6;j++)table[j]=add(table[j],mul(mass,f[j]));pairs++}}
for(const [w,y,z] of atoms){if(z===null)branch(w,y,null);else{branch(mul(w,lam),y,z);branch(mul(w,sub(I,lam)),y,null)}}
if(!table.every((x,i)=>eq(x,expected[i])))throw Error('table mismatch '+JSON.stringify(table.map(x=>x.map(String))));
checks++;
}
for(let j=0;j<=100;j++){const c=Q(j,600),w=div(sub(I,V),sub(I,sq(c))),m=div(add(V,c),mul(T,add(I,c))),p=div(sub(V,c),mul(T,sub(I,c)));const a=[[m,neg(I),null],[w,c,O],[p,I,null]];for(const r of [false,true]){verify(a,r);upper++}}
for(let j=245;j<=600;j++){const t=Q(j,600),s=div(V,t),w=div(t,add(s,t)),p=sub(I,w);let a;
if(cmp(t,H)<=0)a=[[w,neg(s),neg(s)],[p,t,t]];
else{const gp=G(t,H),beta=div(mul(T,gp),t);if(cmp(beta,O)<0||cmp(beta,I)>0)throw Error('beta');a=[[mul(w,beta),neg(s),neg(s)],[mul(w,sub(I,beta)),neg(s),O],[p,t,H]]}
for(const r of [false,true]){verify(a,r);lower++}}
return {upper,lower,checks,orderedConditionalPairs:pairs,minRaw:minRaw.map(String).join('/'),maxMix:maxMix.map(String).join('/'),mismatches:0};
}
return certificate();