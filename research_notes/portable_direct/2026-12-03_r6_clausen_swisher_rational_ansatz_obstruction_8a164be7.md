# Clausen-Swisher: pole-propagation obstruction and linear-degree lower bound for coefficientwise rational reconstruction

2026-12-03; informed PORTABLE / AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_AUTHOR_CHECK / NOT_REVIEWED.
Mother ENTERPRISE_BOTTOM_LAYER_LOGIC_BLIND_VALIDATION. Author EM-DIRECT-780BBE, own Activity RA-0ABD84561C86E53067DB0322. Not blind validation, native BRC arithmetic, canonical Task execution, Result, review or promotion. Platform run 8a164be7-6870-832c-a6d0-73b8e9da493f. Reserve d02249793a22f8524fc6a765df3f26b19fba458b and start 1a2ebfaa81507a0ff1321174605db48d3f315a63 verified exact ledger bytes. Own recovery r6-8a164be7-recovery returned no runs/uploads or pending requests. Owner query r6-8a164be7-owners subsequently SUCCEEDED, fixed inventory INV-52b4d12c13173ae0ea88e4d54d41c7d6 as of 2026-12-02T20:54:16.826936Z, 552 tasks, LEASED list empty; read-only as-of observation, no current write authority. Start preceded this global read completion, using permitted separate non-overwriting scientific work. No native mutation.

## Frozen sources and scope

- d02249793a22f8524fc6a765df3f26b19fba458b:research_notes/portable_direct/CLAUSEN_SWISHER_FORCED_SYMMETRIC_SQUARE_20261202_f61fb1cb.md (blob c7ed5076fbb2fbe997ed770f7f9dd50408d81cb4), exact forced symmetric-square equation and descending normalized recurrence, author proof not independently reviewed.
- 9617894d8215f25bcf5c2b7a321648416f4f1d3b:research_notes/portable_direct/CLAUSEN_SWISHER_EULER_SHORT_BOUNDARY_20261202_59e8a726.md (blob fcce02022ffba7a2c51f3a9c4a5c188551d52a51), finite Euler transfer, valuation zones, target-class unit slope.
- Frozen science inherited through those exact sources, not repinned to control head. In particular TP2-4F101DF8AD14340C933C, frozen older unreviewed RR-D082EB0CD630968536FB and reviewed CM parent retain their original status. No access to withheld blind data.

Let p=6m+5 be prime, m>=0. All formulas below are in F_p except the explicit characteristic-zero statement. Prior recurrence uses u_j=(5/6)_j(2/3)_j/(j!)^2 for 0<=j<=m, all units, and r_j=u_j f_j, where R(z)=sum r_j z^j is the retained high-boundary polynomial. Write A(x)=x(x-1/6), B(x)=(x-1/2)(x-2/3). The prior formula is

A(j) f_j-B(j) f_(j-1)=1/(18j) for 1<=j<=m, f_m=-2.

We investigate whether a bounded-degree rational function in the coefficient index can replace this residual recurrence. This is the coefficientwise rational ansatz only; it is not the general differential reduction R=A(z)U+B(z)theta U suggested in the predecessor.

## 1. No characteristic-zero rational particular solution

Over characteristic zero, no rational H(x) satisfies
A(x)H(x)-B(x)H(x-1)=1/(18x).
Indeed, the pole at x=0 of the right hand side forces an integer pole of H at 0 or -1. Let s and t be the smallest and largest integer poles (there are finitely many). If t>=0, evaluate the principal part at x=t+1: H(x) regular, B(t+1) nonzero, H(x-1) has a pole, while RHS regular, a contradiction. Hence t<=-1. At x=s<=-1, A(s) nonzero, H(x-1) regular by minimality, RHS regular, again a contradiction. This argument allows arbitrary complex coefficients, not just rational coefficients.

## 2. Finite characteristic: exact pole propagation defeats even p-dependent rational functions

The rational-function identity above also cannot hold in F_p(x) for an H regular at every sample 0,...,m (indeed, at just 0 and m).

Proof: the zeros of A in F_p are 0 and m+1; the zeros of B are 3m+3 and 4m+4, all simple and distinct for every p=6m+5, including p=5. The two B zeros lie in [m+2,p-1]. At x=0, regularity of H at 0, the simple pole of 1/(18x) and B(0)!=0 force a simple pole of H at -1=p-1. Descend through the distinct residues x=p-1,p-2,...,m+1. If H has pole order e at x, let a,b be the respective zero multiplicities of A,B there. Whenever e>a, the first term has pole order e-a>0; since the right hand side is regular at x, the second term has exactly that pole order, forcing H to have pole order e-a+b at x-1. In this range e starts at 1, A has no zero before m+1, and each of the two B zeros raises the order by 1. Thus H has order 3 at m+1. At this last residue A has a simple zero and B is nonzero: the order falls to 2, forcing a pole of order 2 at m. This contradicts regularity there. The argument uses local orders of rational functions, not evaluation at undefined points; the variable shift has derivative 1 and preserves local order. It works over any coefficient field extending F_p with the same characteristic.

## 3. Degree lower bound for finite interpolation

Suppose H=P/Q with coprime nonzero polynomials P,Q in F_p[x], degrees n,d, and Q(j)!=0 and H(j)=f_j for all j=0,...,m. Nonzero P follows from f_m=-2. Form the polynomial

T(x)=18x [A(x)P(x)Q(x-1)-B(x)P(x-1)Q(x)]-Q(x)Q(x-1).

