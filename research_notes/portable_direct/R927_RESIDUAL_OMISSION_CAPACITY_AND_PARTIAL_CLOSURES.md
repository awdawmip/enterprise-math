# R927 — Residual omission capacity and partial nineteen-support closures

2026-12-01. AUTHOR_ANALYTIC_PROOF / EXACT_FINITE_PARTIAL_CHECK / NOT_REVIEWED. Direct informed continuation of R926@edf4355f4fd273bf588100174faa3ce90818f5ed, R925@5c0de86d12eb4793e32c27670bf6ee1be25eac1e, R923@ed4ae384c181f816b566f164c97df9b839f50a3b. Fixed R904@737a186195725cb0a0a896121f13cafd6504ca9e, R895 W, M=14, scientific pin a72226e2430ffa4786321ac86e7f0c599d5f0389. Static auxiliary graph (not native BRC arithmetic). Global entries read at main and checked at c21a2cdbd7697a5f8d63341a3c249f4ccb95768f; P000 projection matches canonical blob 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview and Source foundation unchanged in scope. Own live identity not established, no shared claim or task mutation. Original R926 owner request succeeded; new r927-20261201-active-read succeeded with empty RUNNING list as of 2026-12-01T00:24:09.446281Z at Source b2a7b17bb2da739a906e322a5e144e8874c9f574. This is a dated observation, not authority.

## Residual capacity theorem

Fix one of the 59 valid directions. Assume a proper 32-coloring of the 26x61 projected graph with at most two phases in each group-color cell, and exactly six dirty groups J (a dirty group contains a nonuniversal pair). Let K be the 20 clean groups outside J. Let hit(O) certify that the complement of a seven-element omitted-group set O contains an incompatible universal-pair support certificate. Let S(J)={x in K : hit(J union {x}) is false}. Being unmarked does not assert feasibility.

If any extension of J is marked, no color can support universal pairs in all 20 clean groups: its restriction to the 19 clean groups outside a marked x would contradict that certificate. Every color supporting exactly 19 clean groups must omit an x in S(J). In a clean group, write e for the number of unused colors and u for the number of paired colors. The group has 61 vertices, so u=29+e and the count of colors without a pair is 3-e <=3. Thus at most 3 colors supporting 19 clean groups can omit a particular x. The 20 clean groups require at least 580 universal pair cells, while 32 colors supporting at most 18 groups each supply at most 576. If |S(J)|<20, at least 4 colors must support 19 groups, whereas at most 3|S(J)| can do so. Therefore a necessary condition for a six-dirty-group coloring is |S(J)|>=2. This also holds if |S(J)|=20. In particular, a single unmarked extension is insufficient; complete seven-omission coverage is not needed to rule out J.

More generally the exact accounting under absence of 20-support is n19 >= 4 + sum_{j in K}e_j + sum_{c:s_c<=18}(18-s_c), where s_c is the clean support count of color c. Together with n19 <= sum_{x in S(J)}(3-e_x) this bounds lower-support deficits and unused colors simultaneously. Proof: sum_c s_c=576+n19-sum_{c:s_c<=18}(18-s_c)=580+sum e_j. This is a conditional combinatorial statement for pair-limited colorings only.

## Partial exact computation

Frozen input hashes match R926:
- patterns.txt 6d7b422e679fe6a460876ecaa63e744ae77237eb3a5e855502d58b9535cc809f
- cap20.txt cc749fd3c32bf059a567a5cdf7b3893eb0e08a94047065fb836f221119e94606
- r924_final_certs.txt f3754bce78a9b2fe93629f11e7bbc1021731e85d6b2fa3e249eb36808be580fe

The original full t=11 computation was stopped after a 30-second timeout, without a retained complete row. The replacement used R925's exact CSP with an outer 18-second per-direction soft cutoff (checked between seven-set tests, not within a proof). Every retained certificate was fully solved and greedily reduced; none of the completed tests returned feasible or node-cutoff. The full coverage loop then ran. R925's alternate-anchor direct-four-difference verifier rechecked every new certificate and enumerated all six-transversal extension counts. Prior certificates retain their earlier verified scope.

t  initial-unmarked  final-unmarked  six-transversals  new-certs  generator-nodes  verifier-nodes
11 41832 28719 2706 365 52739184 35270379
12 35638 20255 2300 439 52971092 31073724

