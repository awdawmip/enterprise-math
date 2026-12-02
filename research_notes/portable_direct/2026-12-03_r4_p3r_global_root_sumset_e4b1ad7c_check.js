const check = function(){
const assert=(b,m)=>{if(!b)throw Error(m)};
const V=[0,1,2,3],P=[];for(const a of V)for(const b of V)for(const c of V)for(const d of V)if(new Set([a,b,c,d]).size===4)P.push([a,b,c,d]);
const odd=p=>p.flatMap((v,i)=>p.slice(i+1).filter(w=>v>w)).length%2===1;
const perms=P.filter(odd),types=[[1,0,3,2],[2,3,0,1],[3,2,1,0]],F=[0,1,2,3,4,5,6,7];
const pairs=V.flatMap(a=>V.filter(b=>b>a).map(b=>[a,b])),dir=V.flatMap(a=>V.filter(b=>b!==a).map(b=>[a,b]));
const di=(t,a,b)=>12*t+dir.findIndex(z=>z[0]===a&&z[1]===b);
const ds=n=>{const p=Array.from({length:n},(_,i)=>i);return {f(i){while(p[i]!==i)i=p[i];return i},u(a,b){p[this.f(a)]=this.f(b)}}};
const vec=(t,f,a,edge=false)=>{let r=Array(20).fill(0);if(!edge){r[4*t+a]=1;for(let k=0;k<3;k++){r[8+3*t+k]=Number(types[k][a]===f);r[14+3*t+k]=Number(types[k][a]!==f)}}else{r[4*t+a]=1;r[4*t+f]=1;for(let k=0;k<3;k++){r[8+3*t+k]=Number(types[k][a]!==f);r[14+3*t+k]=1+Number(types[k][a]===f)}}return r};
const add=(a,b,sgn=1)=>a.map((x,i)=>x+sgn*b[i]);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const mod=(x,p)=>((x%p)+p)%p;
function solve(A,b,n,p){let M=A.map((r,i)=>[...r,b[i]].map(x=>mod(x,p))),pivot=[],k=0;
 for(let j=0;j<n;j++){let i=k;while(i<M.length&&!M[i][j])i++;if(i===M.length)continue;[M[k],M[i]]=[M[i],M[k]];let u=1;while(mod(u*M[k][j],p)!==1)u++;M[k]=M[k].map(x=>mod(x*u,p));for(let h=0;h<M.length;h++)if(h!==k&&M[h][j])M[h]=M[h].map((x,c)=>mod(x-M[h][j]*M[k][c],p));pivot.push(j);k++}
 if(M.some(r=>r.slice(0,n).every(x=>!x)&&r[n]))return null;
 let q0=Array(n).fill(0);pivot.forEach((j,i)=>q0[j]=M[i][n]);let ker=[];for(let j=0;j<n;j++)if(!pivot.includes(j)){let v=Array(n).fill(0);v[j]=1;pivot.forEach((c,i)=>v[c]=mod(-M[i][j],p));ker.push(v)}return {q0,ker}}
function roots(comps,i=0,r=[]){return i===comps.length?[r]:comps[i].flatMap(a=>roots(comps,i+1,[...r,a]))}
let counts={pairings:0,connected:0,valid:0,multiVertex:0,branchPrimeChecks:0,rootStateChecks:0,globalKills:0,nonconstantSurvivors:0,constantSurvivors:0,inconsistentBase:0,geometricSphereVectors:0,multiVertexSphereVectors:0,affineChecks:0},examples={};
function process(glue){counts.pairings++;if(!glue.some(([a,b])=>Math.floor(a/4)!==Math.floor(b/4)))return;counts.connected++;
 let vd=ds(8),ed=ds(24),rows=[],M=[],e=Array(20).fill(1);
 for(const [a,b,s] of glue){let t=a>>2,u=b>>2,f=a%4,g=b%4;for(const i of V.filter(x=>x!==f)){let A=4*t+i,B=4*u+s[i];vd.u(A,B);rows.push([A,B]);const r=vec(t,f,i);M.push(add(r,vec(u,g,s[i]),-1));e=add(e,r,-1);for(const j of V.filter(x=>x!==i&&x!==f))ed.u(di(t,i,j),di(u,s[i],s[j]))}}
 for(let t=0;t<2;t++)for(const [a,b] of pairs)if(ed.f(di(t,a,b))===ed.f(di(t,b,a)))return;
 let comps=[...new Set(F.map(a=>vd.f(a)))].map(r=>F.filter(a=>vd.f(a)===r));
 if(comps.some(c=>new Set(c.flatMap(A=>V.filter(b=>b!==A%4).map(b=>ed.f(di(A>>2,A%4,b))))).size-3*c.length/2+c.length!==2))return;
 counts.valid++;if(comps.length>1)counts.multiVertex++;
 let classes={};for(let t=0;t<2;t++)for(const [a,b] of pairs){let k=[ed.f(di(t,a,b)),ed.f(di(t,b,a))].sort((a,b)=>a-b).join(",");(classes[k]??=[]).push([t,a,b])}
 for(const es of Object.values(classes))e=add(e,vec(...es[0],true));
 for(const c of comps)assert(c.reduce((s,a)=>s+e[a],0)===2,"Euler vertex link");
 let L=Array.from({length:8},()=>null);for(const c of comps){L[c[0]]=Array(12).fill(0);for(let pass=0;pass<8;pass++)rows.forEach(([a,b],j)=>{if(L[a]&&!L[b])L[b]=add(L[a],M[j].slice(8));if(L[b]&&!L[a])L[a]=add(L[b],M[j].slice(8),-1)});assert(c.every(a=>L[a]),"forest")}
 let C=rows.map(([a,b],j)=>add(add(L[a],L[b],-1),M[j].slice(8))),D=e.slice(8);for(let i=0;i<8;i++)D=add(D,L[i],e[i]);
 const R=roots(comps),rootD=R.map(r=>r.reduce((d,i)=>add(d,L[i],-2),D));
 for(let o=0;o<6;o++){let oc=6+o,other=o<3?3:0;
  // Exact geometry for all fixed-o vectors with at most one other quadrilateral type, count 0..3.
  for(let j=-1;j<3;j++)for(let q= j<0?0:1;q<=(j<0?0:3);q++){
    let z=Array(12).fill(0);z[oc]=1;if(j>=0)z[other+j]=q;if(C.some(r=>dot(r,z)!==0))continue;let t=L.map(r=>dot(r,z));for(const c of comps){let mn=Math.min(...c.map(i=>t[i]));for(const i of c)t[i]-=mn}
    let x=[...t,...z];assert(M.every(r=>dot(r,x)===0),"matching geometry");
    let chi=dot(e,x);assert(chi===Math.max(...rootD.map(d=>dot(d,z))),"max gauge");counts.affineChecks++;
    if(chi===2){counts.geometricSphereVectors++;if(comps.length>1){counts.multiVertexSphereVectors++;if(!examples.multiVertexEuler2)examples.multiVertexEuler2={glue,comps,x,e,chi,rootValues:rootD.map(d=>dot(d,z)),roots:R}}}
  }
  for(let mask=0;mask<8;mask++){let J=[0,1,2].filter(j=>mask&(1<<j)).map(j=>other+j),A=C.map(r=>J.map(j=>r[j])),b=C.map(r=>-r[oc]),n=J.length;
    for(const p of [2,3,5]){counts.branchPrimeChecks++;let base=solve(A,b,n,p),kill;
      if(!base){kill=true;counts.inconsistentBase++}else{
       const lin=r=>base.ker.map(v=>mod(dot(J.map(j=>r[j]),v),p)),val=r=>mod(r[oc]+dot(J.map(j=>r[j]),base.q0),p);
       let nonconstant=lin(D).some(Boolean)||(p!==2&&L.some(r=>lin(r).some(Boolean)));
       if(nonconstant){kill=false;counts.nonconstantSurvivors++}else{
        let reach=new Set([0]);for(const c of comps){let nreach=new Set();for(const a of reach)for(const i of c)nreach.add(mod(a+2*val(L[i]),p));reach=nreach}
        kill=!reach.has(mod(val(D)-2,p));if(!kill)counts.constantSurvivors++;
       }
      }
      // Independent per-root augmented systems, not use the compressed decision.
      let alive=0;for(const d of rootD){counts.rootStateChecks++;if(solve([...A,J.map(j=>d[j])],[...b,2-d[oc]],n,p))alive++}
      assert(kill===(alive===0),"global equivalence");
      if(kill)counts.globalKills++;
      if(comps.length>1&&alive>0&&alive<R.length&&!examples.mixedRoot)examples.mixedRoot={glue,comps,o,mask,p,roots:R,alive,total:R.length,base,rootRows:rootD.map(d=>({coeff:J.map(j=>d[j]),rhs:2-d[oc]}))};
    }
  }
 }
}
function gen(faces,glue){if(!faces.length){process(glue);return}let a=faces[0];for(let k=1;k<faces.length;k++){let b=faces[k];for(const p of perms.filter(p=>p[a%4]===b%4))gen(faces.filter((_,i)=>i!==0&&i!==k),[...glue,[a,b,p]])}}
gen(F,[]);
assert(counts.pairings===8505,"all labelled pairings");
return {counts,examples};
};
console.log(JSON.stringify(check(),null,2));