By section 2, T cannot be identically zero. The recurrence gives roots 1,...,m. It also gives a root at m+1 even if Q(m+1)=0: A(m+1)=0, B(m+1)=1/6, 18(m+1)=3, and P(m)=-2Q(m), so the remaining factor is Q(m+1)[-3 B(m+1)P(m)-Q(m)]=0. These m+1 roots are distinct. The highest-degree terms of the two products in brackets cancel since A,B are monic quadratics and shifts preserve leading coefficients. Hence deg T <= max(n+d+2,2d). Therefore

max(n+d+2,2d) >= m+1.

In particular if max(n,d)<=D then D>=max(0,ceil((m-1)/2)), i.e. at least (p-11)/12 up to rounding. If Q=1, any polynomial representation has degree at least max(0,m-1); degree <=m is available by ordinary interpolation on m+1 distinct nodes. For fixed degrees independent of p, the ansatz fails for all sufficiently large admissible primes, even allowing coefficients to depend arbitrarily on p. A polynomial interpolation therefore cannot replace the recurrence by a fixed-size polynomial. The lower bound is linear in p for the balanced rational degree as well.

An optional sharper degree count when n=d-1: the next coefficient in the bracket is proportional to n-d+1 and also cancels, giving deg T<=max(n+d+1,2d); this does not improve the balanced general bound. The main statement needs only the first leading cancellation.

This result concerns exact interpolation at every coefficient index with no poles at sample points. It gives no lower bound on general arithmetic complexity, evaluation at a single z, differential representations, special-function summations, or native BRC complexity. It does not rule out nonrational or p-dependent high-degree encodings. The proof retains the exact residual instead of replacing it with a simple fit.

## 4. Exact independent finite author check

This code computes f by descending recurrence, checks every recurrence including top endpoint, verifies locations of roots and pole-order progression, then computes exact finite-difference polynomial degree. All operations are integer/BigInt arithmetic; no native BRC execution. This is an auxiliary check of the external algebraic statement, not a blind experiment or independent review.

```js
function verify(){const mod=(x,p)=>(x%p+p)%p;function inv(a,p){let b=p,x=1n,y=0n;a=mod(a,p);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}if(a!==1n)throw Error("nonunit");return mod(x,p)};let primes=0,rec=0,root=0,chain=0,degM=0,degM1=0;let examples=[];for(let pn=5;pn<=1001;pn+=6){let ok=true;for(let d=2;d*d<=pn;d++)if(pn%d===0){ok=false;break}if(!ok)continue;let p=BigInt(pn),m=(pn-5)/6,a=inv(6n,p),b=inv(2n,p),c=2n*inv(3n,p);let f=Array(m+1).fill(0n);f[m]=mod(-2n,p);for(let j=m;j>=1;j--){let x=BigInt(j);f[j-1]=mod((x*(x-a)*f[j]-inv(18n*x,p))*inv((x-b)*(x-c),p),p)};for(let j=1;j<=m+1;j++){let x=BigInt(j);if(mod(x*(x-a)*(f[j]??0n)-(x-b)*(x-c)*f[j-1]-inv(18n*x,p),p)!==0n)throw Error("recurrence");rec++}if(a!==BigInt(m+1)||b!==BigInt(3*m+3)||c!==BigInt(4*m+4))throw Error("roots");root+=3;let order=1;for(let x=pn-1;x>=m+1;x--){let t=BigInt(x);let aa=Number(mod(t*(t-a),p)===0n),bb=Number(mod((t-b)*(t-c),p)===0n);if(order<=aa)throw Error("chain stops");order=order-aa+bb;chain++}if(order!==2)throw Error("final order");let arr=f.slice(),degree=0;for(let j=0;j<=m;j++){if(arr[0]!==0n)degree=j;arr=arr.slice(1).map((x,k)=>mod(x-arr[k],p))}if(degree===m)degM++;else if(degree===m-1)degM1++;else throw Error("polynomial degree lower bound");if(pn<100||degree!==m)examples.push({p:pn,m,degree,lower:Math.max(0,Math.ceil((m-1)/2))});primes++}return {primes,rec,root,chain,degM,degM1,examples}}
console.log(JSON.stringify(verify()));
```

Actual V8 output:
```json
{"primes":86,"rec":6590,"root":258,"chain":32864,"degM":86,"degM1":0,"examples":[{"p":5,"m":0,"degree":0,"lower":0},{"p":11,"m":1,"degree":1,"lower":0},{"p":17,"m":2,"degree":2,"lower":1},{"p":23,"m":3,"degree":3,"lower":1},{"p":29,"m":4,"degree":4,"lower":2},{"p":41,"m":6,"degree":6,"lower":3},{"p":47,"m":7,"degree":7,"lower":3},{"p":53,"m":8,"degree":8,"lower":4},{"p":59,"m":9,"degree":9,"lower":4},{"p":71,"m":11,"degree":11,"lower":5},{"p":83,"m":13,"degree":13,"lower":6},{"p":89,"m":14,"degree":14,"lower":7}]}
```

The observation of degree exactly m for 86 primes p<=1001 is not an all-prime proof of that stronger claim. The all-prime proof gives m-1 <= degree <=m. No timing or CPU comparisons are inferred.

## 5. Durable next frontier

The prior target-class bridge Q(1/2)/p=(-1+p B_E)L^(-1) mod p^2, equivalently W=-p mod p^3, remains open. A fixed-degree rational coefficient ansatz is now ruled out; do not repeat it. Next investigate the rational differential representation in z, or a hypergeometric/adjoint summation of the boundary evaluated at z=1/2. A secondary exact question is whether the observed top finite difference Delta^m f_0 is always nonzero (degree exactly m). The current proof neither resolves the bridge nor proves native correspondence. P000 and the residual-fidelity position are preserved; this is external hypergeometric arithmetic on previously disclosed sources only.
