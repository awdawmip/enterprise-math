# PREFIX-1180 — complete 10^103 exclusion by radial coefficient rounding refinement

2026-11-29. R6 portable-direct continuation of PREFIX-1179 (1e78bf4d1c2354d9797247268da7b17e78056879), existing provenance EM-DIRECT-780BBE / RA-0ABD84561C86E53067DB0322; no authenticated new CLAIM or formal Result. AUTHOR_ANALYTIC_PROOF / EXACT_RATIONAL_AUXILIARY_COMPUTATION / CONDITIONAL_STAGE46_APPLICATION / NOT_REVIEWED. External auxiliary spectral observer, not native X6 or complete native slice. Frozen P000 V5 f42f2906d77f24085c123f3ccfe9667d41caa96d. Complete 7768 primitive-relation enumeration inherited from PREFIX-1171 73b24744080e0e2af11a32c4399fb3f7c2a26947; Stage46, radial representation, anchor, affine transfer and primitive relation reduction inherited, not independently re-proved. PREFIX-1179 attachment SHA256 manifest checked; local compact1179.py executed PASS (388 -> 51 -> 9 -> 8). Remote previous compact blob metadata differs from actual local file (remote e119cf6e1d7017f6e96c7a7acde73557e3479a36; local c017a78b7a30d2a8749495889552cb4b5f2c8486); use exact local attachment with SHA256 0850db0af335ffe63ef4620a61a3648628aba15930889d95435a06e835a34957.

## 1. Four remaining raw moments

Use exact GMP recurrence of PREFIX-1179, R=36/25, N=600, integral enclosure grid 10^500, raw quantization grid 10^169, output grid G=10^170. Four new raw moment integers recover original 10^150 floor integers by division by 10^19. All interval same-cell checks and rowwise nesting pass. First attempted channel-one multiplicities (5,1) failed exact divisibility; corrected to inherited (4,2) before generating accepted input.

row | (k,channel) | old radius | center delta | new radius
---|---|---:|---:|---:
2 | (10000,0) | 52419 | -36285 | 2424
5 | (11200,1) | 142164 | -29104 | 2424
13 | (14400,1) | 51219 | 40776 | 2424
14 | (14400,2) | 51219 | -23025 | 2424

