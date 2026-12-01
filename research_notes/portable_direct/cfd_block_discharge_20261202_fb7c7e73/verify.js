// Exact finite author-checker. No IO, external dependencies or floating-point arithmetic in assertions.
// Evaluate new Function(source + '; return verifyCFD();')() in a JS runtime.
function verifyCFD() {
  const abs=x=>x<0n?-x:x, sum=a=>a.reduce((s,x)=>s+x,0n), norm=a=>sum(a.map(abs));
  const D=a=>a.map((x,i)=>a[(i+a.length-1)%a.length]-x);
  const DT=a=>a.map((x,i)=>a[(i+1)%a.length]-x);
  const Pnum=a=>a.map((x,i)=>7n*x+a[(i+a.length-1)%a.length]);
  const PTnum=a=>a.map((x,i)=>7n*x+a[(i+1)%a.length]);
  const dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
  const pow=t=>8n**BigInt(t);
  const osc=a=>a.reduce((m,x)=>x>m?x:m)-a.reduce((m,x)=>x<m?x:m);
  const out={initial_vectors:0,candidate_cases:0,candidate_steps:0,full_steps:0,conservation_positivity:0,augmented_identity:0,observer_real_checks:0,observer_full_checks:0,block_jump_checks:0,ledger_checks:0,accepted_nonzero_discharges:0,free_nonzero_discharges:0,fall_back_steps:0,raw_removed_quanta:"0",retained_nonzero_entries:0,raw_nonzero_entries:0,final_candidate_nonzero_entries:0,final_full_nonzero_entries:0,collision_verified:false,overflow_bound_verified:false};
  let removed=0n;
  const assert=(p,label)=>{if(!p)throw Error(label)};
  function step(q,r,block,L,used,count) {
    const n=q.length,M=sum(q);
    const f=q.map((x,i)=>(x+r[i])/8n);
    const raw=q.map((x,i)=>(x+r[i])%8n);
    let ell=Array(n).fill(0n);
    if(block)for(let i=0;i<n;i+=block){const m=raw.slice(i,i+block).reduce((a,b)=>a<b?a:b);for(let j=i;j<Math.min(i+block,n);j++)ell[j]=m}
    const v=norm(D(ell));
    if(block){let jumps=0n;for(let i=0;i<n;i+=block)jumps+=abs(ell[(i+n-1)%n]-ell[i]);assert(jumps===v,"boundary charge");out.block_jump_checks++}
    if(used+v>L){ell=ell.map(()=>0n);if(count)out.fall_back_steps++}
    const charge=norm(D(ell)),rn=raw.map((x,i)=>x-ell[i]),qn=q.map((x,i)=>x-f[i]+f[(i+n-1)%n]);
    assert(sum(qn)===M&&qn.every(x=>x>=0n&&x<=M)&&rn.every(x=>x>=0n&&x<=7n)&&f.every((x,i)=>x>=0n&&x<=q[i]),"mass/positivity");
    out.conservation_positivity++;
    const y=q.map((x,i)=>8n*x+D(r)[i]),yn=qn.map((x,i)=>8n*x+D(rn)[i]),dd=D(D(r)),de=D(ell),py=Pnum(y);
    assert(yn.every((x,i)=>8n*x===py[i]-dd[i]-8n*de[i]),"augmented equation");out.augmented_identity++;
    assert(used+charge<=L,"ledger");if(count){out.ledger_checks++;out.candidate_steps++;out.raw_nonzero_entries+=raw.filter(x=>x!==0n).length;out.retained_nonzero_entries+=rn.filter(x=>x!==0n).length;removed+=sum(ell);if(sum(ell)>0n){out.accepted_nonzero_discharges++;if(!charge)out.free_nonzero_discharges++}}else out.full_steps++;
    return [qn,rn,used+charge];
  }
  function bounds(n,T){
    const gs=[Array.from({length:n},(_,i)=>i===0?1n:0n),Array.from({length:n},(_,i)=>i<n/2?1n:0n),Array.from({length:n},(_,i)=>i%2?-1n:1n),Array(n).fill(1n)];
    return gs.map(g=>{let gnum=g.slice(), norms=[];for(let j=0;j<T;j++){norms.push(norm(DT(DT(gnum))));gnum=PTnum(gnum)}const base=[0n];for(let t=1;t<=T;t++){let S=0n;for(let j=0;j<=t-2;j++)S+=norms[j]*pow(t-j);base.push(56n*pow(t)*norm(DT(g))+7n*S)}return {g,base,o:osc(g)}})
  }
  function runGrid(n,initials,T,blocks,budgets) {
    const bs=bounds(n,T);
    for(const q0 of initials){
      out.initial_vectors++;
      let fq=q0.slice(),fr=Array(n).fill(0n),used=0n, ref=q0.slice();
      const trace=[{q:fq.slice(),ref:ref.slice()}];
      for(let t=1;t<=T;t++){[fq,fr,used]=step(fq,fr,0,0n,used,false);ref=Pnum(ref);trace.push({q:fq.slice(),ref:ref.slice()})}
      for(const block of blocks)for(const L of budgets){
        out.candidate_cases++;
        let q=q0.slice(),r=Array(n).fill(0n),u=0n;
        for(let t=1;t<=T;t++){
          [q,r,u]=step(q,r,block,L,u,true);
          const p=pow(t),f=trace[t].q,refn=trace[t].ref;
          for(const {g,base,o} of bs){
            const debt=8n*o*u*p;
            const err=128n*abs(dot(g,q.map((x,i)=>p*x-refn[i])));
            assert(err<=base[t]+debt,"reference observer bound");out.observer_real_checks++;
            const errf=128n*p*abs(dot(g,q.map((x,i)=>x-f[i])));
            assert(errf<=2n*base[t]+debt,"full observer bound");out.observer_full_checks++;
          }
        }
        out.final_candidate_nonzero_entries+=r.filter(x=>x!==0n).length;out.final_full_nonzero_entries+=fr.filter(x=>x!==0n).length;
      }
    }
  }
  function all(n,b){return Array.from({length:b**n},(_,k)=>Array.from({length:n},(_,i)=>BigInt(Math.floor(k/b**i)%b)))}
  runGrid(2,all(2,16),8,[1,2],[0n,4n,16n]);
  runGrid(4,all(4,4),16,[1,2,4],[0n,4n,16n]);
  runGrid(8,[[0,0,0,128,0,0,0,0],[0,1,2,3,4,5,6,7],[127,0,127,0,127,0,127,0],[1,1,1,1,1,1,1,1],[7,7,7,7,7,7,7,7],[2147483640,0,0,0,0,0,0,0]].map(a=>a.map(BigInt)),64,[1,2,4,8],[0n,4n,16n]);
  const first=q=>{let f=q.map(x=>x/8n),r=q.map(x=>x%8n);return [q.map((x,i)=>x-f[i]+f[(i+q.length-1)%q.length]),r]};
  const [a,ra]=first([8n,6n]),[b,rb]=first([6n,8n]);const qa=step(a,ra,0,0n,0n,false)[0],qb=step(b,rb,0,0n,0n,false)[0];
  assert(a.join()===b.join()&&sum(ra)===sum(rb)&&qa.join()!==qb.join(),"reachable collision");out.collision_verified=true;out.collision={common_q:a.map(String),rho_a:ra.map(String),rho_b:rb.map(String),next_a:qa.map(String),next_b:qb.map(String)};
  assert(2147483640n+7n===2147483647n&&2147483641n+7n>2147483647n,"int32 width bound");out.overflow_bound_verified=true;
  out.raw_removed_quanta=String(removed);return out;
}
