# Reproduction

Run from this directory with Python 3, NumPy and a C++17 compiler. The observed environment and exact flags are in t6_source/EXECUTION_ENVIRONMENT.json. Budget about 5 GiB RAM for one large join process; run the listed large batches sequentially. Existing stdout and certificates are actual observations and should be preserved before rerunning.

## Verify delivered bytes

```bash
sha256sum -c MANIFEST.sha256
```

## Compile exact production sources

```bash
g++ -O3 -std=c++17 -pthread t6_compute/q18_9_9_tail.cpp -o t6_compute/q18_9_9_tail
g++ -O3 -std=c++17 -pthread t6_compute_10_8/q18_10_8_packed_right.cpp -o t6_compute_10_8/q18_10_8_packed_right
```

## Independent arithmetic and completed-log verification

```bash
python3 t6_review/verify_q9_fiber.py
python3 t6_review/check_kernel_samples.py
python3 t6_review/verify_production_histograms.py --input t6_compute/prefix_0_2325M.stdout --input t6_compute/prefix_2325M_465M.stdout --input t6_compute/tail_465M_470M.stdout --input t6_compute/tail_470M_end.stdout --output q9_recheck.json
python3 t6_review/verify_q18_10_8_suffix.py
```

The last command writes its certificate to t6_review/q18_10_8_suffix_verification.json. Use a working copy if retaining byte-identical original evidence. Each certificate's original absolute execution paths are provenance; verifiers use this package's relative layout. CPU timing, executable hash and regenerated certificate paths may differ on another machine. Mathematical coefficients, scope, zero candidate results and source hashes must agree. The original merge_full_coverage.py consumes the preserved prefix and immutable-tail certificates; it intentionally checks the original tail certificate hash. Do not replace the original tail certificate with a relocated regenerated one before running that historical merge.

## Reexecute complete q9 branch (on a working copy)

```bash
python3 t6_compute/run_exact.py 0 232500000 t6_compute/prefix_0_2325M --threads 8
python3 t6_compute/run_exact.py 232500000 465000000 t6_compute/prefix_2325M_465M --threads 8
python3 t6_compute/run_exact.py 465000000 470000000 t6_compute/tail_465M_470M --threads 8
python3 t6_compute/run_exact.py 470000000 701567521 t6_compute/tail_470M_end --threads 8
```

## Reexecute new q10/q8 suffix (on a working copy)

```bash
python3 t6_compute_10_8/run_exact.py 762100000 1062100000 t6_compute_10_8/suffix_7621M_10621M
python3 t6_compute_10_8/run_exact.py 1062100000 1362100000 t6_compute_10_8/suffix_10621M_13621M
python3 t6_compute_10_8/run_exact.py 1362100000 1615733203 t6_compute_10_8/suffix_13621M_end
```

The preserved earlier q10/q8 prefix is supported by its saved reports, code and coverage-chain audit. This package does not invent missing historical raw stdout. The other three Q18 splits are reused at their original author-computation evidence strength; their immutable source references are in SOURCES.json and the original reports. No formal native admission is implied by reproducing these files.
