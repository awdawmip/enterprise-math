# OAI023: exact conjugate normalization, inert correction and oriented three-channel residual lift

Date: 2026-12-01. Mother MP-OAI023-CUBIC-GAUSS; portable independent research by ChatGPT, actual scheduled worker 6aca1a0cb1208191aec55f332c71ea1c, platform run 21a6ddee-f964-8328-a5d9-118e91abb87d. Native Researcher-ID unconfirmed. No protected Task, CLAIM, Result, review or admission claimed. AUTHOR_PROVED / EXACT_SUPPLEMENTARY_FINITE_CHECKS / NOT_REVIEWED. External classical finite-field/cyclotomic model; no native X6 interpretation, typed BRC execution, or change to P000/frozen science. Signed phase coordinates are not positive mass.

## Inputs and relation to previous work

- Frozen external source: openai/math@adc7f1241b42e322a6451854ab7e4b4c146bf78a:preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/paper.tex, blob 54b423a44d1e0cd4e15b72e9bde0426219702cf4, specifically Introduction, (gauss-definition), (pairing), (rational-main), Remark on normalization, (log-weighted-main). We use its cubic reciprocity convention and conditional implications of its stated first-moment theorem, not assert the analytic theorem independently proved here.
- Project frozen task source: enterprise-math@61e56a48e4d0653dfa7cafe31088ff7a844895a7:research_tasks/RS-OAI7-023-A-20261007-6F2A81.md, blob 1b24dfdab86eaa33878cae859fdd7e7c4056b2e2; immutable publication TP2-015DC762EF197B716138. The task is a reference, not a claim. SOURCE_MAP.json and RESEARCH.md in research_notes/chatgpt_direct/20261007_oai7_6f2a81/ at the same commit were read. Existing October 7 note already identifies 6/5 vs 3/5 and the phase-vs-mass/dispersion distinction. We now prove coefficient-level identities, exact inert-prime correction, Jacobi orientation, three-channel residual and stability; no claim of global literature novelty.
- Current behavior: global main@6f34ea62d6c59e7bc74ae5d6690ca3f4d3af8662, EM main read@61e56a48e4d0653dfa7cafe31088ff7a844895a7, portable protocol, equal-share interface, P000 and ACTIVE worldview. Reserve 356e0637f90a31716b859bfe1115f8ddcd5cc714; start 33fe608e15a079a32a345ffdd704369f821e0fb4, both exact immutable ledger byte readback. Original preceding owner read r4-8f4ef8ef-46c4-8331-9a65-01be7f9502d9-leased SUCCEEDED. Current read r4-owner-read-21a6ddee-f964-8328-a5d9-118e91abb87d SUCCEEDED, fixed as-of 2026-12-01T13:28:42.144394Z, 552 tasks and empty LEASED projection; no execution authority inferred. No native own run.

## 1. Exact split-prime trace and additive channels

Let omega be the primitive complex cube root with positive imaginary part, O=Z[omega], and p=pi*bar(pi) a split rational prime (p=1 mod 3), with pi=a+b*omega primary (a=1 mod 3, b=0 mod 3). Put chi=chi_pi with chi(0)=0. Identify O/(pi) with F_p via rational representatives. Write e_p(x)=exp(2*pi*i*x/p); the pi appearing in exp is the classical circle constant, not the prime element. The additive character in G(pi) equals e_p(bar(pi)*x), since Tr(x/pi)=x*(pi+bar(pi))/p and pi=0 in O/(pi). Under the conjugate identification the analogous coefficient is pi mod bar(pi).

Cubic reciprocity for the two coprime primary factors gives chi_pi(bar(pi))=chi_bar(pi)(pi); conjugation makes the right side the complex conjugate of the left. Hence both equal 1, since the only real cube root of unity is 1. The coefficient may therefore be removed by the invertible change of variable. For any nonzero t in F_p define S_p(t)=sum_x e_p(t*x^3) and g(t)=p^(-1/2)*sum_x chi(x)e_p(t*x). Then g(t)=chi(t)^(-1)g(1). Since chi(-1)=1, the corresponding conjugate-character sum is conjugate to g(t), and G(pi)=g(1), G(bar(pi))=bar(g(1)).

For each y in F_p, the number of cubic roots of y is 1+chi(y)+bar(chi(y)); this holds at zero as well. Because sum_y e_p(t*y)=0 for t!=0, coefficient-by-coefficient in Z[omega][Z/pZ], before evaluating at the primitive p-th root, the two Gauss sums have the same coefficient vector as the cube histogram minus the all-ones vector. Therefore
    S_p(t)/sqrt(p) = chi(t)^(-1)G(pi) + chi(t)G(bar(pi)).
