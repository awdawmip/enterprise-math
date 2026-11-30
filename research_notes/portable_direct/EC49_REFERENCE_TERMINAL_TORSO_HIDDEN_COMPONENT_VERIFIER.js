// Deterministic supplementary EC49 finite verification; run with node.
function test(){
 let seed=2026113011;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 const O={models:0,thetaModels:0,otherModels:0,highPrecisionModels:0,nonzeroBaseline:0,nonzeroExtremes:0,hiddenComponents:0,localTableEntries:0,rawReferenceCuts:0,rawCandidateCuts:0,projectionChecks:0,radiusCases:0,lowerPass:0,fullPass:0,upperRejectAfterLower:0,recursiveNodes:0,recursiveBranches:0,anchorChecks:0,leafChecks:0,disagreements:0};
 const ok=(p,m)=>{if(!p){O.disagreements++;throw Error(m)}},bit=(x,i)=>(x>>i)&1,pop=x=>{let n=0;while(x){x&=x-1;n++}return n},min=(a,b)=>a===null||b<a?b:a;
 function cost(E,x){let c=0n;for(let [u,v,w] of E)if(bit(x,u)&&!bit(x,v))c+=w;return c}
 function raw(k,n,E,D,isK){let s=n-2,t=n-1,ans=Array(1<<k).fill(null);for(let x=0;x<1<<(n-2);x++){let d=cost(E,x|(1<<s)),u=x&((1<<k)-1);ans[u]=min(ans[u],d);O[isK?"rawCandidateCuts":"rawReferenceCuts"]++}let base=ans.reduce(min,null);return {base,a:ans.map(x=>x-base),raw:ans}}
 function comps(mask,adj){let out=[];while(mask){let c=mask&-mask,old=0;while(old!==c){old=c;for(let i=0;i<adj.length;i++)if(bit(c,i))c|=adj[i]&mask}out.push(c);mask^=c}return out}
 function project(k,n,E){
  let s=n-2,t=n-1,adj=Array(n).fill(0);for(let [u,v,c] of E)if(c>0n&&u<n-2&&v<n-2&&u!==v){adj[u]|=1<<v;adj[v]|=1<<u}
  let hidden=((1<<(n-2))-1)^((1<<k)-1),Cs=comps(hidden,adj),fac=[],direct=E.filter(([u,v])=>!bit(hidden,u)&&!bit(hidden,v)),tor=Array(k).fill(0);
  for(let [u,v,c] of direct)if(c>0n&&u<k&&v<k&&u!==v){tor[u]|=1<<v;tor[v]|=1<<u}
  for(let C of Cs){let B=0;for(let i=0;i<n-2;i++)if(bit(C,i))B|=adj[i]&((1<<k)-1);let ids=Array.from({length:k},(_,i)=>i).filter(i=>bit(B,i));ok(ids.length<=2,"boundary");if(ids.length===2){tor[ids[0]]|=1<<ids[1];tor[ids[1]]|=1<<ids[0]}
   let edges=E.filter(([u,v])=>bit(C,u)||bit(C,v)),tab=[];for(let m=0;m<1<<ids.length;m++){let p=ids.reduce((x,i,j)=>x|(bit(m,j)<<i),1<<s),best=null;for(let h=C;;h=(h-1)&C){best=min(best,cost(edges,p|h));if(!h)break}tab.push(best);O.localTableEntries++}
   if(ids.length===2){let [a,b,c,d]=tab;ok(b+c>=a+d,"submod factor"); // bit 0 is first terminal: table 00,10,01,11
    for(let m=0;m<4;m++){let x=BigInt(bit(m,0)),y=BigInt(bit(m,1));ok(tab[m]===a+(d-c)*x+(c-a)*y+(b+c-a-d)*x*(1n-y),"factor reconstruction")}}
   fac.push({ids,tab});O.hiddenComponents++
  }
  let vals=[];for(let u=0;u<1<<k;u++){let v=cost(direct,u|(1<<s));for(let f of fac){let m=f.ids.reduce((x,i,j)=>x|(bit(u,i)<<j),0);v+=f.tab[m]}vals.push(v)}
  return {vals,tor}
 }
 function rec(H,K,D,r,active,fixed,adj){
  O.recursiveNodes++;let states=[];for(let sub=active;;sub=(sub-1)&active){states.push(fixed|sub);if(!sub)break}
  let anchor=states.reduce((a,b)=>H[a]<=H[b]?a:b);if(H[anchor]>r)return true;O.anchorChecks++;if(K[anchor]>H[anchor]*D)return false;
  let n=pop(active);if(n<8){for(let u of states)if(H[u]<=r){O.leafChecks++;if(K[u]>H[u]*D)return false}return true}
  let S=null,parts=null;for(let sub=active;;sub=(sub-1)&active){if(S===null||pop(sub)<pop(S)){let c=comps(active^sub,adj);if(c.every(x=>pop(x)<=n/8)){S=sub;parts=c}}if(!sub)break}
  let groups=[],g=0;for(let c of parts){if(pop(g|c)>n/4){groups.push(g);g=0}g|=c}if(g)groups.push(g);ok(groups.length<=8,"group count");
  for(let z=S;;z=(z-1)&S){let cellFixed=fixed|z,rem=active^S,aa=null;for(let y=rem;;y=(y-1)&rem){let u=cellFixed|y;if(aa===null||H[u]<H[aa])aa=u;if(!y)break}
   if(H[aa]<=r){O.anchorChecks++;if(K[aa]>H[aa]*D)return false;for(let i=0;i<groups.length;i++)for(let j=i;j<groups.length;j++){let child=groups[i]|groups[j];ok(pop(child)<=n/2,"shrink");O.recursiveBranches++;if(!rec(H,K,D,r,child,aa&~child,adj))return false}}
   if(!z)break
  }return true
 }
 for(let j=0;j<60;j++){
  let k=j<36?8+j%3:5+j%3,hidden=0,E=[],paths=[],theta=j<36;
  let add=(u,v)=>{E.push([u,v,1n+BigInt(rnd(5))]);if(rnd(4)!==0)E.push([v,u,1n+BigInt(rnd(5))])};
  if(theta){let q=3+j%2;paths=Array.from({length:q},()=>[0]);for(let i=2;i<k;i++)paths[(i-2)%q].push(i);for(let p of paths)p.push(1);for(let p of paths)for(let i=1;i<p.length;i++){let a=p[i-1],b=p[i];if(hidden<3&&rnd(3)===0){let z=k+hidden++;add(a,z);add(z,b)}else add(a,b)}O.thetaModels++}
  else {for(let i=1;i<k;i++){let a=rnd(i);if(hidden<3&&rnd(2)===0){let z=k+hidden++;add(a,z);add(z,i)}else add(a,i)}if(hidden<=1){let a=k+hidden++,b=k+hidden++;add(a,b);add(a,0);add(b,0);add(a,1);add(b,1)}O.otherModels++}
  let n=k+hidden+2,s=n-2,t=n-1;E.push([s,t,1n+BigInt(rnd(4))]);for(let i=0;i<n-2;i++){if(rnd(5)===0)E.push([s,i,1n+BigInt(rnd(5))]);if(rnd(5)===0)E.push([i,t,1n+BigInt(rnd(5))])}
  let D=j%3===0?10n**35n+19n:7n;if(j%3===0)O.highPrecisionModels++;
  let H=raw(k,n,E,1n,false),F=project(k,n,E);if(H.base>0n)O.nonzeroBaseline++;if(H.a[0]>0n||H.a.at(-1)>0n)O.nonzeroExtremes++;
  for(let u=0;u<1<<k;u++){ok(H.raw[u]===F.vals[u],"raw projection");O.projectionChecks++}
  let CE=E.map(([u,v,c])=>[u,v,c*D]);if(j%4===1)CE.push([rnd(k),t,1n]);if(j%4===2)CE.push([s,rnd(k),1n]);if(j%4===3){let i=rnd(CE.length);CE[i][2]=CE[i][2]-1n}
  let K=raw(k,n,CE,D,true);
  for(let r=0n;r<=3n;r++){O.radiusCases++;let lower=H.a.every((h,u)=>h<=r?K.a[u]>=h*D:K.a[u]>r*D),upper=H.a.every((h,u)=>h>r||K.a[u]<=h*D);if(lower){O.lowerPass++;let got=rec(H.a,K.a,D,r,(1<<k)-1,0,F.tor);ok(got===upper,"rec upper");if(got)O.fullPass++;else O.upperRejectAfterLower++}}
  O.models++
 }
 return O
}
console.log(JSON.stringify(test()));
