# PREFIX-1175 — all zero-scale fibers cleared; exact finite-scale threshold

Date: 2026-11-29. Existing R6 portable direct line, RA-0ABD84561C86E53067DB0322 / EM-DIRECT-780BBE / TASK_RESEARCH. No authenticated new CLAIM or formal Result. Owner request r6-20261129-1348-owner-scan SUCCEEDED, error=null; fixed snapshot INV-bbeb9e399de5d2fc78dc24c9888c80b2 as of 2026-11-29T05:49:23.407961Z, 550 tasks, LEASED filter empty, no next cursor, Source 37415d56f2ca59898eb8a8805df08b8851e8cdb2, complete event pages revalidated and source/issue unchanged at completion. Original Activity record read at blob a99145f350c1798057f8538947b63984351f0e60; 116 prior checkpoints. Global entries matched immutable main 9d96c322eb60e7bfada3c18c5f42ec83bc49d207. P000 V5 and companion contracts read at frozen f42f2906d77f24085c123f3ccfe9667d41caa96d; no change of foundation or native geometry. This is external auxiliary spectral observation, conditional on inherited Stage46, radial representation, anchor, affine transfer, primitive-relation reduction and complete PREFIX-1171 enumeration. NOT_REVIEWED.

## Actual precision refinement

Start from PREFIX-1174 paper 129d8741ce4aaf494d36d16c17d34a2b880cfe40 and its execution archive (manifest checked), grid1174.json SHA256 e30699d9666dcea3141018ec12fb0f4589360571f0fdb2f4155c8a3cb9608dc0, section1171.json 6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73 and fixture1141.json cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a. Only three surviving relations (indices 0,5,8) of original complete 12 at L0=10^156, Q=10^102 need reconsideration.

Actual GMP recurrence computed raw moments (10400,0), (12000,0), (11200,2) at 10^169. All recover old 10^150 floors exactly by integer division by 10^19. Reuse cached Frobenius recurrence, N=600, R=36/25, G=10^170, integration grid 10^285, all 15 observations and 12 shared generator columns. Reconstruct rows 3,6,9 with the PREFIX-1174 integration recurrence and outward integer rounding. All integral coefficient lower/upper floors agree; inherited Frobenius tail bound times R^3 < 10^-170 (approx 7.473262856574532e-269). Channel 2 external radial tail paid by (6^3/3)*(24/25)^11200. New radius formula ceil(G*(tail+1/(2*10^169)+tails*R^(1+bool(channel))+(4*(N+1)+1)/G))+13.

row | old e | new e | signed center shift | nesting budget fraction
3 | 52419 | 2424 | +2435 | 0.0926953967073
6 | 413800 | 2424 | +42255 | 0.1079724504592
9 | 51619 | 2424 | -15244 | 0.3422770685213

All shared columns unchanged and all other rows unchanged. All 15 exact row nesting inequalities pass, hence previous complete enumeration and exclusions remain valid. Improvements 21.625, 170.7095709571 and 21.2949669967 respectively. New grid SHA256 29f3d0415ec9b87b520c203636325baba8cba5453060a450028d60e82cce9874.

## Scale threshold theorem and application

Let v=A(p/q-r)+B(h/q-u)-m, U=[C,diag(e)], L0>0, K,H>=0. Fix an oriented rational n with d=n.v-s>0, s=sum_j |n.U_j|. Define a=K max(0,-n.A)/L0^2 and b=H max(0,n.B)/L0. For t=L/L0>0 the exact signed support separation is equivalent to d*t^2>b*t+a, by multiplying the positive t^2 into n.v>s+a/t^2+b/t. Thus the certificate holds precisely for t>(b+sqrt(b^2+4ad))/(2d); if a=b=0 it holds for every t>0. A rational threshold can be certified without a square root by the quadratic inequality, and monotonicity ensures every larger scale passes. This is a sufficient exclusion threshold for a chosen normal, not a global optimal threshold of the full model.

Exact zero-scale classification excludes all three with ratios 2.8316324240, 1.1838343012, 1.3954108652. Exact signed classification at L0 excludes indices 5,8, but index 0 has a strict full 29-generator feasible witness, slack 0.04848840141225504. This explicitly distinguishes asymptotic from finite-scale saturation. At 10*L0 a separate signed classification excludes all three. Sharper exact rational threshold from the zero-scale inverse-pivot normals:

