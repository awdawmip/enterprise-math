# JT2 cubic Clausen truncation: exact boundary tail and nonzero leading coefficient

2026-12-02. EM-DIRECT-780BBE, RA-0ABD84561C86E53067DB0322. Independent PORTABLE research, mother EM-FREE-W59A-JT2-RAMANUJAN-LEGENDRE, actual allocation reserve a00fef90b6e8b7a9f17036578f12643c6cdd13e6 and START d7b4e20f9a21bf2d095454d8daef2ca94d425caa. Author proof, finite exact check, NOT_REVIEWED, PARTIAL. No formal claim, review or task completion. Own recovery r6-64ef56bb-recovery-own no pending writes or runs; owner inventory r6-64ef56bb-owner subsequently SUCCEEDED (552 tasks, zero LEASED as of 02:55:03Z). Global and Source P000/ACTIVE and current portable/equal-share rules read. No change to axioms or scientific pins. Source scope: classical p-adic hypergeometric identity in frozen model, not native X6 proof.

## Exact inputs and attribution

- Latest compared frontier: EM-ENTERPRISE-9C9163, 10062c1f3adc422aa366a539c7a4af1cadd4dd51:research_notes/portable_direct/JT2_ONHOUR_D24_UR_NORM_JET_TRANSFER_20261202_6d289bec.md (blob 4a278ea2787aac0420598083e8d2f62d74bb20b9). First-digit transfer consumes accepted D24 result; retain original author credit.
- Frozen JT2 gen3 taskbook 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_tasks/EMW59A_JT2_UR_NORM_JET_GEN3_20260920.md (blob e08ac67571c99aee9cbf755d318035b38a5f6bfc); TP2-0BD864CD45E463BFD09C; earlier norm jet return 969846f1d451b3e086f34a19b217e333c8a90c8d:research_returns/EMW59A_JT2_UR_SUN_PARITY_DEFECT_RETURN_EF9380_20260910.md (blob b400bf432162cc5d67f51a1d2963de533c786afb).
- D24 accepted first-digit review 341b20c3a25d6865638a50e45cf0e3e6fadc641f:driver_reviews/mcp/MCP-98288d02291d47c9b0ebffd45b7e3be7/354f25b387a48ff263a2/D24_UR_JT0_DRIVER_REVIEW_20260924.md, RR-AC9B3BA5BD277CE043F5 / DR-610CB297F3195E8F2D9E. Supplies W_p=p mod p² and the mod-p² Clausen tail cancellation, not mod-p³ cancellation.
- Parent strict-reduction review a61e32a63252b8b469b11498353cee4bc6dfe14a:driver_reviews/ENTERPRISE_BRC_HALF_COUPLING_INERT_PLUS_TERMINATING_JACOBI_JET_CERTIFICATE_DRIVER_REVIEW_20260908.md (blob 3189bc4f945f6e5fa8195da6adb0855ec3f5e143): JT2 iff UR plus LIFT (Delta_p=R_p mod p). Preserve this exact scope. Previous 77-prime regression of original JT2 remains distinct from present cubic-tail calculation.

## Theorem (coefficientwise cubic boundary)

Let p>3 be prime, p=13 or 19 mod 24, p=6m+1. Set
c_k=(1/6)_k(1/3)_k/(k!)², a_k=(1/2)_k(1/3)_k(2/3)_k/(k!)³.
Define finite polynomials g(z)=sum_{k=0}^{p-1} c_k z^k, h(z)=sum_{k=0}^{p-1}(12k+1)c_k z^k, W(z)=sum_{k=0}^{p-1}(6k+1)a_k z^k. All denominators are p-units. Adopt z=1/2 for the frozen scalar.

Define C_j=(c_{p-j}/p²) mod p for 1<=j<=m. Then
C_1=1/10, C_{j+1}=36j² C_j / ((6j+5)(6j+4)) (1<=j<m), in F_p.
Define
S_p(z)=2 sum_{j=1}^m C_j sum_{i=j}^m (6(i-j)+1)c_i z^{i-j} in F_p[z].
Then, coefficientwise in Z_(p)[z] modulo p³,
g(z)h(z)-W(z) = p² z^p S_p(z) (mod p³).
Any lift of S_p coefficients gives the same congruence. Moreover deg S_p=m-1, and its leading coefficient is -12 C_1 c_m !=0 in F_p. Thus the polynomial error is exactly divisible by p², never coefficientwise by p³ on this scope.

