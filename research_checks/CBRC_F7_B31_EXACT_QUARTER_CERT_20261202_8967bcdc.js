/* CBRC F7 B31 exact finite-box certificate. No solver, approximation, dependencies or I/O.
   Input is the full ASCII Q digit table at 853129519f80a09a5ceed18bd7eb3747614d5709:
   research_artifacts/F7_B31_EXACT_QUARTER_WITNESS_20261202_8967bcdc.txt.
   Call new Function(source + '; return verifyF7B31;')()(witnessText).
   Q=4q. Original F7 coordinate model, not a native dynamics execution. */
function verifyF7B31(witnessText) {
  const B=31, M=7*B, W=M+1, H=2*M+1;
  const raw=witnessText.trim();
  if (!/^[234]+$/.test(raw)||raw.length!==19946) throw Error("bad witness");
  const table=new Uint8Array(W*H).fill(2), seen=new Uint8Array(W*H);
  function pos(x,y) {
    x=Math.abs(x); if(x>M||Math.abs(y)>M)throw Error("outside table");
    return (y+M)*W+x;
  }
  for(let x=0;x<=M;x++) {const p=pos(x,0);table[p]=x?4:0;seen[p]=1;}
  seen[pos(2,1)]=seen[pos(1,-1)]=1;
  const tr=r=>[2*r-Math.min(B,r+B),2*r-Math.max(-B,r-B)];
  let n=0;const freq={2:0,3:0,4:0};
  function put(r,v) {
    const p=pos(2*r-v,r-v);
    if(!seen[p]) {
      if(n>=raw.length)throw Error("excess key");
      const q=Number(raw[n++]);table[p]=q;seen[p]=1;freq[q]++;
    }
  }
  for(let r=-2*B;r<=2*B;r++)for(let u=r+1;u<=2*B;u++){
    for(const t of [r,u]) {
      const [lo,hi]=tr(t);
      for(let v=lo;v<=hi;v++){put(r,v);put(u,v);}
    }
  }
  if(n!==19946)throw Error("missing key");
  function Q(x,y){return table[pos(x,y)];}
  let lowerWitness=Q(4,2)+Q(-3,-3)-Q(1,-1)-Q(0,0);
  if(lowerWitness!==2||Q(2,1)!==2||Q(-1,-1)!==2)throw Error("marks/lower bound");
  let hist=new Map, checked=0,maxAbs=0;
  for(let a=-B;a<=B;a++)for(let b=-B;b<=B;b++)for(let c=-B;c<=B;c++)for(let d=-B;d<=B;d++){
    const k=a-2*b-c+2*d;
    const z=Q(a+k,b+k)+Q(c-k,d-k)-Q(a,b)-Q(c,d);
    checked++;maxAbs=Math.max(maxAbs,Math.abs(z));
    hist.set(z,(hist.get(z)||0)+1);
    if(Math.abs(z)>2)throw Error("violating row "+JSON.stringify([a,b,c,d,z]));
  }
  const expected=[321066,3457500,7687643,3822158,464594];
  if(checked!==63**4||maxAbs!==2||expected.some((v,i)=>hist.get(i-2)!==v))throw Error("histogram mismatch");
  return {B,freeKeys:n,frequency:freq,checked,maxAbs4D:maxAbs,lowerWitness4D:lowerWitness,histogram:Object.fromEntries([...hist].sort((a,b)=>a[0]-b[0])),violations:0,optimalError:"1/2"};
}
