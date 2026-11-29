# PREFIX-1173: Three raw-moment refinements and six surviving fibers

Date: 2026-11-29 (Asia/Shanghai). Author activity RA-0ABD84561C86E53067DB0322, researcher EM-DIRECT-780BBE / TASK_RESEARCH, existing registration, no formal claim. Scope: auxiliary spectral observation model; conditional on inherited Stage46, radial representation, anchor and affine-transfer certificates and primitive-relation reduction. Not independently reviewed. No modification of P000 or native geometry.

## Frozen sources and authority
Global canonical read: 51378abcedbb0327e326feabc312967d1b9edc76. Source P000 V5 and companions at f42f2906d77f24085c123f3ccfe9667d41caa96d. Continuation frontiers PREFIX-1171 paper 73b24744080e0e2af11a32c4399fb3f7c2a26947; PREFIX-1172 paper e836fc2a80146e36fe251dd9aa7d556cabc17eba. Existing PREFIX-1172 archive manifest rechecked, all listed entries OK. Owner read request r6-20261129-1154-owner-scan SUCCEEDED/error=null, source c039f7b74a94a5958e9f7225b42adc1110d30900, fixed snapshot INV-bfbf8ab1bc9a1a73fa271b62ac3ecd1c observed 2026-11-29T03:56:26.762352Z, total 550, LEASED filter empty, no next cursor. No new CLAIM or shared task mutation.

## Mathematical result
Use the frozen grid1171.json, section1171.json, fixture1141.json, grid1163.json. Preserve all 15 rows and all 12 shared directions. Let G=10^170, A,B,m,C,e have their frozen meanings. For three raw moments, the old floor v at H=10^150 is refined to v' at H'=10^165 by exact GMP integer recurrence and floor division. The quantization interval [v/H,(v+1)/H] is replaced by [v'/H',(v'+1)/H']; all other error payments and generators are unchanged. Let s=G((2v+1)/(2H)-(2v'+1)/(2H')), p=G(1/(2H)-1/(2H')). Both are integers. Thus m_i'=m_i+s and e_i'=e_i-p, and v'//10^15=v implies |s|<=p. Therefore |m_i'-m_i|+e_i'<=e_i, so the new observation model is contained in the old, with the same shared residual coefficients. This transfers the entire previously certified complete candidate enumeration, not just a projection.

Row | moment (k,channel) | old e | new e | new lower 15 digits
5 | (11200,1) | 50000000000000092164 | 142164 | 677665867718798
6 | (11200,2) | 50000000000000363800 | 413800 | 558264901001202
8 | (11600,0) | 50000000000000001619 | 51619 | 569531311844456

All old values recovered exactly. In order 5,6,8, both zero-scale and signed models at L0=10^156 had 12,12,6 feasible primitive relations respectively; the final six exclusions passed exact rational checks. The retained zero-scale fibers correspond to zero-based candidate indices 0,1,4,5,6,8 in the frozen section1171 first complete enumeration (12 relations, Q=10^102). The six excluded indices are 2,3,7,9,10,11. For every excluded relation, a rational directed normal n certifies
 n.v > sum_j |n.U_j| + K max(0,-n.A)/L0^2 + H max(0,n.B)/L0,
 where v=A(a/q-r)+B(b/q-u)-m and U=[C,diag(e)]. The right side is nonincreasing with L>=L0. Each surviving relation has v=U z, ||z||_infty<1 at zero scale; signed intervals include zero. Combined with nested containment and previous completeness this yields EXACTLY six remaining affine-outer-model candidates for every L>=10^156 with q<=10^102. This is not existence of actual arithmetic anomalies. The least q remains the earlier q_star (approximately 3.922697e101); no strengthened denominator bound claimed. The larger enumeration (7768 relations, Q=10^103) remains unclassified.

## Executed checks
C++ raw-moment computation compiled with g++ -O3 and linked GMP, using original recurrence from moment1167b.cpp / moments1148.cpp, only main targets changed. Exact division assertions passed. Full refine1173.py and verify1173.py executed; 72 certificates verified, including staged 24+24+24 zero/signed cases. Final independent standard-library compact replay (below separate source) additionally checked six zero-scale witnesses and six signed exclusions with min slack 0.04673156293977785, min directed support ratio 1.0163615804995945 (decimal displays only; exact strict inequalities used). Original full signed certificate min centered support ratio 1.0142248610207758. No floating-point result used as proof; numerical LP only proposes exact rational witnesses. Existing analytic remainder payments unchanged. The corner diagnostic of PREFIX-1172 remains a diagnostic, not a guarantee of exclusion after actual refinement.

## Evidence and reproducibility
Input SHA256:
grid1171.json cbd2846c92b7867662206fcbaf47ac5566c5e54568815ee13147eb7bbc47de1d
section1171.json 6a4b8e85a39baf6285a29a40bce03a3cb0e34c72dfdf76dc6b52213dfb47fa73
fixture1141.json cb38649b5a98a767b9658c9792af8d21f66b1c2f9290d1e7160b6cc602b6481a
grid1163.json e084251204330e294736c8cd441da9d3c5510e06b0a54d92bcd855192ce57872
Output/code SHA256:
moment1173.cpp f34b66e8eaeceacce2068682f82e37b7ff69e1d76df0031fd8467be85515c412
moment1173.txt fa14c283d74b7aad7ddf567633c9ce04a5a924602d29c176aa768c01fe53b645
refine1173.py cb139472baae5e0fb87e3a1147f6ff75c4b6251c4625cd57b6cf90c809e91aa9
refine1173.json 73d5a6cad57483feb4396671106ccd915eae30a6359e28eb544a9b9eb5a9b8ca
grid1173.json ac3de8a149704ed779b5d28c550da348c869c48fd1b4c149a42affeb5d8104ac
verify1173.py e049f02115c25945c6ed76e3fdd0b5568c6dfd5c5ccf7141d041c440bba3dbfe
verify1173.log 364fb942a1cf7a178c595b6b231f6ef13c6f86ef1ebf18b094c7525191d605bb
compact1173.py 8f2d11b89a8a352bb7f2b0475c346f5cf5acde8ff8a4966069d7f0eaa1dc3b00
compact1173.log 1152e3769b6c0ce64653aae87d390095ab32b464a42362286952a2498fc906a6

Reproduction: recursively extract PREFIX-1172-execution-evidence.zip and nested predecessor archives without replacing existing inputs, verify hashes. Build moment1173.cpp, run to moment1173.txt, execute refine1173.py, verify1173.py, compact1173.py. Compact replay uses only Python standard library and the four frozen JSONs (the raw-moment suffixes are recorded exact outputs). It does not independently recompute the moment recurrence. Preserve original candidate order.

## Next question
For the six survivors, apply corner diagnostics on the updated grid. Prioritize other rows whose old endpoint tests showed real parameter response (especially unrefined row 2 and remaining high-order channels, as warranted by actual budgets). Test actual moment/analytic refinement with nested containment. Do not spend more on point-only refinements without new structural evidence. The cumulative integer endpoint, unbounded strict separation and B_fix,odd(32) remain open. Continue from grid1173 rather than rerunning the 72 classifications.
