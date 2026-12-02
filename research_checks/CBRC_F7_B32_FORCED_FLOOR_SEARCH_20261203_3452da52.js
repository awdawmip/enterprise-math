// Exact finite F7 coordinate model, not native physical dynamics. Search is heuristic; verifier covers all original rows.
function searchF7(raw, maxMs=35000, maxIt=100000, seed=0x3452da52, initialB32=null) {
 const start=Date.now(), B=32, M=7*B, W=M+1,H=2*M+1, size=W*H;
 const pos=(x,y)=>(y+M)*W+Math.abs(x);
 const tr=(b,r)=>[2*r-Math.min(b,r+b),2*r-Math.max(-b,r-b)];
 function indexes(b){const seen=new Uint8Array(size);for(let x=0;x<=M;x++)seen[pos(x,0)]=1;seen[pos(2,1)]=seen[pos(1,-1)]=1;let keys=[];for(let r=-2*b;r<=2*b;r++)for(let u=r+1;u<=2*b;u++)for(const t of [r,u]){let [lo,hi]=tr(b,t);for(let v=lo;v<=hi;v++)for(let z of [r,u]){let p=pos(2*z-v,z-v);if(!seen[p]){seen[p]=1;keys.push(p)}}}return keys}
 const old=indexes(31),keys=indexes(B);if(raw.trim().length!==old.length||!/^[234]+$/.test(raw.trim()))throw Error("bad B31 seed");
 const Q=new Uint8Array(size).fill(2),isFree=new Uint8Array(size);for(let x=0;x<=M;x++)Q[pos(x,0)]=x?4:0;for(let p of keys)isFree[p]=1;old.forEach((p,i)=>Q[p]=+raw[i]);if(initialB32){if(initialB32.trim().length!==keys.length||!/^[234]+$/.test(initialB32.trim()))throw Error('bad B32 seed');keys.forEach((p,i)=>Q[p]=+initialB32[i]);}for(let [x,y] of [[4,2],[3,-3],[12,-6],[8,8]]){Q[pos(x,y)]=2;isFree[pos(x,y)]=0;}
 const inc=Array.from({length:size},()=>null),pairs=[],E=[];
 function addInc(p,i,sign){if(isFree[p]){if(!inc[p])inc[p]=[];inc[p].push(sign*(i+1));}}
 function cost(h,k){let c=0;for(let i=0;i<9;i++)if(h[i])for(let j=0;j<9;j++)if(k[j])c+=h[i]*k[j]*Math.max(0,Math.abs(i-j)-2);return c}
 let total=0,active=[],where=[];
 function setActive(i){const yes=pairs[i].cost>0,at=where[i];if(yes&&at===-1){where[i]=active.length;active.push(i)}else if(!yes&&at!==-1){let j=active.pop();if(at<active.length){active[at]=j;where[j]=at}where[i]=-1}}
 for(let r=-2*B;r<=2*B;r++)for(let u=r+1;u<=2*B;u++){
  const [lo,hi]=tr(B,r),[lo2,hi2]=tr(B,u),id=pairs.length;let h=new Int16Array(9),k=new Int16Array(9),begin=E.length;
  for(let v=Math.min(lo,lo2);v<=Math.max(hi,hi2);v++){let m=(v>=lo&&v<=hi?1:0)|(v>=lo2&&v<=hi2?2:0);if(!m)continue;let a=pos(2*r-v,r-v),b=pos(2*u-v,u-v),d=Q[b]-Q[a];let i=E.length;E.push({a,b,m,d,id});if(m&1)h[d+4]++;if(m&2)k[d+4]++;if(a!==b){addInc(a,i,-1);addInc(b,i,1)}}
  let c=cost(h,k);pairs.push({h,k,begin,end:E.length,cost:c,w:1});where.push(-1);total+=c;setActive(id);
 }
 const initial=total,initialActive=active.length;let state=seed>>>0;function rnd(){state^=state<<13;state^=state>>>17;state^=state<<5;return(state>>>0)/4294967296}
 const rand=n=>Math.floor(rnd()*n);
 const dist=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Math.max(0,Math.abs(i-j)-2)));
 function diff(h,from,to){let s=0;for(let j=0;j<9;j++)s+=(dist[to][j]-dist[from][j])*h[j];return s}
 function move(p,step,commit){let du=0,dw=0;Q[p]+=step;for(let ii of inc[p]||[]){let e=E[Math.abs(ii)-1],pair=pairs[e.id],from=e.d+4,to=from+Math.sign(ii)*step,delta=0;if(e.m&1){delta+=diff(pair.k,from,to);pair.h[from]--;pair.h[to]++}if(e.m&2){delta+=diff(pair.h,from,to);pair.k[from]--;pair.k[to]++}e.d=to-4;pair.cost+=delta;du+=delta;dw+=delta*pair.w;if(commit)setActive(e.id)}total+=du;return [du,dw]}
 function row(id){let p=pairs[id],h=p.h,k=p.k,lo=0,hi=8,l2=0,h2=8;while(!h[lo])lo++;while(!h[hi])hi--;while(!k[l2])l2++;while(!k[h2])h2--;let options=[];if(hi-l2>2)options.push([hi-4,l2-4]);if(h2-lo>2)options.push([lo-4,h2-4]);if(!options.length)throw Error("active inconsistency");let [x,y]=options[rand(options.length)],i=-1,j=-1,ni=0,nj=0;for(let t=p.begin;t<p.end;t++){let e=E[t];if((e.m&1)&&e.d===x&&rand(++ni)===0)i=t;if((e.m&2)&&e.d===y&&rand(++nj)===0)j=t}return [E[i],E[j],Math.sign(x-y)]}
 let best=total,bestQ=Q.slice(),bestIt=0,trace=[[0,total]],it=0;
 for(it=1;it<=maxIt&&total>0;it++){
  if((it&127)===0&&Date.now()-start>maxMs)break;
  let id=active[rand(active.length)], [e,f,s]=row(id),coef=new Map;
  for(let [p,c] of [[e.a,-s],[e.b,s],[f.a,s],[f.b,-s]])coef.set(p,(coef.get(p)||0)+c);
  let opts=[];for(let [p,c] of coef){if(!c||!isFree[p])continue;let step=-Math.sign(c);if(Q[p]+step<2||Q[p]+step>4)continue;let d=move(p,step,false),back=move(p,-step,false);if(d[0]+back[0]||d[1]+back[1])throw Error("reversal mismatch");opts.push({p,step,u:d[0],w:d[1]})}
  if(!opts.length)throw Error("no improving row move");
  opts.sort((a,b)=>a.w-b.w||a.u-b.u);let bestOpts=opts.filter(x=>x.w===opts[0].w&&x.u===opts[0].u);let choice=rnd()<.035?opts[rand(opts.length)]:bestOpts[rand(bestOpts.length)];
  if(choice.w>=0&&rnd()<.25){pairs[id].w++;}else{let d=move(choice.p,choice.step,true);if(d[0]!==choice.u||d[1]!==choice.w)throw Error("commit mismatch");if(total<best){best=total;bestQ=Q.slice();bestIt=it;if(trace.length<20||best<10)trace.push([it,best])}}
  if(it%6000===0&&it-bestIt>10000)for(let p of pairs)p.w=Math.max(1,Math.floor(.7*p.w));
 }
 const digits=keys.map(p=>bestQ[p]).join("")+"\n",freq={2:0,3:0,4:0};let changed=0;for(let p of keys)freq[bestQ[p]]++;for(let i=0;i<old.length;i++)if(bestQ[old[i]]!==+raw[i])changed++;
 return {digits,stats:{B,freeKeys:keys.length,pairs:pairs.length,entries:E.length,initialCost:initial,initialActive,bestCost:best,bestIt,iterations:it-1,elapsedMs:Date.now()-start,trace,frequency:freq,changedOld:changed,added:keys.length-old.length,seed}}
}
function verifyF7B32(raw){const B=32,M=7*B,W=M+1,H=2*M+1;raw=raw.trim();if(!/^[234]+$/.test(raw))throw Error("bad witness");const table=new Uint8Array(W*H).fill(2),seen=new Uint8Array(W*H);function pos(x,y){x=Math.abs(x);if(x>M||Math.abs(y)>M)throw Error("outside");return(y+M)*W+x}for(let x=0;x<=M;x++){let p=pos(x,0);table[p]=x?4:0;seen[p]=1}seen[pos(2,1)]=seen[pos(1,-1)]=1;const tr=r=>[2*r-Math.min(B,r+B),2*r-Math.max(-B,r-B)];let n=0;function put(r,v){let p=pos(2*r-v,r-v);if(!seen[p]){if(n>=raw.length)throw Error("short");table[p]=+raw[n++];seen[p]=1}}for(let r=-2*B;r<=2*B;r++)for(let u=r+1;u<=2*B;u++)for(let t of [r,u]){let [lo,hi]=tr(t);for(let v=lo;v<=hi;v++){put(r,v);put(u,v)}}if(n!==raw.length)throw Error("length mismatch");let hist=Array(17).fill(0),violations=0,maxAbs=0,example=null,checked=0,excess=0;const Q=(x,y)=>table[pos(x,y)];for(let a=-B;a<=B;a++)for(let b=-B;b<=B;b++)for(let c=-B;c<=B;c++)for(let d=-B;d<=B;d++){let k=a-2*b-c+2*d,z=Q(a+k,b+k)+Q(c-k,d-k)-Q(a,b)-Q(c,d);hist[z+8]++;checked++;maxAbs=Math.max(maxAbs,Math.abs(z));if(Math.abs(z)>2){violations++;excess+=Math.abs(z)-2;if(!example)example=[a,b,c,d,z]}}return {B,freeKeys:n,checked,histogram:Object.fromEntries(hist.map((v,i)=>[i-8,v]).filter(x=>x[1])),violations,maxAbs,excess,example,lowerWitness4D:Q(4,2)+Q(-3,-3)-Q(1,-1)-Q(0,0)}}