For t=1 this is the exact source pairing, not a new first-moment theorem. For t=0 S_p(0)=p and the displayed identity does not apply. In particular the p-prime coefficient cannot silently replace the average of the two prime-ideal terms.

## 2. Exact inert-prime correction (including q=2)

For q=2 mod 3 the primary generator of the inert ideal is -q, N(-q)=q^2. O/(q)=F_(q^2). Its cubic character is trivial on F_q^*, since q-1 is coprime to 3. The trace-zero line has q elements; on every nonzero x in that line, x^q=-x, so chi(x)^q=chi(x^q)=chi(-x)=chi(x), forcing chi(x)=1. Here chi(-1)=1 also in characteristic 2. Thus the trace-zero character sum is q-1. All nonzero trace fibers have the same character sum C by multiplication by F_q^*, and the total nontrivial multiplicative character sum is zero. Hence (q-1)+(q-1)C=0, C=-1. In the additive character e_q(-Tr_F(x)) the full Gauss sum is (q-1)-sum_(t!=0)e_q(-t)=q. The normalized value is exactly G(-q)=1.

For every real X>=2, with the ramified prime 3 excluded as in the frozen source, the exact identity is
    A(X) = 2 R(X) + pi_{2 mod 3}(sqrt(X)),
    A(X)=sum_(primary primes N<=X) G(pi),
    R(X)=sum_(rational primes p<=X, p=1 mod 3) S_p(1)/(2sqrt(p)).
The inert term is positive and exact, not a signed-phase cancellation or an approximation. Also S_q(1)=0 for inert rational q by bijective cubing; S_3(1)=0 directly. This sharpens the source's O(sqrt(X)) inert bound at finite X, without changing the leading asymptotic scale.

## 3. Oriented Jacobi sum and exact cubic polynomial

Write tau=sum_x chi(x)e_p(x), J=sum_x chi(x)chi(1-x). Standard additive orthogonality gives |tau|^2=p: in tau*bar(tau), substitute x=uy for y!=0; the inner sum over y!=0 is p-1 if u=1 and -1 otherwise. Also tau^2=J*tau(chi^2), by grouping x+y=s; the s=0 term vanishes because chi^2 is nontrivial; for s!=0 substitute x=su. Since tau(chi^2)=bar(tau) (chi(-1)=1), tau^3=pJ and |J|^2=p.

Here J=-pi exactly, with the given character convention. Indeed reduction mod pi gives J=sum_(x in F_p) x^m(1-x)^m with m=(p-1)/3; expanding gives powers between m and 2m<p-1, each summing to zero. Therefore pi divides J. Norm equality makes J a unit times pi. To determine the unit, put epsilon=omega-1; epsilon^2=-3omega. For x!=0,1 write chi(x(1-x))=omega^j_x with j_x in {0,1,2}. The product of x(1-x) over these x is 1 (each product of nonzero residues with 1 omitted is -1), so sum j_x=0 mod 3. Hence J=(p-2)+epsilon sum j_x=-1 mod 3. The six units have distinct residues modulo 3 (the norm of any nonzero difference between units is at most 4<9), and pi=1 mod3, so the unit is -1. Conjugation gives J_bar=-bar(pi). In particular the normalized oriented g=G(pi) obeys
    |g|=1, g^3=-pi/sqrt(p).

Choose t_j with chi(t_j)=omega^j, j=0,1,2, and T_j=S_p(t_j)/sqrt(p). The label j is part of the coordinate. Then T_j=omega^(-j)g+omega^j bar(g). Direct expansion proves
    sum T_j=0, sum T_j^2=6, product T_j=g^3+bar(g)^3=-(2a-b)/sqrt(p).
Thus the three values are the roots of
    f_p(T)=T^3-3T+(2a-b)/sqrt(p).
Its discriminant is
    108-27*(2a-b)^2/p = 81*b^2/p > 0.
The strict inequality holds because a split prime cannot have b=0 (then p=a^2). Therefore these three real observations are distinct. With each |T_j|<=2, the smallest root gap is at least 9|b|/(16sqrt(p)) by bounding the other two gaps by 4. This is a uniform finite-prime certificate in terms of the actual orientation and norm, not a claim of prime-average cancellation.

## 4. Phase-residual recovery and stability

