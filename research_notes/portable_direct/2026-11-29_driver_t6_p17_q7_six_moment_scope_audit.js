// Independent exact roster/affine audit of the existing six-moment Q7 evidence.
// Uses original q5 lattice basis, new simultaneous modular particular and exact fractions.
const U=[[47,44,-50,30,-3,1,2,18,-9,-5,0,10,-5,6,-4,-2],[76,87,-16,-2,-18,17,-13,13,-3,10,12,4,-11,-4,-3,-1],[-89,-26,23,10,-3,8,13,13,7,-8,-16,11,1,3,-13,-4],[-139,-1,31,52,7,17,0,-2,12,-21,-10,2,-1,0,-1,-1],[116,7,-33,10,-26,8,-7,21,-4,16,-14,4,-1,-11,-9,-4],[0,22,-14,3,-28,-18,-10,3,1,0,-9,15,3,-11,-9,-2],[28,-65,2,-35,-18,9,16,15,4,-3,-5,-5,-3,-13,1,-1],[188,51,-20,23,24,27,-14,4,0,1,-6,2,4,-1,1,6],[64,15,12,-1,-8,-1,-14,12,-1,-9,-21,-4,-4,3,-8,5],[86,24,24,19,-48,11,0,7,-7,10,4,15,5,1,1,-4],[48,-10,41,0,-16,-32,22,19,-21,1,-4,-5,-1,-5,1,0],[187,-8,-3,31,-1,29,-3,-26,-2,-7,9,-4,0,14,0,4],[143,-36,-7,11,18,-30,-20,8,-16,-11,7,-10,-2,-7,-4,-1],[95,117,-48,0,14,-18,15,2,-12,0,4,-9,2,0,-6,-7],[-56,-48,2,-5,-30,9,-12,36,-2,11,1,-3,4,-4,-9,6],[179,-20,26,-4,2,-24,7,-8,20,-4,9,14,1,7,3,0]];
function audit(U){
const assert=(c,m)=>{if(!c)throw Error(m)};
const B=2331,L=17n**6n, W=Array.from({length:16},(_,i)=>BigInt(17*(i+1)-1));
const abs=x=>x<0n?-x:x, gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a};
const F=(n,d=1n)=>{if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]), neg=a=>[-a[0],a[1]],floor=a=>a[0]>=0n?a[0]/a[1]:-((-a[0]+a[1]-1n)/a[1]),le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
const mod=(x,m)=>((x%m)+m)%m;
const inv=(a,m)=>{let x=1n,y=0n,b=m;while(b){let q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y]}assert(a===1n,"nonunit");return mod(x,m)};
const pow=(a,n,m)=>{let x=1n;for(let k=0;k<n;k++)x=x*a%m;return x};
const rr=U.map(row=>row.map(BigInt));
for(let k=1;k<=6;k++){let m=17n**BigInt(k);for(const row of rr)assert(mod(row.reduce((s,x,i)=>s+x*pow(inv(BigInt(i+1),m),k,m),0n),m)===0n,"kernel");}
const A=rr.map((r,i)=>[...r.map(x=>F(x)),...rr.map((_,j)=>F(i===j?1n:0n))]);let det=F(1n);
for(let i=0;i<16;i++){let j=i;while(j<16&&!A[j][i][0])j++;assert(j<16,"rank");if(j!==i){[A[i],A[j]]=[A[j],A[i]];det=neg(det)}let v=A[i][i];det=mul(det,v);A[i]=A[i].map(x=>div(x,v));for(let j=0;j<16;j++)if(j!==i){let v=A[j][i];A[j]=A[j].map((x,k)=>sub(x,mul(v,A[i][k])))}}
assert(det[1]===1n&&abs(det[0])===17n**21n,"det");const N=A.map(row=>row.slice(16).map(x=>{assert(L%x[1]===0n,"inverse denominator");return x[0]*(L/x[1])}));
const G=rr.map(a=>rr.map(b=>a.reduce((s,x,k)=>s+x*b[k]*W[k]*W[k],0n)));
const mu=Array.from({length:16},()=>Array.from({length:16},()=>F(0n))),D=[];
for(let i=0;i<16;i++){for(let j=0;j<i;j++){let x=F(G[i][j]);for(let k=0;k<j;k++)x=sub(x,mul(mul(mu[i][k],mu[j][k]),D[k]));mu[i][j]=div(x,D[j])}let x=F(G[i][i]);for(let k=0;k<i;k++)x=sub(x,mul(mul(mu[i][k],mu[i][k]),D[k]));D.push(x)}
let dmin=D.reduce((a,b)=>le(a,b)?a:b);assert(!le(dmin,F(2n*2331n**2n)),"sphere bound");
const C=Array.from({length:6},(_,i)=>Array.from({length:12},(_,j)=>j<6?pow(inv(BigInt(j+1),L),i+1,L):BigInt(j-6===i)));
for(let i=0;i<6;i++){let j=i;while(j<6&&C[j][i]%17n===0n)j++;assert(j<6,"unit pivot");[C[i],C[j]]=[C[j],C[i]];const v=inv(C[i][i],L);C[i]=C[i].map(x=>mod(x*v,L));for(let j=0;j<6;j++)if(j!==i){const v=C[j][i];C[j]=C[j].map((x,k)=>mod(x-v*C[i][k],L))}}
const Z=C.map(row=>row.slice(6));
const coeff={};
for(let a=18;a<=137;a++)if(a%17){const t=Array.from({length:6},(_,k)=>pow(inv(BigInt(a),L),k+1,L));const u=Z.map(row=>mod(row.reduce((s,x,k)=>s+x*t[k],0n),L));for(let k=1;k<=6;k++)assert(mod(u.reduce((s,x,i)=>s+x*pow(inv(BigInt(i+1),L),k,L),0n)-t[k-1],L)===0n,"particular");coeff[a]=Array.from({length:16},(_,j)=>mod(u.reduce((s,x,i)=>s+x*N[i][j],0n),L))}
const R=Array.from({length:8},()=>[]);
function gen(q,start,w,mask,aa,arr){if(!q){arr.push({w,mask,aa});return}for(let a=start;a<=137;a++){if(a%17===0)continue;const v=Math.floor(a/17),c=17*a-1;if(v>q)break;if(w+c+289*(q-v)>B)continue;gen(q-v,a,w+c,mask|(1n<<BigInt(a)),[...aa,a],arr)}}
for(let q=0;q<=7;q++)gen(q,18,0,0n,[],R[q]);
const counts=R.map(r=>r.length);assert(counts.join(",")==="1,16,152,1088,6460,30040,47628,8697","roster count");
let pairs=[];
for(let i=0;i<=3;i++){let raw=R[i].length*R[7-i].length,shared=0;for(const a of R[i])for(const b of R[7-i])if(a.mask&b.mask)shared++;let r2=(B-Math.min(...R[i].map(a=>a.w)))**2+(B-Math.min(...R[7-i].map(a=>a.w)))**2;pairs.push({split:[i,7-i],raw,shared,primitive:raw-shared,r2});}
assert(pairs.map(x=>x.primitive).join(",")==="8697,634025,3206694,4630272","pair count");
let nodes=0,leaves=0;for(const v of R[7]){
const c=Array.from({length:16},(_,i)=>F(mod(v.aa.reduce((s,a)=>s+coeff[a][i],0n),L),L)),z=c.slice(),rad=F(BigInt(B*B+(B-v.w)**2));
function go(i,spent){if(i<0){leaves++;return}nodes++;let h=c[i];for(let j=i+1;j<16;j++)h=add(h,mul(z[j],mu[j][i]));let f=floor(neg(h));for(const n of [f,f+1n]){let x=add(h,F(n)),cost=add(spent,mul(D[i],mul(x,x)));if(le(cost,rad)){z[i]=add(c[i],F(n));go(i-1,cost)}}z[i]=c[i]}
go(15,F(0n))}
assert(leaves===0,"sphere leaf");
return {counts,pairs,det:abs(det[0]).toString(),dmin:dmin.map(String),q07:{rosters:R[7].length,nodes,leaves},particular:"six rows simultaneously lifted modulo 17^6 using first six q0 atoms"};
}
console.log(JSON.stringify(audit(U),null,2));
