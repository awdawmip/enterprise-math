/* Exact canonical mismatch state for split-band scalar identification.
 * Synthetic verification; does not regenerate frozen R5 counts or solve 8335.
 */
'use strict';
function min(a){return Math.min(...a)}
function cap(x,F){return Math.min(F,x)}
function canonical(matrix,F){
  const R=matrix.map(min), C=matrix[0].map((_,j)=>min(matrix.map(r=>r[j])));
  return {R,C};
}
function decode(s,F){
  const d=min(s.R);
  return s.R.map(r=>s.C.map(c=>d===F?F:cap(r+c-d,F)));
}
function fromFactors(A,B,F){return A.map(a=>B.map(b=>cap(a+b,F)))}
function step(s,side,mask,F){
  const X=side===0?s.R:s.C, Y=side===0?s.C:s.R;
  const d=min(X);
  if(d===F)return {R:s.R.slice(),C:s.C.slice()};
  const X1=X.map((x,i)=>cap(x+Number((mask&(1<<i))===0),F));
  const delta=min(X1)-d;
  const Y1=Y.map(y=>cap(y+delta,F));
  return side===0?{R:X1,C:Y1}:{R:Y1,C:X1};
}
function direct(matrix,side,mask,F){
  return matrix.map((r,i)=>r.map((x,j)=>cap(x+Number((mask&(1<<(side===0?i:j)))===0),F)));
}
function same(a,b){return JSON.stringify(a)===JSON.stringify(b)}
function assert(ok,msg){if(!ok)throw Error(msg)}
function arrays(n,max){let a=[[]];for(let i=0;i<n;i++)a=a.flatMap(r=>Array.from({length:max+1},(_,j)=>[...r,j]));return a}
function run(){
 let states=0,transitions=0,deadRows=0,deadBlocks=0;
 for(let F=1;F<=4;F++)for(const A of arrays(3,F))for(const B of arrays(2,F)){
   const mat=fromFactors(A,B,F),s=canonical(mat,F);
   assert(same(decode(s,F),mat),'decode');
   states++; deadRows+=s.R.filter(x=>x===F).length;
   deadBlocks+=Number(min(s.R)===F);
   for(let side=0;side<2;side++)for(let mask=0;mask<(1<<(side===0?3:2));mask++){
      const T=direct(mat,side,mask,F),t=step(s,side,mask,F);
      assert(same(decode(t,F),T),'transition decode');
      assert(same(t,canonical(T,F)),'canonical transition');
      transitions++;
   }
 }
 // Full R5 dimensions, both shared-bit components; deterministic synthetic factors
 let seed=20261202>>>0;
 function rand(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
 let fullStates=0,fullTransitions=0,fullCells=0;
 for(let t=0;t<10000;t++){
   const F=9, mats=[0,1].map(()=>fromFactors(Array.from({length:16},()=>rand(10)),Array.from({length:8},()=>rand(10)),F));
   const S=mats.map(m=>canonical(m,F));
   for(let b=0;b<2;b++){assert(same(decode(S[b],F),mats[b]),'full decode');fullCells+=128}
   for(let side=0;side<2;side++){
     const masks=[0,1].map(()=>rand(1<<(side===0?16:8)));
     const T=mats.map((m,b)=>direct(m,side,masks[b],F));
     const Q=S.map((s,b)=>step(s,side,masks[b],F));
     for(let b=0;b<2;b++)assert(same(Q[b],canonical(T[b],F))&&same(decode(Q[b],F),T[b]),'full joint update');
     fullTransitions++;fullCells+=256;
   }
   fullStates++;
 }
 // Exact cost Bellman equivalence on small shared-bit products:
 // each action support has a joint pair of bit masks, not independently chosen per block.
 // Perfect bit-specific actions plus crossing parity partitions and overlapping supports.
 const actions=[
   {side:0,c:2,S:[[1,1],[2,2]]},
   {side:1,c:3,S:[[1,2],[2,1]]},
   {side:0,c:4,S:[[3,0],[0,3]]},
   {side:1,c:5,S:[[3,1],[1,3],[2,2]]}
 ];
 function alive(m,F){return m.flat(2).filter(x=>x<F).length}
 function V(initial,F,compact){
    const memo=new Map();
    function rec(s){
      const key=JSON.stringify(s);if(memo.has(key))return memo.get(key);
      const mat=compact?s.map(b=>decode(b,F)):s;
      if(alive(mat,F)<=1)return 0;
      let best=Infinity;
      for(const a of actions){
        const children=a.S.map(mask=>s.map((b,i)=>compact?step(b,a.side,mask[i],F):direct(b,a.side,mask[i],F)));
        if(children.some(t=>same(t,s)))continue;
        let w=0;for(const t of children){w=Math.max(w,rec(t));if(w===Infinity)break}
        best=Math.min(best,a.c+w);
      }
      memo.set(key,best);return best;
    }
    return {value:rec(initial),memo:memo.size};
 }
 const bellman=[];
 for(let f=0;f<=3;f++){
   const F=f+1,m=[0,1].map(()=>fromFactors([0,0],[0,0],F)),s=m.map(x=>canonical(x,F));
   const a=V(m,F,false),b=V(s,F,true);assert(a.value===b.value,'Bellman');
   bellman.push({f,direct:a,compact:b});
 }
 return {states,transitions,deadRows,deadBlocks,fullStates,fullTransitions,fullCells,bellman,pass:true};
}

// Reproduce via run() in an ECMAScript host.