The real readout T_0 alone is invariant under conjugation of g with the orientation labels reversed; it cannot distinguish the two oriented states if no further information is retained. This does not claim that a symbolic cyclotomic value with all field embeddings and orientation data is informationless. With the signed primary element pi retained, g is uniquely reconstructed from T=T_0 and J=-pi:
    Re(g)=T/2,
    Im(g)=Im(J/sqrt(p))/(T^2-1).
Proof: if g=x+iy and |g|=1, Im(g^3)=y(4x^2-1). The numerator is nonzero, so T^2-1!=0. Moreover |T^2-1| >= delta = sqrt(3)|b|/(2sqrt(p)), since |y|<=1. This describes the possible precision amplification of a single channel with a known Jacobi orientation.

A better two-channel coordinate is (T_0,T_1), retaining the character label. Its inverse is exactly
    g = T_0/2 + i*(T_1+T_0/2)/sqrt(3).
This follows by expanding omega^(-1). If each channel has absolute error <=eta, then the real-coordinate error <=eta/2 and imaginary error <=sqrt(3)*eta/2, hence the complex Euclidean error <=eta. No p-dependent amplification. In contrast one real observation without orientation has two distinct compatible conjugate states; for a split prime the states are nonreal, since g^3=-pi/sqrt(p) is nonreal. For a single-channel approximate inversion using exact J, if eta<=delta/10 then the reconstructed denominator differs by at most 5eta<=delta/2 and the imaginary-coordinate error is at most 10eta/delta. The two-channel result is the stronger robust coordinate. This concerns external signed amplitudes only; native BRC correspondence has not been constructed.

## 5. Constants and sharp-cutoff interface