index | first passing t on 0.001 grid >=1 | directed support ratio at threshold
0 | 1053/1000 | 1.0001981553301469
5 | 1 | 1.183834301183856
8 | 1 | 1.395410865157083

Index 0 has b/d approximately 1.0526774874385532, a/d approximately 2.52497404270772e-156. t=1052/1000 fails for this normal; t=1053/1000 passes strictly. For 5,8, a=b=0. All normals have nonzero parameter response. All claims use exact rational comparisons; decimals are displays. Independently executed standard-library compact1175.py reconstructs the model delta, verifies thresholds and strict full signed witness from fixed free coefficients and Gauss-Jordan inversion; no LP, no new integral calculations. Source f1f28ca4b3d531bd90581fca68f17544791c10d4:research_notes/portable_direct/2026-11-29_r6_prefix1175_compact.py; local SHA256 20235eeaac0becbf80cf466789cf73d37f3bc8b5f533cf5d347a74e5d443691f.

By inherited complete enumeration and nested-model certificates, for L>=1.053*10^156 no primitive relation with q<=10^102 is feasible. Conditional Stage46 application: b-a>=q>10^102 at that scale. At L=L0, q_star=392269693447284031420448826670649691440437649526448075294020958165367730390141254375099290440585568039 remains feasible in the auxiliary outer model, so the prior lower bound at L0 is unchanged. The zero-scale exclusion is not an unbounded-q theorem nor proof of actual arithmetic anomaly existence.

## Reproduction

Extract PREFIX-1174-execution-evidence.zip, then moment1173.cpp from its nested PREFIX-1173 archive. The actual moment1175.cpp is moment1173.cpp with mpz_ui_pow_ui(H.get_mpz_t(),10,165) changed to 169 and its main replaced by:
int main(){auto m0=moments({0},{6},12000);cout<<beta(m0,10400,0)<<endl;cout<<beta(m0,12000,0)<<endl;auto m2=moments({0,1,2},{4,1,1},11200);cout<<beta(m2,11200,2)<<endl;}
Build g++ -O3 -lgmpxx -lgmp and run to moment1175.txt. Its SHA256 aa67f2d14f0aa8e2e9effaa0b23adfe071cad8e5556ba526038208bcddfb5341. Actual moment source SHA256 66a792a7a9c680755ec1f72cc9b46bbab52260fb7b6d9f9d7dbd9bf00dc4c655.

Actual radial1175.py is radial1174.py with input grid1174.json and output grid1175.json, the loop break replaced by 'if i not in (3,6,9):continue', raw v from int(open('moment1175.txt').read().split()[{3:0,9:1,6:2}[i]]) and assert v//10**19==oldraw, and both 10**165 changed to 10**169. SHA256 dbcfd40b53eb8b268b6ba0fc5ab4b5e4171f49cacd160fc39a1da9d4fb9f3f73. Actual classify1175.py is classify1174.py with grid1174 -> grid1175, classify1174 -> classify1175, and (0,1,4,5,6,8) -> (0,5,8). SHA256 162b9e97eb3a842df9ceffb8683c3e3992bb876d3ecab51847e35d925ae42d77. Actual classify1175.json SHA256 8f44de6cc7ca7b1bf3efc48a19a4ab17e5432bce1646770a7141a3d7d2548f93; threshold1175.json 210b20055f5ce803e6684ca3bbe98318ca69ba998d27c0c86aca365625b75352. Full local archive contains executed code, logs, predecessor archive, exact new model and certificates. Use compact1175.py for minimal reproduction. Independent scientific review and Activity observation audit remain pending.

## Next

Retain the one finite-scale witness at L0 as regression case; refine the signed scale-residual representation (not merely zero-scale observation precision) or tighten the threshold with other normals. Rebuild joint section and exact integer coordinates for the larger L and Q range; 7768 prior candidates of the second enumeration remain unclassified. No new cumulative anomaly-window endpoint, unbounded strict separation or B_fix,odd(32) conclusion. Do not recompute the six newly certified classifications or the already executed three raw moments without a specific need.