### Proof

The frozen formal Clausen identity gives A(z)²=sum a_k z^k where A=sum c_k z^k. Apply 1+6 theta, theta=z d/dz, to get A(1+12 theta)A. Its coefficients of degree less than p agree with g h. By swapping i,j in the finite product, the exact remaining sum is sum over 0<=i,j<p, i+j>=p of (6(i+j)+1)c_i c_j z^{i+j}.

The only p-multiple numerator factors among 6k+1 and 3k+1 for 0<=k<p-1 occur at k=m and k=2m, respectively, both valuation one. Thus v_p(c_k)=0 for k<=m, 1 for m<k<=2m, 2 for k>2m. If i,j>m and i+j>=6m+1, at least one is >2m, so these terms have valuation >=3. If one is <=m, the other is >=p-m=5m+1. The surviving ordered pairs and their transposes are exactly i between 1 and m, high index p-j with 1<=j<=i. Their coefficient divided by p² modulo p is 2(6(i-j)+1)c_i C_j, and exponent p+i-j. This proves the polynomial identity.

For C_1, in (a)_{p-1}, a=1/6 or 1/3, the residues cover all F_p except a-1. After removing the unique p/6 or p/3 factor the remaining product is -1/(a-1) by Wilson. The factorial denominator squared is 1 mod p. Therefore C_1=(1/18)/((-5/6)(-2/3))=1/10 mod p. The inverse coefficient recurrence from k=p-j-1 gives C_{j+1}=18j² C_j/((6j+5)(3j+2)), equivalently the stated formula. These denominators are nonzero on 1<=j<m. Equivalently C_j=(1/10)((j-1)!)²/((11/6)_{j-1}(5/3)_{j-1}). The unique highest-degree term i=m,j=1 has coefficient 2C_1 c_m(6m-5)=-12 C_1 c_m mod p, nonzero. QED.

## Frozen second digit

At z=1/2 put T_p=z S_p(z) mod p (Fermat z^p=z). By the accepted W=p mod p² and g in p Z_(p), define W2_p=(W-p)/p² mod p and Delta_p=(G_p h-1)/p=(gh-p)/p² mod p with G_p=g/p. Then
Delta_p = W2_p + T_p (mod p).
Thus the previously reviewed LIFT is exactly W2_p+T_p=R_p mod p. Unlike naive promotion of the mod-p² transfer, this retains the nontrivial signed truncation boundary. At p=19 the cubic-tail term is 12 mod 19, an explicit counterexample to uncorrected gh=W mod p³. This does not refute LIFT or the weighted supercongruence. The leading coefficient proof establishes an all-prime obstruction to dropping the *polynomial* boundary, even for primes where its value happens to vanish at 1/2.

## Exact calculation (V8 BigInt, no floating numerical arithmetic in residues)

Trial division exhausts target primes 13<=p<=1600. Each c, a, g, h, W uses direct modular recurrence mod p³. C_j from recurrence is compared to direct c_{p-j}/p²; the triangular tail is compared to the direct gh correction after accepted first-digit premises checked. No claim that W2_p=0 for all primes, or that R_p has been evaluated independently. This is an extension of the mod-p² transfer, not an independent proof of the previous author result, and not a claim of priority against all historical work.

