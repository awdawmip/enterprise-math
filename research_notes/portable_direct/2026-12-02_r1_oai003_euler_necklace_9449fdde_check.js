function check(){
let assertions=0;function ok(x,msg){if(!x)throw Error(msg);assertions++}
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
function mu(n){let s=1;for(let p=2;p*p<=n;p++){if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;while(n%p===0)n/=p}}return n>1?-s:s}
function bin(n,k){let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
function necklace(a,b){let n=a+b,v=0n;for(let k=1;k<=gcd(a,b);k++)if(a%k===0&&b%k===0)v+=BigInt(mu(k))*bin(n/k,a/k);ok(v%BigInt(n)===0n&&v>=0n,"necklace count");return v/BigInt(n)}
let maxN=18, arr=Array.from({length:maxN+1},()=>Array(maxN+1).fill(0n));arr[0][0]=1n;let channels=0;
for(let n=1;n<=maxN;n++)for(let a=0;a<=n;a++){let b=n-a,M=necklace(a,b);if(M===0n)continue;channels++;let c=[1n];for(let k=1;k<=Math.min(Math.floor(maxN/n),Number(M));k++)c[k]=-c[k-1]*(M-BigInt(k)+1n)/BigInt(k);let old=arr;arr=Array.from({length:maxN+1},()=>Array(maxN+1).fill(0n));for(let i=0;i<=maxN;i++)for(let j=0;j<=maxN-i;j++)if(old[i][j])for(let k=0;k<c.length&&i+j+k*n<=maxN;k++)arr[i+k*a][j+k*b]+=old[i][j]*c[k];}
for(let i=0;i<=maxN;i++)for(let j=0;j<=maxN-i;j++)ok(arr[i][j]===(i+j===0?1n:i+j===1?-1n:0n),"formal product");
function rat(n,d=1n){if(!d)throw Error("zero denom");if(d<0n){n=-n;d=-d}let a=gcd(n<0n?-n:n,d);return [n/a,d/a]}
const plus=(a,b)=>rat(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]),div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],one=rat(1n),two=rat(2n),three=rat(3n);let cases=0;
for(let q of [7n,13n,19n,31n,43n])for(let j of [-3n,-2n,-1n,1n,2n,3n])for(let k of [-5n,-2n,0n,2n,5n]){
let h=rat(1n,q),d=rat(j,q),R=rat(k,q),Z=mul(h,R),X=sub(sub(one,mul(sub(one,h),d)),Z),A=mul(sub(one,d),sub(one,Z)),C=mul(d,Z);
let num=mul(sub(one,mul(d,h)),X);
let rhs=plus(mul(A,sub(one,C)),plus(mul(mul(h,sub(one,h)),mul(d,d)),mul(C,plus(sub(sub(h,d),Z),C))));
ok(eq(num,rhs),"two-channel exact remainder");
let Pstar=div(mul(plus(one,h),sub(R,d)),sub(one,R)),P=div(mul(plus(one,h),X),mul(sub(one,h),sub(one,R))),B=sub(div(Pstar,mul(d,P)),h);
let main=plus(sub(plus(neg(one),div(R,d)),d),sub(mul(two,mul(h,d)),mul(d,d)));
let tail=plus(mul(div(R,d),plus(sub(mul(mul(sub(one,h),sub(one,h)),d),h),Z)),plus(neg(mul(mul(h,h),d)),plus(mul(sub(mul(three,h),mul(two,mul(h,h))),mul(d,d)),sub(sub(neg(mul(sub(one,h),mul(d,mul(d,d)))),mul(sub(one,mul(two,h)),C)),mul(d,C)))));
ok(eq(sub(B,main),div(tail,X)),"slot exact remainder");cases++;}
ok(7n**5n>2n**13n,"d bound");ok(7n**9n<4n**13n,"Z bound");return {formal_degree:maxN,nonzero_necklace_channels:channels,rational_cases:cases,assertions};}
return check();