// Exact external Gaussian arithmetic; no floating norm comparisons.
const Q=1105,N=Q*Q,ps=[5,13,17],allowed=new Uint8Array(N),seen=new Uint8Array(N),px=new Int32Array(N),py=new Int32Array(N);
const K=[];for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(a||b)K.push([a,b]);
let count=0;for(let y=0;y<Q;y++)for(let x=0;x<Q;x++)if(ps.every(p=>(x*x+y*y)%p!==0)){allowed[y*Q+x]=1;count++;}
let comps=0,finiteMax=0,winding=[];
const mod=x=>(x%Q+Q)%Q;
for(let i=0;i<N;i++)if(allowed[i]&&!seen[i]){
  let q=[i],bad=0,first=null;seen[i]=1;px[i]=i%Q;py[i]=Math.floor(i/Q);
  for(let t=0;t<q.length;t++){let j=q[t],x=px[j],y=py[j];for(const [a,b]of K){
    let X=x+a,Y=y+b,k=mod(Y)*Q+mod(X);if(!allowed[k])continue;
    if(!seen[k]){seen[k]=1;px[k]=X;py[k]=Y;q.push(k)}
    else if(px[k]!==X||py[k]!==Y){bad++;if(first===null)first=[X-px[k],Y-py[k]]}
  }}
  comps++;if(bad)winding.push({size:q.length,bad,first});else finiteMax=Math.max(finiteMax,q.length);
}
const S=[];for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)if(a*a+b*b>0&&a*a+b*b<=4)S.push([a,b]);
function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
function gp(x,y){if(x===0||y===0){let a=Math.abs(x+y);return a%4===3&&prime(a)}return prime(x*x+y*y)}
let vertices=[[1,1]],visited=new Set(["1,1"]),tested=new Set(["1,1"]);
for(let i=0;i<vertices.length;i++){let [x,y]=vertices[i];for(let [a,b]of S){let xx=x+a,yy=y+b,k=xx+","+yy;if(!tested.has(k)){tested.add(k);if(gp(xx,yy)){visited.add(k);vertices.push([xx,yy])}}}}
const exc=[];for(let x=-37;x<=37;x++)for(let y=-37;y<=37;y++)if(gp(x,y)&&((x*x+y*y)%2===0||[3,5,13,17,29,37].some(p=>(x*x+y*y)%p===0)))exc.push([x,y]);
let hist={},edge2=0;for(const [x,y]of vertices){let d=S.filter(([a,b])=>visited.has((x+a)+","+(y+b))).length;hist[d]=(hist[d]||0)+1;edge2+=d;}
return {smallSieve:{count,comps,finiteMax,winding},root:{vertices:vertices.length,edges:edge2/2,hist,nonprime:tested.size-vertices.length,testedIncludingSeed:tested.size,excCount:exc.length,excMissing:exc.filter(([x,y])=>!visited.has(x+","+y)),maxNorm:Math.max(...vertices.map(([x,y])=>x*x+y*y)),maxCoord:Math.max(...vertices.map(([x,y])=>Math.max(Math.abs(x),Math.abs(y))))}};