Executed checker:
```js
function test(p){const P=BigInt(p),M=P**3n,m=(p-1)/6;const mod=(x,q=M)=>(x%q+q)%q;function inv(a,q=M){let x=mod(a,q),y=q,u=1n,v=0n;while(y){let k=x/y;[x,y]=[y,x-k*y];[u,v]=[v,u-k*v]}if(x!==1n)throw Error("nonunit");return mod(u,q)}
let c=[1n],a=1n,g=0n,h=0n,w=0n,z=1n;const zi=inv(2n);for(let k=0;k<p;k++){const K=BigInt(k);g=mod(g+c[k]*z);h=mod(h+(12n*K+1n)*c[k]*z);w=mod(w+(6n*K+1n)*a*z);if(k+1<p){c.push(mod(c[k]*(6n*K+1n)*(3n*K+1n)*inv(18n*(K+1n)**2n)));a=mod(a*(2n*K+1n)*(3n*K+1n)*(3n*K+2n)*inv(18n*(K+1n)**3n));z=z*zi%M}}
if(g%P||w%(P*P)!==P)throw Error("UR mismatch");let C=inv(10n,P),T=0n,terms=0;for(let j=1;j<=m;j++){if(c[p-j]/(P*P)!==C||c[p-j]%(P*P))throw Error("C mismatch");let pow=inv(2n,P);for(let i=j;i<=m;i++){T=mod(T+2n*C*c[i]*BigInt(6*(i-j)+1)*pow,P);pow=pow*inv(2n,P)%P;terms++}let J=BigInt(j);C=mod(C*36n*J*J*inv((6n*J+5n)*(6n*J+4n),P),P)}
const W=(w-P)/(P*P),D=mod(g*h-P)/(P*P);if(mod(W+T,P)!==D)throw Error("transfer mismatch");return {p,m,W2:Number(W),T:Number(T),Delta:Number(D),terms,g:String(g),h:String(h),W:String(w),gh:String(mod(g*h))}}
function scan(){const rows=[];for(let p=13;p<=1600;p++){if(![13,19].includes(p%24))continue;let ok=true;for(let k=2;k*k<=p;k++)if(p%k===0){ok=false;break}if(ok)rows.push(test(p))}return rows}
const rows=scan();
console.log(rows);
```

Executed summary:
```json
{
  "count": 64,
  "terms": 655525,
  "tailNonzero": 62,
  "Wnonzero": 0,
  "deltaNonzero": 62,
  "zeros": [
    13,
    1171
  ],
  "p19": {
    "p": 19,
    "m": 3,
    "W2": 0,
    "T": 12,
    "Delta": 12,
    "terms": 6,
    "g": "1596",
    "h": "4382",
    "W": "19",
    "gh": "4351"
  }
}
```

