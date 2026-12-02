function verify1162() {
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
function rat(a,b=1n){if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],str=a=>a.join("/");
function evalF(rs,cs,qs){let D=qs.reduce((p,q)=>p*BigInt(q),1n),M=rs.reduce((a,b)=>a+BigInt(b),0n)*D,x=[],s=0n;
 for(let i=0;i<rs.length;i++){let q=qs[cs[i]],r=BigInt(rs[i]);for(let j=0;j<q;j++)x.push(s+BigInt(j)*r*(D/BigInt(q)));s+=r*D}
 let A=0n,B=0n,C=0n,n=BigInt(x.length);for(let a of x){let row=0n;for(let b of x){let d=a>b?a-b:b-a,v=d*(M-d);A+=v*v;row+=v}B+=row*row;C+=row}
 return {F:rat(n*n*A-2n*n*B+C*C,M**4n),beta:rat(2n*(n*n*A-2n*n*B+C*C),M**4n*n**4n),n:Number(n)}}
function interpolate(xs,ys){let out=Array.from({length:xs.length},()=>rat(0n));for(let j=0;j<xs.length;j++){let a=[1n],den=1n;for(let k=0;k<xs.length;k++)if(k!==j){let b=Array(a.length+1).fill(0n);for(let l=0;l<a.length;l++){b[l]-=BigInt(xs[k])*a[l];b[l+1]+=a[l]}a=b;den*=BigInt(xs[j]-xs[k])}for(let l=0;l<a.length;l++)out[l]=add(out[l],mul(ys[j],rat(a[l],den)))}return out}
function recover(rs,cs){let rows=[[],[],[]];for(let a=1;a<=5;a++){let ys=[1,2,3].map(b=>evalF(rs,cs,[a*b,b]).F),p=interpolate([1,4,9],ys);for(let k=0;k<3;k++)rows[k].push(mul(p[k],rat(BigInt(a)**BigInt(2-k))))}return rows.map(y=>interpolate([1,2,3,4,5],y))}
function pow(q,k){return k>=0?rat(BigInt(q)**BigInt(k)):rat(1n,BigInt(q)**BigInt(-k))}
function predict(H,q,s){let z=rat(0n);for(let k=0;k<3;k++)for(let l=0;l<5;l++){let a=l-2+k,b=2*k-a;z=add(z,mul(H[k][l],mul(pow(q,a),pow(s,b))))}return z}
let results=[];for(const [rs,cs] of [[[1,2,4,3],[0,1,0,1]],[[2,1,3,5,2],[0,0,1,0,1]],[[1,1,1],[0,1,1]]]){const H=recover(rs,cs);let grid=0,off=0;for(let q=1;q<=8;q++)for(let s=1;s<=8;s++){if(!eq(predict(H,q,s),evalF(rs,cs,[q,s]).F))throw Error("grid");grid++}
 for(const [q,s] of [[9,1],[1,9],[9,9],[2,11],[11,3],[10,7],[13,2],[12,15],[4,6],[8,15]]){if(!eq(predict(H,q,s),evalF(rs,cs,[q,s]).F))throw Error("off grid");off++}
 let rs2=[],cs2=[];for(let i=0;i<rs.length;i++){const t=[2,3][cs[i]];for(let j=0;j<t;j++){rs2.push(rs[i]*6/t);cs2.push(cs[i])}}
 let second=evalF(rs2,cs2,[3,5]),combined=evalF(rs,cs,[6,15]);if(!eq(second.beta,combined.beta)||!eq(second.F,predict(H,6,15)))throw Error("semigroup");
 results.push({rs,cs,coefficients:H.map(row=>row.map(str)),grid,off,twoStep:{n:second.n,beta:str(second.beta),F:str(second.F)}})}
return results
}