Histograms (index 0..20 = number of unmarked extensions, counted over original R923 six-transversals):
11: 0 124 154 173 245 82 85 32 56 49 21 27 0 0 0 0 0 0 0 0 1658
12: 0 170 195 257 260 102 29 11 39 59 164 0 0 0 0 0 0 0 0 0 1014

Thus 124+170=294 previously unresolved six-group candidates are rigorously excluded by the new capacity theorem, leaving 4706 of the 5006 in these two directions. Relative to R926's 90590 globally remaining six-group candidates this leaves at most 90296, with no reclassification of the other directions. The 804 new incompatible certificates remove 28496 seven-omission sets (13113+15383), leaving 48974 unmarked. Neither direction's N2<=18 global bound is complete; cumulative completed directions remain 20/59. General fixed-mapping bound remains 17..18 bits.

## Complete retained new certificate evidence

The two following strings are zlib-compressed arrays of little-endian uint32 certificate masks (group i is bit i), Base64 encoded, in generator order. Decode with Python struct.unpack('<%dI'%count,zlib.decompress(base64.b64decode(data))). The compressed-byte SHA256 hashes are listed. Combined raw original two-line output SHA256 dcb4d018cb0d89c094ee488f7647164161881372bb73d24e43055a467aa70765. Reconstruct the original rows by joining the header and decoded masks with single spaces and a final newline for each row.

t=11, count=365, compressed SHA256 1b132c4086d712d7fc84614636c379e3e8ae54d70def192be7723daf34702002
header: 11 41832 28719 2706 2706 365 0 0 52739184 365
eNoV00toY1UYB/CTXhcisxBxUaWKlCKhVAklyp2SkaEUGYYiocYhSkdCyEAsQZKSgVSyyNJlt+LCLrNwERBpxNf1OfE1U51RKz7mjs+OjmN818eoPxc//je553znu19uQvg3Cr0/o3D4nyjcQu/TKFSuRKEoj8jclUzIyuTvKGzRpE6ZEjF5Dv9lPxW1kj+spUmdMjHpfhQ6tJmn97N9v9vHtSQ/2cfm1+r8pgcWyXGAafeSX62hSZ0ai5SJmWOa9FwUdn6JwkB2ZJsGVVa5mwK3UtFHkRzpj/YxeNceWaXFeByFLr1v9PuDfkkuZ8LWZb18a1ZyiUmu5wDJ93qlSZ0aZZaJuYb0kvMY0KfDCi0arL5tVvIGkrfU+858nJeVfTlFelGNi5kwoO16hRYNVpnnIOM9z0DRM2RJP4/CiL55x7RdN6i6niX9Sl1GDOjTpkqLE6xylAKzjL+MwqVXo7ArhyywwcMM/j/rC/NgfCET9i7ohzX2U3M9H4Wrz0+Eq2TlM32So+5dXCRmms4n+qDysTXk2PnI97RZ4SjzrO/6zT60liJL5MgywyQ775nrB/oiZud9tSjRoEqBrnepeXYilM9aR9c7ssbWmYmweVr9M94DlsgxwyT905nQdD8mfccc6NCmQYFNv22fJmVi8swxRfqmfXQoMH4jCnvsMqTLOms8wAL7oyg8QnrKMzF6RY1TE6HvukmdKmXyDF+OwpOvO4Pxa1E4x5Aua4zd76hRYP8ltem9aLYUOcISObLMMPmE/4NMXjAn6tQocR0xedLnzYARfTq0qdJimYc4wQr3cx8F5jnIHcxyGzdy09N6fs6c2GXIOhuc5BjHWeAQybN6fFyPskaZks+xzDN+Rh2GdFlng5OscYzj3Ms9LHCIO7mdmx8zt6G58SB3kWw7k0dpUqdGmRLLTzlf5pnbzoSp7eg/ItbVLQ==