Full rows:
```json
[{"p":13,"m":2,"W2":0,"T":0,"Delta":0,"terms":3,"g":"988","h":"1670","W":"13","gh":"13"},{"p":19,"m":3,"W2":0,"T":12,"Delta":12,"terms":6,"g":"1596","h":"4382","W":"19","gh":"4351"},{"p":37,"m":6,"W2":0,"T":11,"Delta":11,"terms":21,"g":"25493","h":"42986","W":"37","gh":"15096"},{"p":43,"m":7,"W2":0,"T":15,"Delta":15,"terms":28,"g":"47558","h":"3508","W":"43","gh":"27778"},{"p":61,"m":10,"W2":0,"T":3,"Delta":3,"terms":55,"g":"146583","h":"115684","W":"61","gh":"11224"},{"p":67,"m":11,"W2":0,"T":21,"Delta":21,"terms":66,"g":"62444","h":"176556","W":"67","gh":"94336"},{"p":109,"m":18,"W2":0,"T":50,"Delta":50,"terms":171,"g":"139193","h":"795380","W":"109","gh":"594159"},{"p":139,"m":23,"W2":0,"T":91,"Delta":91,"terms":276,"g":"1054732","h":"1124271","W":"139","gh":"1758350"},{"p":157,"m":26,"W2":0,"T":82,"Delta":82,"terms":351,"g":"2152784","h":"13111","W":"157","gh":"2021375"},{"p":163,"m":27,"W2":0,"T":56,"Delta":56,"terms":378,"g":"2336605","h":"249082","W":"163","gh":"1488027"},{"p":181,"m":30,"W2":0,"T":55,"Delta":55,"terms":465,"g":"1995887","h":"464071","W":"181","gh":"1802036"},{"p":211,"m":35,"W2":0,"T":119,"Delta":119,"terms":630,"g":"7297646","h":"8313482","W":"211","gh":"5298210"},{"p":229,"m":38,"W2":0,"T":35,"Delta":35,"terms":741,"g":"1554452","h":"9038549","W":"229","gh":"1835664"},{"p":277,"m":46,"W2":0,"T":72,"Delta":72,"terms":1081,"g":"12874960","h":"3759350","W":"277","gh":"5524765"},{"p":283,"m":47,"W2":0,"T":93,"Delta":93,"terms":1128,"g":"14505165","h":"9780312","W":"283","gh":"7448560"},{"p":307,"m":51,"W2":0,"T":22,"Delta":22,"terms":1326,"g":"10914157","h":"5614572","W":"307","gh":"2073785"},{"p":331,"m":55,"W2":0,"T":139,"Delta":139,"terms":1540,"g":"4688946","h":"6945951","W":"331","gh":"15229310"},{"p":349,"m":58,"W2":0,"T":82,"Delta":82,"terms":1711,"g":"41224229","h":"12895640","W":"349","gh":"9988031"},{"p":373,"m":62,"W2":0,"T":196,"Delta":196,"terms":1953,"g":"24495656","h":"4236705","W":"373","gh":"27269657"},{"p":379,"m":63,"W2":0,"T":258,"Delta":258,"terms":2016,"g":"31767022","h":"53205748","W":"379","gh":"37059757"},{"p":397,"m":66,"W2":0,"T":329,"Delta":329,"terms":2211,"g":"7225400","h":"33140798","W":"397","gh":"51853758"},{"p":421,"m":70,"W2":0,"T":258,"Delta":258,"terms":2485,"g":"4208737","h":"48784457","W":"421","gh":"45728599"},{"p":499,"m":83,"W2":0,"T":6,"Delta":6,"terms":3486,"g":"115369798","h":"70615111","W":"499","gh":"1494505"},{"p":523,"m":87,"W2":0,"T":38,"Delta":38,"terms":3828,"g":"27869624","h":"4615484","W":"523","gh":"10394625"},{"p":541,"m":90,"W2":0,"T":14,"Delta":14,"terms":4095,"g":"149182914","h":"122744622","W":"541","gh":"4098075"},{"p":547,"m":91,"W2":0,"T":38,"Delta":38,"terms":4186,"g":"1899184","h":"18453497","W":"547","gh":"11370489"},{"p":571,"m":95,"W2":0,"T":254,"Delta":254,"terms":4560,"g":"40495891","h":"108942110","W":"571","gh":"82814985"},{"p":613,"m":102,"W2":0,"T":585,"Delta":585,"terms":5253,"g":"175340068","h":"43369077","W":"613","gh":"219825478"},{"p":619,"m":103,"W2":0,"T":554,"Delta":554,"terms":5356,"g":"121938667","h":"113970940","W":"619","gh":"212271813"},{"p":643,"m":107,"W2":0,"T":19,"Delta":19,"terms":5778,"g":"20360595","h":"191708696","W":"643","gh":"7856174"},{"p":661,"m":110,"W2":0,"T":285,"Delta":285,"terms":6105,"g":"168856416","h":"176328763","W":"661","gh":"124523146"},{"p":691,"m":115,"W2":0,"T":295,"Delta":295,"terms":6670,"g":"91362638","h":"64227310","W":"691","gh":"140857586"},{"p":709,"m":118,"W2":0,"T":545,"Delta":545,"terms":7021,"g":"189001675","h":"344575733","W":"709","gh":"273961854"},{"p":733,"m":122,"W2":0,"T":71,"Delta":71,"terms":7503,"g":"159530120","h":"276076399","W":"733","gh":"38148252"},{"p":739,"m":123,"W2":0,"T":202,"Delta":202,"terms":7626,"g":"286236131","h":"237050214","W":"739","gh":"110317181"},{"p":757,"m":126,"W2":0,"T":340,"Delta":340,"terms":8001,"g":"69401003","h":"306767317","W":"757","gh":"194837417"},{"p":787,"m":131,"W2":0,"T":194,"Delta":194,"terms":8646,"g":"318925454","h":"401295997","W":"787","gh":"120158373"},{"p":811,"m":135,"W2":0,"T":41,"Delta":41,"terms":9180,"g":"427993085","h":"321276089","W":"811","gh":"26967372"},{"p":829,"m":138,"W2":0,"T":281,"Delta":281,"terms":9591,"g":"483365030","h":"391354030","W":"829","gh":"193115550"},{"p":853,"m":142,"W2":0,"T":792,"Delta":792,"terms":10153,"g":"284919913","h":"59827034","W":"853","gh":"576267181"},{"p":859,"m":143,"W2":0,"T":111,"Delta":111,"terms":10296,"g":"378619712","h":"245840629","W":"859","gh":"81905650"},{"p":877,"m":146,"W2":0,"T":132,"Delta":132,"terms":10731,"g":"236642664","h":"194688247","W":"877","gh":"101525905"},{"p":883,"m":147,"W2":0,"T":526,"Delta":526,"terms":10878,"g":"556928409","h":"552548208","W":"883","gh":"410117297"},{"p":907,"m":151,"W2":0,"T":46,"Delta":46,"terms":11476,"g":"213650199","h":"48976824","W":"907","gh":"37842761"},{"p":997,"m":166,"W2":0,"T":626,"Delta":626,"terms":13861,"g":"410443963","h":"834010671","W":"997","gh":"622250631"},{"p":1021,"m":170,"W2":0,"T":305,"Delta":305,"terms":14535,"g":"773305400","h":"975179792","W":"1021","gh":"317945526"},{"p":1051,"m":175,"W2":0,"T":685,"Delta":685,"terms":15400,"g":"905318788","h":"669660578","W":"1051","gh":"756652736"},{"p":1069,"m":178,"W2":0,"T":227,"Delta":227,"terms":15931,"g":"787112183","h":"964226876","W":"1069","gh":"259407816"},{"p":1093,"m":182,"W2":0,"T":267,"Delta":267,"terms":16653,"g":"680901838","h":"831410745","W":"1093","gh":"318972376"},{"p":1117,"m":186,"W2":0,"T":52,"Delta":52,"terms":17391,"g":"515006254","h":"1137726004","W":"1117","gh":"64880945"},{"p":1123,"m":187,"W2":0,"T":799,"Delta":799,"terms":17578,"g":"1174360405","h":"1375115832","W":"1123","gh":"1007643194"},{"p":1171,"m":195,"W2":0,"T":0,"Delta":0,"terms":19110,"g":"634986460","h":"569504813","W":"1171","gh":"1171"},{"p":1213,"m":202,"W2":0,"T":96,"Delta":96,"terms":20503,"g":"801316291","h":"83279964","W":"1213","gh":"141252637"},{"p":1237,"m":206,"W2":0,"T":704,"Delta":704,"terms":21321,"g":"348266217","h":"1762073096","W":"1237","gh":"1077240213"},{"p":1291,"m":215,"W2":0,"T":206,"Delta":206,"terms":23220,"g":"1657193441","h":"1966797614","W":"1291","gh":"343337577"},{"p":1381,"m":230,"W2":0,"T":947,"Delta":947,"terms":26565,"g":"1405851095","h":"1082340246","W":"1381","gh":"1806082848"},{"p":1429,"m":238,"W2":0,"T":1349,"Delta":1349,"terms":28441,"g":"1281645807","h":"2637118249","W":"1429","gh":"2754714738"},{"p":1453,"m":242,"W2":0,"T":1098,"Delta":1098,"terms":29403,"g":"2626187072","h":"550938221","W":"1453","gh":"2318108935"},{"p":1459,"m":243,"W2":0,"T":1374,"Delta":1374,"terms":29646,"g":"1450391900","h":"1463006400","W":"1459","gh":"2924809153"},{"p":1483,"m":247,"W2":0,"T":787,"Delta":787,"terms":30628,"g":"1626308222","h":"2246838329","W":"1483","gh":"1730841926"},{"p":1531,"m":255,"W2":0,"T":119,"Delta":119,"terms":32640,"g":"1443728407","h":"1591813284","W":"1531","gh":"278932890"},{"p":1549,"m":258,"W2":0,"T":1382,"Delta":1382,"terms":33411,"g":"850896680","h":"2115576313","W":"1549","gh":"3315973731"},{"p":1579,"m":263,"W2":0,"T":802,"Delta":802,"terms":34716,"g":"2858569493","h":"2085946571","W":"1579","gh":"1999580861"},{"p":1597,"m":266,"W2":0,"T":1131,"Delta":1131,"terms":35511,"g":"2579689995","h":"863038985","W":"1597","gh":"2884514176"}]
```

## Next question
Find a uniform evaluation of W2_p (zero on the finite tested window only), and compare the explicit tail T_p to the frozen R_p, including the cutoff-sensitive Phi_xx contribution. Do not reprove the accepted UR transfer or infer LIFT from this finite scan. A proof of both requisite identities would close the second-digit step. No new formal task/publication or acceptance is implied.