All 12 shared columns unchanged, other rows unchanged. Radius units 10^-170. Classifier on eight true survivors plus index 6859 (already excluded in PREFIX-1179's additional separator, still in screen1179.json) gives exclusions 359,5321,6859 and six zero-scale feasible candidates 1066,2013,3391,5152,6053,7593. This diagnostic distinguishes the nine-item intermediate list from the actual eight-item prior frontier.

## 2. Rounding refinement without repeating raw moments

The remaining error in 13 raw-moment rows was dominated by the coefficient-floor payment rather than raw quantization. Let J be the radial coefficient rounding grid, G the final output grid. Each coefficient integral is enclosed and its two endpoints must give the same integer floor on J. Each of four Frobenius branches has N+1 terms, plus at most one integration constant term. Each floor differs from its exact value by <1/J. The verified anchor envelope max_i(|cc_i|+sum_l|W_il|+dr_i)<1 bounds the coefficient error contribution by (4(N+1)+1)/J. Inherited analytic tail and radial truncation payments remain. Thus the radius is

e_i = ceil(G*(tail_i + 1/(2*10^169) + tails*R^(1+[channel != 0]) + (4*(N+1)+1)/J)) + 13.

The 13 is the inherited outward payment for flooring center and twelve shared column entries on G. Preserve all existing error sources and shared columns. Raise J from 10^170 to 10^175, leaving raw moments, G, N and integration grid unchanged. The coefficient term payment changes from 2405 grid units to 0.02405. All 13 new interval floor checks passed, inherited expansion tail bound approximately 7.473262856574532e-269 after R^3 payment, and all row nesting inequalities hold. All 12 shared columns unchanged. For rows 2..14 the actual center shifts are [107,107,107,108,10,107,109,107,108,110,110,109,10]. Each radius shrinks from 2424 to 19, exactly 2424/19 (~127.58) fold. Point rows 0,1 unchanged (15,95).

Nesting proof: for each changed row, |m'_i-m_i|+sum_k|C'_{ik}-C_{ik}|+e'_i<=e_i. Thus the new observation image is contained in the earlier one with the same shared coefficient vector, via a rowwise adjustment of independent box coefficients. The signed scale residuals and affine target mapping are unchanged. Previously excluded candidates remain excluded and complete prior enumeration remains covering.

## 3. Exact all-scale exclusion of remaining eight

For L0=10^158, t=L/L0>=1, v=A(p/q-r)+B(h/q-u)-m, a=-KA/L0^2, b=HB/L0, U=[C,diag(e)], admissibility requires v=Uz+alpha a+beta b with ||z||_infty<=1, 0<=alpha<=t^-2, 0<=beta<=t^-1. For every oriented n,

n.v <= sum_j |n.U_j|+max(0,n.a)+max(0,n.b).

At t=1 rewrite using w=v-(a+b)/2 and columns V=[U,a/2,b/2]. If |n.w|>sum_j|n.V_j|, orient n so n.w>0 and expand to obtain the signed strict violation above. Since signed support terms are nonnegative and their scale caps decrease for t>=1, violation holds at every t>=1. Fixed pivot indices (zero-based) [5,0,3,15,16,4,1,19,20,28,22,23,2,25,26] in V give an invertible 15x15 matrix. Rows of its rational inverse supply all eight separators, each with nonzero parameter response (n.A,n.B)!=(0,0). No LP used in the final verifier or needed for final pivot certificate.

Exact centered support ratios, displayed approximately:
359 135.54563991098328
1066 17.22294408326338
2013 14.842283457897722
3391 13.235035386331193
5152 45.054351194947685
5321 19.608597747430768
6053 72.87853086017573
7593 38.95149412355299

Each ratio >13 by exact rational comparison. This is the centered-box support ratio, not an uncentered signed ratio. Compact verifier separately checks the oriented signed inequality itself. All eight excluded; hence 7768/7768 primitive relations excluded in inherited complete search domain. Under inherited analytic premises,

L>=10^158 => b-a>=q>10^103.

This is a finite-denominator exclusion over an unbounded scale tail, not unbounded-denominator separation; B_fix,odd(32) remains open.

## 4. Reproduction and evidence

Full local execution bundle PREFIX-1180-execution-evidence.zip includes prior frozen inputs, four raw integers, both new grids, exact classifiers, compact certificate, logs and SHA256 manifests. The standard-library compact verifier is published at f382d27f506a003cca8e0794d6d88f0dd6c7b46d:research_notes/portable_direct/2026-11-29_r6_prefix1180_compact.py (Git blob 45f20d3dbc70c9d11b19ef09b8f7c6ea3316cf8c, local SHA256 5d3d2bc2471e0686503251019c5edcc44690cad9ba30f090a0dc7cd40328755a). It ran PASS using actual local compact1179.py and verifies both nesting steps, eight signed support inequalities and ratio>13. The final verifier uses only Python standard library. Analytic computation uses exact GMP recurrence and Fraction outward interval arithmetic.

Reconstruct moment1180.cpp from moment1179.cpp by replacing main with:
int main(){auto m0=moments({0},{6},10000);cout<<beta(m0,10000,0)<<endl;auto m1=moments({0,1},{4,2},14400);cout<<beta(m1,11200,1)<<endl;cout<<beta(m1,14400,1)<<endl;auto m2=moments({0,1,2},{4,1,1},14400);cout<<beta(m2,14400,2)<<endl;}
Compile g++ -O3 moment1180.cpp -lgmpxx -lgmp -o moment1180; run ./moment1180 >moment1180.txt.
The exact raw integers in that order are:
5985628406006124643664866341961359214265995267008379456896498704489460933380445317558255723538102273700317861878562137967864392538270953852852194194276734640704138628
3435633203360643531086212407845910809449465631308879188359181434946192837787188762760740804415852617868496117970093822469810798554995229850705896776658677187987906
2081668787374848093631278389727320862669063739883103980924862508160671582291063329838452951990903899397205097898933504492719263689486903023569359534324112986790916
888388625345406798225056698161998914161131331085553579799067303283782908333889994152506983712180293038144532203696839743103495338643562958549348777070575547302

Reconstruct radial1180.py from radial1179.py: input grid1179.json instead of grid1175.json, select rows (2,5,13,14), read moment1180.txt with map {2:0,5:1,13:2,14:3}, output grid1180.json. Reconstruct radial1180_tight.py from radial1180.py: set J=10**175, input grid1180.json, output grid1180_tight.json, remove selected-row filter, construct raw169 by reading each row's i and raw from grid1175.json, grid1179.json, grid1180.json (assert keys exactly 2..14), replace per-row raw text lookup with raw169[i]. Retain all exact checks.
Executed SHA256:
moment1180.cpp fdc9368e0302be6885ee9a9e5c9878fafb9f4195b2fc9d3f5f0f57a5e3c878b3
radial1180.py ff04076e32dc7bbb73df6b94d50ebe83c8c0cfaeb144985a559d72c14c1e2793
radial1180_tight.py 414c7a0c09babd21ee7f31dc25eb970255f245b059640089e6fc0019d2dcded6
grid1180.json 51049d1ad610327113a07995c5d3b4bf616660b90d81c4d0757d5422322ba3f5
grid1180_tight.json e46e915ca474f48e6dbb68c74acf16438a9b33df48ffda48e1ae2fbe8f3d04f0

## 5. Continuation

Owner request r6-20261129-1850-owner-read-v1 SUCCEEDED/error=null; Source b6b574b173e5e31be9f9228a8b88184eaf4b6333; as_of 2026-11-29T10:49:02.004233+00:00, 550 tasks, LEASED empty, source and event pages revalidated. Existing Activity record read. No formal claim or shared task-state mutation. Next: use grid1180_tight.json to tighten the joint section, rebuild integer-coordinate enumeration for L0=10^160, Q=10^104, with complete exact coverage. Do not repeat the 13 raw-moment calculations. The current 19-unit error floor includes 5 units raw quantization and 13 units final representation rounding; any subsequent precision work should target those terms and the two point rows only if the enlarged list warrants it. Historical remote compact1179 metadata mismatch and independent review remain unresolved. No native transfer claim.