t=12, count=439, compressed SHA256 6f36ca2c7ca636899e3300a9ecac07c986525a11a74b8c0219c052614145b796
header: 12 35638 20255 2300 2300 439 0 0 52971092 439
eNoN1E1sVFUYBuDTOS5YsEDiopqamEpIqTVOSEOGOk0IMaYhxDSERW2qaUZCxmYgN5ORXMjUzJKFCxYsXGBsDIsuWAzSKgjVUVHxf9Sixd+hgCCiDjIo/vssnrz3zMy55ztnvntD+C+G2p8xTLLq3xhWUPvHmFFGyH4TQ5/slo2/Y0gokmPTXzHcQ+OPGGY4wH4SioyRY/BcDKsZcN0jm7diuLIUQ10+Q0qe2m/WZtXvauE2ssYzN92b/SQU2cFmxthKjsGzMfTKdfTQ7FiHCgVKTJCn8Zn73siEA3Lyhr2SpY9uWp+qj+RX96Z1PYal65lQl4c5SEqFAiUm2Eae9Wyk3Y7hOFXK1H52br/YIyuYNM5+pJaf7PHDGM5cs6YsGu9gjK3kGCD1fYnG++ZcNfdHNdNNYtz6wb6ZJaVCPxPkaV9RC43L5nPgclcYlSNkGeAOWm+7D3WS761P85LzfCuG07LOEVIqlNjCw+RZS/tiDNcoM0XrQldoXjD3TWcoE3K0lzOhfT6Giyyfz4RFOUeVMrvPd4VxuYFhOq0Y9lD71ll+pwdZQZ9xQ5/OUGQNm1lJL+nX6qRA7StnTx/ZL52XvkwpnesKBTmhP8vMfKHvGGWEh9j8uXmyV+90y5XM+qxIjgFaerFJncOkbKPEFp5kLffyKO1F+6XMFOMMMWuNhDEG6aGiL/O0P3FmLDdjWJRzVCmzlynGGaLjN/uY0WuTH9sPI6whQ9HnJX1XYDtb6KGfqQ/M028JRcbIUX9PfaS039UbVCmzk7vYd0ZPv+N3JGwlxyD99JDqsTwX9dYSc1Qps5NdPME4jzDEfXROuz+7uaKnljhCSp7OG5nQeT2GE1zlEmfZwzQP8gCPc7MRw9PUXnM+jD6vL2Qf3Sf11avOgIQcrQX/L3VmeZaUCgVKTDznvSc3LsTaqoW4Keu6f6Er3C/vpn3Ku4HqIb0hhximYb0ZkpOZUHzF8+i6l7rr9gl7ZYnjzHGEQ1QpM8U4Qwyz4WgMt47HcIp9NF723LOfhCI7GGP7MfuTg/SyjtXcSfMl/yV1UirkWU97Xl0sMccL812hKsvs5Smm5jNhlxznMYYZmo+12+WtObUxTUsNTeocJKXANvKsP+Z98aJ1qFKmY4/LnGL6aPwf3P45zw==

## Reproduction

Use R925's printed r925.cpp and verifier / R926 frozen input bundle. Generator modifications: replace 'vector<M>newC;nd=0;' with 'vector<M>newC;nd=0; auto started=chrono::steady_clock::now(); int budget=atoi(argv[4]);'; before 'if(!hit[m]){vector<int>v;' insert 'if(chrono::duration<double>(chrono::steady_clock::now()-started).count()>budget) break; '. For deterministic prefix replay use tests>=365 or tests>=439 instead of elapsed time, before the same branch. This latter deterministic replay was not run; retained certificate replay was run. Actual generator SHA256 42e579f2e82e65a045b04f683c44afc188706573b730996d1d5ecc532059a018. Compile C++17 -O3, run separately with args 11 11 2000000 18 and 12 12 2000000 18. Actual verifier from R926: replace 'r926_all.txt' with 'r927_all.txt'; replace 'int cnt=0,bad=0;' with 'int cnt=0,bad=0; int hist[21]={};'; replace 'for(uint32_t b=all^j;b;b&=b-1)assert(hit[j|(b&-b)]);' with 'int z=0; for(uint32_t b=all^j;b;b&=b-1) z+=!hit[j|(b&-b)]; ++hist[z];'; replace '<<bad<<endl;' with '<<bad; for(int z=0;z<=20;z++)cout<<" "<<hist[z];cout<<endl;'. Verifier SHA256 ed7cd581861bf58241ccc1efd7085075b09b77bf6e76f7d307d47d4abc08c86f. Reconstructed r927_all.txt is the verifier input. Full verifier output SHA256 3bed248064bf7cdbefe03e77fd3c67ff4a3e48eff0377c0ee593d3ea52bdec45.
Actual author cross-check; no independent mathematical review.

## Next

Seed the generator with these 804 masks and skip all already marked seven-sets. Prefer unresolved extensions of six-transversals having exactly two unmarked extensions (154+195=349 candidates): proving either extension impossible suffices to exclude that six-set. Preserve each bounded checkpoint, then continue global coverage. Do not restart the previously verified certificate searches or assert N2<=18 for t=11,12 until coverage is complete. Activity association remains pending without confirmed own identity.
