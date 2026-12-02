// Exact rational guards for the two-witness Borsuk R6 axis certificate.
// All decimal endpoints below are integers scaled by 10^4.
function check(){
 const D=10000n, D2=D*D;
 const out=[];
 const le=(name,a,b)=>{if(a>b)throw Error(name);out.push({name,slack:(b-a).toString()});};
 const lt=(name,a,b)=>{if(a>=b)throw Error(name);out.push({name,slack:(b-a).toString()});};
 const lower={s:4650n,t:6350n,dmin:1800n,dmax:2300n,Tmax:8850n};
 const upper={s:5119n,t:5840n,zmin:3500n,zmax:4080n};
 let {s,t,dmin,dmax,Tmax}=lower;
 lt("lower witness distance squared >1 (times 3D^2)",3n*D2,3n*s*s+3n*t*t+4n*s*t);
 le("lower weak first ball (times 7D^2)",7n*(dmax*dmax+s*s),3n*D2);
 le("lower strong first ball (times 21D^2)",7n*(3n*dmax*dmax+3n*t*t-dmin*t),9n*D2);
 le("lower weak second ball (times D^2)",Tmax*Tmax+s*s,D2);
 le("lower strong second ball (times 3D^2)",3n*Tmax*Tmax+3n*t*t-Tmax*t,3n*D2);
 ({s,t}=upper);const {zmin,zmax}=upper;
 lt("upper witness distance squared >1 (times 3D^2)",3n*D2,3n*s*s+3n*t*t+4n*s*t);
 le("upper weak first ball (times 7D^2)",7n*(zmax*zmax+s*s),3n*D2);
 le("upper strong first ball (times 21D^2)",7n*(3n*zmax*zmax+3n*t*t-zmax*t),9n*D2);
 lt("upper strong quadratic increasing",t,6n*zmin);
 lt("upper both second-ball triangle",6550n-zmin+t,D);
 lt("r<.655",3n*D2,7n*6550n*6550n);
 lt("sqrt(.7)>.835",10n*8350n*8350n,7n*D2);
 lt("sqrt(9/70)>.35",70n*3500n*3500n,9n*D2);
 lt("sqrt(9/70)<.408",9n*D2,70n*4080n*4080n);
 lt("sqrt(3)>3/2",9n,12n);
 lt("r>.408",7n*4080n*4080n,3n*D2);
 return {checks:out.length,guards:out};
}

console.log(JSON.stringify(check(),null,2));
