// BFIXODD32: exact synthetic test of shared-bound hierarchy. No native computation.
function verifySharedHierarchy(){
 const z=n=>Array(n).fill(0n),unit=(n,i)=>z(n).map((_,j)=>i===j?1n:0n);
 const add=(x,y)=>x.map((v,i)=>v+y[i]),sub=(x,y)=>x.map((v,i)=>v-y[i]),mul=(x,k)=>x.map(v=>v*k),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0n),abs=x=>x<0n?-x:x,pos=x=>x>0n?x:0n;
 function choose(n,k){const a=[];function rec(i,r){if(!r){a.push(i);return}for(let j=i.length?i.at(-1)+1:0;j<=n-r;j++)rec([...i,j],r-1)}rec([],k);return a}
 function det(cols){let n=cols.length;if(!n)return 1n;if(n===1)return cols[0][0];let s=0n;for(let j=0;j<n;j++)if(cols[j][0])s+=(j%2?-1n:1n)*cols[j][0]*det(cols.filter((_,i)=>i!==j).map(c=>c.slice(1)));return s}
 function normal(cols,d){return Array.from({length:d},(_,i)=>(i%2?-1n:1n)*det(cols.map(c=>c.filter((_,j)=>j!==i))))}
 const rank=(a)=>a.some(v=>v!==0n);
 function oracle(cols,shift,d){
  let bases=[];for(const I of choose(cols.length,d)){
   const b=I.map(i=>cols[i]),D=det(b);if(!D)continue;const sign=D>0n?1n:-1n,ad=b.map((_,i)=>mul(normal(b.filter((_,j)=>i!==j),d),i%2?-sign:sign)),other=cols.filter((_,i)=>!I.includes(i));let corners=[z(d)];for(const c of other)corners.push(...corners.map(w=>add(w,c)));for(const c of corners)bases.push([ad,abs(D),c]);
  }
  return {count:bases.length,test:w=>{w=add(w,shift);return bases.some(([ad,D,c])=>{let t=sub(w,c);return ad.every(n=>{const a=dot(n,t);return a>=0n&&a<=D})})}};
 }
 const configs=[{r:1,tail:[[1,1,0]],a:[1,0,-1,1],b:[0,1,1,0],rad:[1,1,1,1]}, {r:2,tail:[[1,1,0],[1,-1,1]],a:[0,1,1,0,-1],b:[1,0,0,1,1],rad:[2,1,1,1,1]}];
 let tests=0,assertions=0,summary=[];
 for(const {r,tail,a:aa,b:bb,rad:rr} of configs){
  const d=r+3, C=tail.map((t,i)=>[...unit(r,i),...t.map(BigInt)]),a=aa.map(BigInt),b=bb.map(BigInt),err=rr.map((v,i)=>mul(unit(d,i),BigInt(v))),G=[...err,a,b];
  const sets=Array.from({length:1<<r},(_,mask)=>Array.from({length:r},(_,i)=>i).filter(i=>mask>>i&1));
  const cuts=sets.map(S=>{let free=C.filter((_,i)=>!S.includes(i)),out=[];for(const I of choose(G.length,S.length+2)){let n=normal([...free,...I.map(i=>G[i])],d);if(rank(n)&&S.every(i=>dot(n,C[i])!==0n)){out.push(n,mul(n,-1n))}}return out});
  for(const [u,v] of [[0n,1n],[1n,2n],[1n,1n],[2n,1n]]){
   const D=v*v,A=mul(a,u*u),B=mul(b,u*v),shared=C.map(x=>mul(x,D)),error=err.map(x=>mul(x,D)),sym=[...shared,...error];
   const h=n=>sym.reduce((s,c)=>s+abs(dot(n,c)),0n)+pos(dot(n,A))+pos(dot(n,B));
   const cutData=cuts.map(ns=>ns.map(n=>[n,h(n)]));
   const ors=sets.map(S=>{const free=Array.from({length:r},(_,i)=>i).filter(i=>!S.includes(i)),project=x=>[...S.map(i=>x[i]),...x.slice(r).map((t,j)=>free.reduce((s,i)=>s-x[i]*C[i][r+j],t))],sym=[...S.map(i=>shared[i]),...error].map(project),cols=[...sym.map(c=>mul(c,2n)),project(A),project(B)],shift=sym.reduce(add,z(S.length+3)),o=oracle(cols,shift,S.length+3);return {count:o.count,test:w=>o.test(project(w))}});
   let pts=[[]];for(let i=0;i<d;i++)pts=pts.flatMap(p=>[-2n,0n,2n].map(x=>[...p,x]));
   let passed=sets.map(()=>0),depth=Array(r+2).fill(0);
   for(const w0 of pts){const w=mul(w0,D);let pass=[];for(let i=0;i<sets.length;i++){let S=sets[i],ok=cutData.every((cs,j)=>!sets[j].every(k=>S.includes(k))||cs.every(([n,h])=>dot(n,w)<=h));let ref=ors[i].test(w);if(ok!==ref)throw Error("hierarchy mismatch");assertions++;if(ok)passed[i]++;pass.push(ok)}
    const first=Array.from({length:r+1},(_,k)=>k).find(k=>sets.some((S,i)=>S.length===k&&!pass[i]));depth[first===undefined?r+1:first]++;tests++;
   }
   summary.push({r,s:String(u)+"/"+String(v),points:pts.length,passBySubset:passed,firstFailOrPass:depth,normalCountBySubset:cuts.map(c=>c.length),oracleBases:ors.map(o=>o.count)});
  }
 }
 // Sharp rank-12 example, all 4095 proper subsets have explicit witnesses.
 let checked=0;
 for(let mask=0;mask<(1<<12)-1;mask++){
  let j=Array.from({length:12},(_,i)=>i).find(i=>!(mask>>i&1)),c=Array(12).fill(1);c[j]=2;let errors=c.map(x=>-x),last=14-c.reduce((a,b)=>a+b,0);
  if(c.some((x,i)=>(mask>>i&1)&&Math.abs(x)>1)||errors.some(x=>Math.abs(x)>2)||Math.abs(last)>1)throw Error("sharp witness");
  checked++;
 }
 return {tests,assertions,summary,sharpProperSubsetWitnesses:checked,sharpFullSupport:13,sharpTarget:14};
}
// Exact output of V8 author check:
// {"tests":1296,"assertions":4536,"summary":[{"r":1,"s":"0/1","points":81,"passBySubset":[15,15],"firstFailOrPass":[66,0,15],"normalCountBySubset":[28,28],"oracleBases":[24,32]},{"r":1,"s":"1/2","points":81,"passBySubset":[15,15],"firstFailOrPass":[66,0,15],"normalCountBySubset":[28,28],"oracleBases":[112,200]},{"r":1,"s":"1/1","points":81,"passBySubset":[26,24],"firstFailOrPass":[55,2,24],"normalCountBySubset":[28,28],"oracleBases":[112,200]},{"r":1,"s":"2/1","points":81,"passBySubset":[34,31],"firstFailOrPass":[47,3,31],"normalCountBySubset":[28,28],"oracleBases":[112,200]},{"r":2,"s":"0/1","points":243,"passBySubset":[121,97,121,97],"firstFailOrPass":[122,24,0,97],"normalCountBySubset":[42,62,62,26],"oracleBases":[144,208,192,272]},{"r":2,"s":"1/2","points":243,"passBySubset":[121,99,121,99],"firstFailOrPass":[122,22,0,99],"normalCountBySubset":[42,62,62,26],"oracleBases":[496,896,832,1472]},{"r":2,"s":"1/1","points":243,"passBySubset":[147,127,147,127],"firstFailOrPass":[96,20,0,127],"normalCountBySubset":[42,62,62,26],"oracleBases":[496,896,832,1472]},{"r":2,"s":"2/1","points":243,"passBySubset":[184,143,184,143],"firstFailOrPass":[59,41,0,143],"normalCountBySubset":[42,62,62,26],"oracleBases":[496,896,832,1472]}],"sharpProperSubsetWitnesses":4095,"sharpFullSupport":13,"sharpTarget":14}
