# T6 p=13 v=1 Q23: three-atom exact BRC fiber join

Author exact auxiliary arithmetic, UNREVIEWED / NOT_ADMITTED. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca; consume Q24_CROSS_JOIN.md at 18d8e54edb1d48404ece526a63a63c26c6f2cb3e. Cap C=2331, atom b in [1,179], 13 not dividing b, order floor(b/13), mass 13b-1; both sides have order <=13. Q=23 therefore has exactly (12,11),(13,10) up to side exchange.

## Exact fiber lemma

Let G=product_{k=1..6} Z/(13^k), S(b)_k=b^(-k) mod 13^k. Peel b=1,2,3, all order zero and masses 12,25,38. Each side has a unique base multiset B omitting these atoms and three nonnegative multiplicities n. Let F be the six-by-three matrix of their signatures, L=13^4, A=F rows 4,5,6 reduced mod L. A is invertible over Z/L: mod 13 it is a Vandermonde matrix on the distinct nonzero inverses of 1,2,3 times invertible column factors; independent exact determinant mod 13 is 2.

Define x(s)=A^(-1)(s4,s5,s6) mod L, and h(s)_k=s_k-(F x(s))_k mod 13^k for k=1,2,3. This is an additive homomorphism since L is divisible by every lower modulus. It annihilates every filler signature. It is a surjective exact quotient key (not assumed to identify rosters) of size 13^6=4,826,809. Keep raw upper three residues, base identity and remaining mass for each base. An equal full signature forces h(B_left)=h(B_right); for each such pair, d=S(B_right)-S(B_left), delta=n_left-n_right must solve A delta=d_upper mod L. Each actual |delta_j|<=floor(C/12)=194<L/2, so the centered representative is the only possible integer solution. The smallest side filler vectors are delta_+ and (-delta)_+; any other nonnegative solution adds the same nonnegative vector on both sides. Hence the pair permits equal signatures under the two mass caps if and only if these two minimal filler costs fit and the three original upper congruences hold. The lower congruences follow from h equality and the definition of delta. If the pair passes, original base indices and delta recover a concrete minimal witness; any additional shared filler is exactly the residual fiber. This is exact for the declared observer and budgets, including empty bases, repeated atoms and common filler. We do not infer that equal keys alone imply equal full signatures. No floating arithmetic, probability hash, or dropped multiplicity.

Sorted recursion emits every base once, including further q=0 atoms when remaining order is zero. Splitting at depth 3 partitions the recursion into prefix emissions and disjoint subtrees. The two-atom or one-atom cases and order zero fillers remain included through the exact recovery formula. Every residue comparison and cost is integer arithmetic.

## Actual execution, local auxiliary C++ (not native)

g++ Debian 14.2.0-19, -O3 -pthread, four worker threads. Q12 base 1,179,995; Q11 base 24,739,092; 18,928,801 matching quotient-key pairs, zero pairs meeting the two minimal filler budgets, zero full matches. 2,642,363 and 50,218,526 recursion visits. 0.79 s wall, 62,080 KiB max RSS, exit 0. Q13 base 8,053; Q10 base 186,722,182; 152,637 matching quotient-key pairs, zero budget hits, zero full matches. 20,766 and 346,979,387 visits. 3.81 s wall, 30,964 KiB max RSS, exit 0. Both repeated runs stdout byte-identical.

Independent generating-function DP omitting b=1,2,3 matches every base mass coefficient, and convolution by 1/((1-Y^12)(1-Y^25)(1-Y^38)) matches every full mass coefficient of the independently computed full product. Q12 217 base / 226 full nonzero coefficients, 13,584,651 full rosters; Q11 376 / 395, 568,687,514; Q13 58 / 58, 27,866; Q10 530 / 564, 7,433,858,048. Counts represent full coverage by exact fibers, not enumeration of billions of full rosters. The preliminary uncompressed Q12/Q11 join reached its build then timed out; no exclusion claimed from it. The executed three-atom method is the replacement proof route, not a native benchmark.

## Immutable reproducibility pins

All following remote blobs were checked against actual local bytes:
- high_q.cpp @9a875b3001e20931c8fb9a7395d3ba9b38cf6163 (prior source; local SHA256 bbc74f8870d18f60f27397add2a5c43122ce22832ed87e16c9be9e3b6c2fb368)
- q23_fiber.cpp @f51cdf2896682202811a80ac245552a78ccb1a99 SHA256 ce0880e6a6fa5c1febcf856324c12e2b85d56cdb31e2fef8b2e3c76136584260
- verify_fiber.py @fdacf2694ef47d7ae36bacef4b4c7cce7370ebbc SHA256 97549a96103834f8d86c9754b7653e2fc07cdc769b04fab77dbc9db5d8e495ac
- fiber12.txt @55700792b47237ec8e1c256ce3adbe83d922f702 SHA256 ad199f116ffc75abcb45957ee899fe4753861cbd63cc76114392120f987b4ca9
- fiber13.txt @1956d77ba0cf1ea04876b04be61b45239f930bc6 SHA256 786beb8b480bfc4a156be3c5a9ce12497b70cb5e3f3cfc2d0dbb73ce66aa2f99
- verification.txt @ffce2d446f5fa2762e607960f1836bcc90d95dbc SHA256 806cb8e702cbbf57d95fc9ed82e32cc458f256982b3186cacfb843250e8d7049

Thus Q23 excluded, together with Q24..26 at p13 v1. T6=2332 OPEN; no claim for Q14..22, Q1..12 historical inventory, other primes and H0/lower-layer completion. Next Q22 splits (11,11),(12,10),(13,9); use exact residual coordinate range joining or trade off two- and three-filler quotients to control pair explosion. Do not repeat Q23..26 or Q13. Own Researcher EM-DIRECT-D03BC9, SID MCP-7f3df4435e40430b832e8d5ff2137718, RA-A468735D7C934B25C4B9614F; own recovery nontruncated no run/upload, ordinary original #7066 OPEN zero comments; no protected claim/run/progress, Result or review; D24 native obligation separate. No scheduler changes.
