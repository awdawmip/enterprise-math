function run1162Checks(){
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]};
const add=(a,b)=>q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),sum=xs=>xs.reduce(add,q(0)),fmt=a=>a[0]+"/"+a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],scale=(a,k)=>mul(a,q(k)),one=q(1),zero=q(0);
const av=(a,b)=>a.map((v,i)=>add(v,b[i])),det=a=>sub(mul(a[0],a[2]),sq(a[1])),mixed=(a,b)=>sub(add(mul(a[0],b[2]),mul(a[2],b[0])),scale(mul(a[1],b[1]),2)),total=a=>add(add(a[0],a[2]),scale(a[1],2));
function packet(rs){let r=sum(rs),h=rs.length-1,x=[],u=zero;for(let i=0;i<h;i++){u=add(u,rs[i]);x.push(u)}
let E=x.map(v=>[sub(one,div(v,r)),div(v,r)]),G=x.map((v,i)=>x.map((w,j)=>div(mul(i<=j?v:w,sub(r,i<=j?w:v)),r))),GE=G.map(row=>[0,1].map(k=>sum(row.map((v,j)=>mul(v,E[j][k])))));
let gram=(a,b)=>[[0,0],[0,1],[1,1]].map(([i,j])=>sum(a.map((row,k)=>mul(row[i],b[k][j]))));
return {r,h,P:gram(E,E),Q:gram(E,GE),z:total(gram(GE,GE))}}
const conv=(a,b)=>[0,1,2].map(k=>sum(Array.from({length:k+1},(_,i)=>mul(a[i],b[k-i]))));
function combine(A,B){const ra=div(one,A.r),rb=div(one,B.r),a=[ra,A.P[0],neg(A.Q[0])],b=[neg(ra),A.P[1],neg(A.Q[1])],d=[ra,A.P[2],neg(A.Q[2])],e=[rb,B.P[0],neg(B.Q[0])],f=[neg(rb),B.P[1],neg(B.Q[1])],g=[rb,B.P[2],neg(B.Q[2])];
const d0=add(ra,rb),d1=sum([one,A.P[2],B.P[0]]),d2=neg(add(A.Q[2],B.Q[0])),v=[div(one,d0),neg(div(d1,sq(d0))),sub(div(sq(d1),mul(sq(d0),d0)),div(d2,sq(d0)))];
const ab=conv(conv(b,b),v),bf=conv(conv(b,f),v),fg=conv(conv(f,f),v),P=[sub(a[1],ab[1]),neg(bf[1]),sub(g[1],fg[1])],Q=[sub(ab[2],a[2]),bf[2],sub(fg[2],g[2])];
const u1=sum([one,A.P[1],A.P[2],B.P[0],B.P[1]]),u2=sum([A.Q[1],A.Q[2],B.Q[0],B.Q[1]]);
return {r:add(A.r,B.r),h:A.h+B.h+1,P,Q,z:sum([A.z,B.z,div(scale(mul(u1,u2),2),d0),div(mul(sq(u1),d1),sq(d0))])}}
const rev=A=>({...A,P:[A.P[2],A.P[1],A.P[0]],Q:[A.Q[2],A.Q[1],A.Q[0]]}),flat=A=>[A.r,q(A.h),...A.P,...A.Q,A.z],same=(A,B)=>flat(A).every((x,i)=>eq(x,flat(B)[i]));
function read(A,B){const n=A.h+B.h+2,g=add(div(one,A.r),div(one,B.r)),M=av([one,zero,one],av(A.P,B.P)),U=av(A.Q,B.Q),d1=scale(g,n),d2=sub(det(M),mul(g,total(U))),d3=sub(mul(g,add(A.z,B.z)),mixed(M,U));
const h1=A=>mul(A.r,A.P[1]),h2=A=>sub(sq(h1(A)),mul(A.r,A.Q[1])),H1=add(h1(A),h1(B)),H2=sum([h2(A),h2(B),mul(h1(A),h1(B))]),e1=add(H1,div(d2,d1)),e2=sum([H2,mul(H1,div(d2,d1)),div(d3,d1)]),p2=sub(sq(e1),scale(e2,2)),beta=div(scale(p2,8),scale(sq(add(A.r,B.r)),n*n));return {n,e1,e2,p2,beta}}
function forest(rs){const n=rs.length,S=sum(rs);let T2=zero,T3=zero;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){T2=add(T2,scale(mul(rs[i],rs[j]),(j-i)*(n-j+i)));for(let k=j+1;k<n;k++)T3=add(T3,scale(mul(mul(rs[i],rs[j]),rs[k]),(j-i)*(k-j)*(n-k+i)))}
const e1=div(T2,scale(S,n)),e2=div(T3,scale(S,n)),p2=sub(sq(e1),scale(e2,2)),beta=div(scale(p2,8),scale(sq(S),n*n));return {n,e1,e2,p2,beta}}
const matches=(a,b)=>a.n===b.n&&["e1","e2","p2","beta"].every(k=>eq(a[k],b[k]));
let seed=246813579;const rand=k=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%k},path=()=>Array.from({length:1+rand(6)},()=>q(1+rand(9),1+rand(7)));
let pairs=0,assoc=0,cycles=0,admiss=0,split=0;
for(let i=0;i<180;i++){let a=path(),b=path(),c=path(),A=packet(a),B=packet(b),C=packet(c),AB=combine(A,B),ABC=combine(AB,C);
if(!same(AB,packet([...a,...b])))throw Error("pair");pairs++;
if(!same(ABC,combine(A,combine(B,C)))||!same(ABC,packet([...a,...b,...c])))throw Error("triple");assoc++;
if(!matches(read(AB,rev(C)),forest([...a,...b,...c])))throw Error("cycle");cycles++;
for(let X of [A,B,C,AB,ABC]){let H=[[X.P[0],X.P[1],add(X.Q[0],X.Q[1])],[X.P[1],X.P[2],add(X.Q[1],X.Q[2])],[add(X.Q[0],X.Q[1]),add(X.Q[1],X.Q[2]),X.z]],dd=sum([mul(H[0][0],sub(mul(H[1][1],H[2][2]),sq(H[1][2]))),neg(mul(H[0][1],sub(mul(H[0][1],H[2][2]),mul(H[0][2],H[1][2])))),mul(H[0][2],sub(mul(H[0][1],H[1][2]),mul(H[0][2],H[1][1])))]);
if(H.some((row,j)=>row[j][0]<0n)||[[0,1],[0,2],[1,2]].some(([i,j])=>sub(mul(H[i][i],H[j][j]),sq(H[i][j]))[0]<0n)||dd[0]<0n)throw Error("admiss");admiss++;}
}
for(let i=0;i<96;i++){let rs=[...path(),...path(),...path()],N=rs.length,n=N+1,S=sum(rs);
for(let j=0;j<N;j++){let vals=[];for(let k=1;k<=5;k++){let u=mul(rs[j],q(k,6)),v=sub(rs[j],u);vals.push(forest([...rs.slice(0,j),u,v,...rs.slice(j+1)]).beta)}
let delta=sum(vals.map((v,k)=>scale(v,[1,-4,6,-4,1][k]))),leading=scale(delta,54),pred=mul(q(8*N*N,n*n*n*n),sq(sq(div(rs[j],S))));
if(!eq(leading,pred))throw Error("split leading");split++;}}
const a=[q(1,3),q(2,3)],b=[q(1,5),q(3,5),q(1,5)],c=[q(1,7),q(2,7),q(4,7)];
const a1=[q(1,12),q(1,4)],a2=[q(2,9),q(4,9)],b1=[q(1,10),q(1,10)],b2=[q(1,5),q(2,5)],b3=[q(1,5)];
const A=packet(a),B=packet(b),C=packet(c),A2=combine(packet(a1),packet(a2)),B2=combine(combine(packet(b1),packet(b2)),packet(b3));
const first=read(combine(A,B),rev(C)),second=read(combine(A2,B2),rev(C));
if(!matches(first,forest([...a,...b,...c]))||!matches(second,forest([...a1,...a2,...b1,...b2,...b3,...c])))throw Error("two fixed-resistance unequal refinements");
const print=a=>Object.fromEntries(Object.entries(a).map(([k,v])=>[k,k==="n"?v:fmt(v)]));
return {pairs,assoc,cycles,admiss,split,example:{first:print(first),second:print(second)}};
}