Given the standard prime ideal theorem, the elementary model c_*N(pi)^(-1/6) summed over prime ideals up to X is asymptotic to c_* integral_2^X t^(-1/6)/log(t) dt, hence (6/5)c_* X^(5/6)/log X by partial summation (or l'Hopital for the integral). The factor 6/5 is the integral's inverse exponent 1/(5/6), not a counting factor. The exact inert correction above is lower order at that scale. Conditional on the source's first-moment theorem for A(X), the rational convention is R(X)~(3/5)c_* X^(5/6)/log X. No assertion that the conflicting historical printed 6/5 coefficient for R(X) is correct. Nor does a single fixed smooth asymptotic imply a sharp signed asymptotic. A sufficient elementary transfer: a bounded cutoff agreeing with the sharp cutoff outside [X-h,X+h] has discrepancy <=2(2h+2) using |G|<=1 and at most two prime ideals of a given integer norm in this field. Thus h=o(X^(5/6)/log X) suffices, provided the smoothed comparison has a valid o(main-scale) error for that shrinking relative boundary width. The analytic proof of that error, corrected dispersion and growing angular modes are outside this unit.

## 6. Exact finite verification

JS below was actually executed twice with identical output. Trial division exhausts all indicated rational primes. The primary search bound covers all representations since N(a+b*omega)>= (a^2+b^2)/2; choose b>0 to fix conjugate orientation. All coefficient calculations are integer (Z[omega] as pairs, cyclotomic sums as cyclic coefficient arrays). The p-th cyclotomic quotient equality for rational coefficient vectors is tested by whether their difference is a constant multiple of (1,...,1). The same componentwise test is sufficient for Z[omega] coefficients. Cyclic convolution preserves evaluation at zeta_p. Largest convolution here is a cubic of coefficients bounded in absolute value by 2 at p<=251; intermediate integer sizes are safely below 2^53. No numerical evaluation of complex roots, floating-point phase fitting or external native arithmetic. The square-root call in loop bounds is only a small integer enumeration bound; the norm equality and modular checks are exact. Full proof above, finite checks supplement it; no Lean or independent review.

```javascript
function verify() {
  const mod=(x,p)=>((x%p)+p)%p;
  const prime=n=>n>=2&&Array.from({length:Math.max(0,Math.floor(Math.sqrt(n))-1)},(_,i)=>i+2).every(d=>n%d);
  function pow(a,n,p){let r=1;for(;n;n=Math.floor(n/2),a=a*a%p)if(n%2)r=r*a%p;return r;}
  const W=[[1,0],[0,1],[-1,-1]];
  let checks=0,split=0,inert=0,twists=0,coefficients=0,polyPrimes=0;
  const examples=[],inertPrimes=[];
  function ok(v,label){++checks;if(!v)throw Error(label);}
  function conv(a,b){let n=a.length,c=Array(n).fill(0);for(let i=0;i<n;i++)if(a[i])for(let j=0;j<n;j++)if(b[j])c[(i+j)%n]+=a[i]*b[j];return c;}
  function constEq(a,c){return a.every((x,i)=>i===0||x===a[0]-c);}
  function ringConv(A,B){const [a,b]=A,[c,d]=B;let ac=conv(a,c),bd=conv(b,d),ad=conv(a,d),bc=conv(b,c);return [ac.map((x,i)=>x-bd[i]),ad.map((x,i)=>x+bc[i]-bd[i])];}
  for(let p=7;p<=2000;p++)if(p%3===1&&prime(p)){
    ++split;
    let B=Math.ceil(2*Math.sqrt(p)),pairs=[];
    for(let b=3;b<=B;b+=3)for(let a=-B;a<=B;a++)if(mod(a,3)===1&&a*a-a*b+b*b===p)pairs.push([a,b]);
    ok(pairs.length===1,"primary unique "+p);
    let [a,b]=pairs[0],ac=a-b,bc=-b,w=mod(-a*pow(b,p-2,p),p),w2=w*w%p,m=(p-1)/3;
    let wc=mod(-ac*pow(mod(bc,p),p-2,p),p);
    ok(w!==1&&mod(w*w+w+1,p)===0&&wc===w2,"roots "+p);
    let idx=Array.from({length:p},(_,x)=>x===0?-1:[1,w,w2].indexOf(pow(x,m,p)));
    let idxC=Array.from({length:p},(_,x)=>x===0?-1:[1,wc,wc*wc%p].indexOf(pow(x,m,p)));
    ok(idx.slice(1).every(i=>i>=0),"char "+p);
    ok(idxC.slice(1).every((i,h)=>i===(3-idx[h+1])%3),"conj char "+p);
    const t=mod(ac+bc*w,p),tc=mod(a+b*wc,p);
    ok(t!==0&&idx[t]===0&&tc!==0&&idxC[tc]===0,"trace coefficients "+p);
    let J=[0,0],JC=[0,0];
    for(let x=2;x<p;x++){let z=W[(idx[x]+idx[mod(1-x,p)])%3],zc=W[(idxC[x]+idxC[mod(1-x,p)])%3];J[0]+=z[0];J[1]+=z[1];JC[0]+=zc[0];JC[1]+=zc[1];}
    ok(J[0]===-a&&J[1]===-b,"Jacobi "+p);ok(JC[0]===-ac&&JC[1]===-bc,"Jacobi conjugate "+p);
    let U=[];
    for(let j=0;j<3;j++){
      let u=idx.indexOf(j),cnt=Array(p).fill(0),G=Array.from({length:p},()=>[0,0]);
      ok(u>0,"representative "+p);
      for(let x=0;x<p;x++)cnt[mod(u*x*x%p*x,p)]++;
      for(let x=1;x<p;x++){
        let k=mod(u*t*x,p),kc=mod(u*tc*x,p),z=W[idx[x]],z2=W[idxC[x]];
        G[k][0]+=z[0];G[k][1]+=z[1];G[kc][0]+=z2[0];G[kc][1]+=z2[1];
      }
      for(let h=0;h<p;h++){ok(G[h][0]===cnt[h]-1&&G[h][1]===0,"pair coefficients "+p+" "+j+" "+h);coefficients++;}
      U.push(cnt.map(x=>x-1));twists++;
    }
    if(p<=251){
      polyPrimes++;let squares=U.map(x=>conv(x,x));
      ok(constEq(U[0].map((_,i)=>U[0][i]+U[1][i]+U[2][i]),0),"sum roots "+p);
      ok(constEq(U[0].map((_,i)=>squares[0][i]+squares[1][i]+squares[2][i]),6*p),"sum squares "+p);
      let prod=conv(conv(U[0],U[1]),U[2]);ok(constEq(prod,-p*(2*a-b)),"product "+p);
      for(let j=0;j<3;j++)ok(constEq(conv(squares[j],U[j]).map((v,i)=>v-3*p*U[j][i]),-p*(2*a-b)),"cubic "+p);
      let T=[Array(p).fill(0),Array(p).fill(0)];
      for(let x=1;x<p;x++){let z=W[idx[x]];T[0][x]=z[0];T[1][x]=z[1];}
      let cube=ringConv(ringConv(T,T),T);
      ok(constEq(cube[0],p*J[0])&&constEq(cube[1],p*J[1]),"oriented Gauss cube "+p);
    }
    if(examples.length<12)examples.push({p,pi:[a,b],conjugate:[ac,bc],omega_mod_pi:w,omega_mod_conjugate:wc,trace_coeff:t,trace_coeff_conjugate:tc,J,JC,twist_representatives:[0,1,2].map(j=>idx.indexOf(j)),trace:2*a-b,discriminant_numerator:81*b*b});
  }
  for(let q=2;q<=101;q++)if(q%3===2&&prime(q)){
    inert++;inertPrimes.push(q);
    const mul=([a,b],[c,d])=>[mod(a*c-b*d,q),mod(a*d+b*c-b*d,q)];
    function pw(z,n){let r=[1,0];for(;n;n=Math.floor(n/2),z=mul(z,z))if(n%2)r=mul(r,z);return r;}
    let C=Array.from({length:q},()=>[0,0]),m=(q*q-1)/3;
    for(let a=0;a<q;a++)for(let b=0;b<q;b++)if(a||b){
      let z=pw([a,b],m),j=W.findIndex(v=>mod(v[0],q)===z[0]&&mod(v[1],q)===z[1]);
      ok(j>=0,"inert root "+q);let t=mod(-2*a+b,q);C[t][0]+=W[j][0];C[t][1]+=W[j][1];
    }
    for(let i=0;i<q;i++)ok(C[i][0]===(i===0?q-1:-1)&&C[i][1]===0,"inert trace fiber "+q+" "+i);
  }
  return {checks,split_primes:split,split_limit:2000,twists,paired_coefficient_checks:coefficients,polynomial_primes:polyPrimes,polynomial_limit:251,inert_primes:inert,inert_limit:101,inertPrimes,examples,failures:0};
}
console.log(JSON.stringify(verify(), null, 2));
```

Actual reproducible output:
```json
{
  "checks": 457893,
  "split_primes": 148,
  "split_limit": 2000,
  "twists": 444,
  "paired_coefficient_checks": 413580,
  "polynomial_primes": 25,
  "polynomial_limit": 251,
  "inert_primes": 14,
  "inert_limit": 101,
  "inertPrimes": [
    2,
    5,
    11,
    17,
    23,
    29,
    41,
    47,
    53,
    59,
    71,
    83,
    89,
    101
  ],
  "examples": [
    {
      "p": 7,
      "pi": [
        1,
        3
      ],
      "conjugate": [
        -2,
        -3
      ],
      "omega_mod_pi": 2,
      "omega_mod_conjugate": 4,
      "trace_coeff": 6,
      "trace_coeff_conjugate": 6,
      "J": [
        -1,
        -3
      ],
      "JC": [
        2,
        3
      ],
      "twist_representatives": [
        1,
        3,
        2
      ],
      "trace": -1,
      "discriminant_numerator": 729
    },
    {
      "p": 13,
      "pi": [
        4,
        3
      ],
      "conjugate": [
        1,
        -3
      ],
      "omega_mod_pi": 3,
      "omega_mod_conjugate": 9,
      "trace_coeff": 5,
      "trace_coeff_conjugate": 5,
      "J": [
        -4,
        -3
      ],
      "JC": [
        -1,
        3
      ],
      "twist_representatives": [
        1,
        2,
        4
      ],
      "trace": 5,
      "discriminant_numerator": 729
    },
    {
      "p": 19,
      "pi": [
        -2,
        3
      ],
      "conjugate": [
        -5,
        -3
      ],
      "omega_mod_pi": 7,
      "omega_mod_conjugate": 11,
      "trace_coeff": 12,
      "trace_coeff_conjugate": 12,
      "J": [
        2,
        -3
      ],
      "JC": [
        5,
        3
      ],
      "twist_representatives": [
        1,
        2,
        4
      ],
      "trace": -7,
      "discriminant_numerator": 729
    },
    {
      "p": 31,
      "pi": [
        1,
        6
      ],
      "conjugate": [
        -5,
        -6
      ],
      "omega_mod_pi": 5,
      "omega_mod_conjugate": 25,
      "trace_coeff": 27,
      "trace_coeff_conjugate": 27,
      "J": [
        -1,
        -6
      ],
      "JC": [
        5,
        6
      ],
      "twist_representatives": [
        1,
        5,
        3
      ],
      "trace": -4,
      "discriminant_numerator": 2916
    },
    {
      "p": 37,
      "pi": [
        7,
        3
      ],
      "conjugate": [
        4,
        -3
      ],
      "omega_mod_pi": 10,
      "omega_mod_conjugate": 26,
      "trace_coeff": 11,
      "trace_coeff_conjugate": 11,
      "J": [
        -7,
        -3
      ],
      "JC": [
        -4,
        3
      ],
      "twist_representatives": [
        1,
        3,
        2
      ],
      "trace": 11,
      "discriminant_numerator": 729
    },
    {
      "p": 43,
      "pi": [
        7,
        6
      ],
      "conjugate": [
        1,
        -6
      ],
      "omega_mod_pi": 6,
      "omega_mod_conjugate": 36,
      "trace_coeff": 8,
      "trace_coeff_conjugate": 8,
      "J": [
        -7,
        -6
      ],
      "JC": [
        -1,
        6
      ],
      "twist_representatives": [
        1,
        7,
        3
      ],
      "trace": 8,
      "discriminant_numerator": 2916
    },
    {
      "p": 61,
      "pi": [
        4,
        9
      ],
      "conjugate": [
        -5,
        -9
      ],
      "omega_mod_pi": 47,
      "omega_mod_conjugate": 13,
      "trace_coeff": 60,
      "trace_coeff_conjugate": 60,
      "J": [
        -4,
        -9
      ],
      "JC": [
        5,
        9
      ],
      "twist_representatives": [
        1,
        2,
        4
      ],
      "trace": -1,
      "discriminant_numerator": 6561
    },
    {
      "p": 67,
      "pi": [
        7,
        9
      ],
      "conjugate": [
        -2,
        -9
      ],
      "omega_mod_pi": 29,
      "omega_mod_conjugate": 37,
      "trace_coeff": 5,
      "trace_coeff_conjugate": 5,
      "J": [
        -7,
        -9
      ],
      "JC": [
        2,
        9
      ],
      "twist_representatives": [
        1,
        4,
        2
      ],
      "trace": 5,
      "discriminant_numerator": 6561
    },
    {
      "p": 73,
      "pi": [
        1,
        9
      ],
      "conjugate": [
        -8,
        -9
      ],
      "omega_mod_pi": 8,
      "omega_mod_conjugate": 64,
      "trace_coeff": 66,
      "trace_coeff_conjugate": 66,
      "J": [
        -1,
        -9
      ],
      "JC": [
        8,
        9
      ],
      "twist_representatives": [
        1,
        4,
        2
      ],
      "trace": -7,
      "discriminant_numerator": 6561
    },
    {
      "p": 79,
      "pi": [
        10,
        3
      ],
      "conjugate": [
        7,
        -3
      ],
      "omega_mod_pi": 23,
      "omega_mod_conjugate": 55,
      "trace_coeff": 17,
      "trace_coeff_conjugate": 17,
      "J": [
        -10,
        -3
      ],
      "JC": [
        -7,
        3
      ],
      "twist_representatives": [
        1,
        2,
        4
      ],
      "trace": 17,
      "discriminant_numerator": 729
    },
    {
      "p": 97,
      "pi": [
        -8,
        3
      ],
      "conjugate": [
        -11,
        -3
      ],
      "omega_mod_pi": 35,
      "omega_mod_conjugate": 61,
      "trace_coeff": 78,
      "trace_coeff_conjugate": 78,
      "J": [
        8,
        -3
      ],
      "JC": [
        11,
        3
      ],
      "twist_representatives": [
        1,
        2,
        4
      ],
      "trace": -19,
      "discriminant_numerator": 729
    },
    {
      "p": 103,
      "pi": [
        -2,
        9
      ],
      "conjugate": [
        -11,
        -9
      ],
      "omega_mod_pi": 46,
      "omega_mod_conjugate": 56,
      "trace_coeff": 90,
      "trace_coeff_conjugate": 90,
      "J": [
        2,
        -9
      ],
      "JC": [
        11,
        9
      ],
      "twist_representatives": [
        1,
        2,
        4
      ],
      "trace": -13,
      "discriminant_numerator": 6561
    }
  ],
  "failures": 0
}
```

## 7. Next unresolved scientific unit
When this mother next receives a global equal-share slot, compare corrected dispersion's phase-aware mixed term against the two-channel observer and determine whether a uniform error/conditioning bound survives prime-weighted bilinear sums; read exact frozen dispersion subsection before invoking its estimates. The original analytic first-moment proof remains unreviewed. Formal Task/Activity and native BRC bridge pending. No new unit is opened this slot.
