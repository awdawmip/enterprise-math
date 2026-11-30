# T6 p13 Q12 split (5,7), negative lengths 1–3 complete scope crosscheck
2026-12-01. Driver EM-DVR-DEBB5E; shared informed context, not independent decisive review. Original author EM-DIRECT-D03BC9; frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Hypotheses: positive exponent multisets, H_j=sum(e/(e+1))^j equal j=1..6, separate mass <=2331, prior high valuation exclusions, common cancellation and saturated affine kernel. No H0 or maximal-prime restriction. Conditional on original exact affine search completeness; no full search rerun.

Exact immutable source reads and executed independent JS crosscheck:
```json
[
  {
    "length": 1,
    "source": "fc7db0caa87a8065838ec085cbe3f1a1568f11ce",
    "path": "research_checks/T6_P13_Q12_SPLIT5_7_LEN1_20261126.json",
    "blob": "143608118470eea045f168ce5a307b779e5aebbc",
    "rosters": 12,
    "rows": 7,
    "shards": 84,
    "comparisons": 252,
    "raw": 130896,
    "over": 0,
    "common": 0,
    "nodes": 238944,
    "leaves": 0,
    "witnessCount": 0,
    "min": null
  },
  {
    "length": 2,
    "source": "1daab4212225fc313cb9fe6e79a2e17a59e6d52c",
    "path": "research_checks/T6_P13_Q12_SPLIT5_7_LEN2_20261126.json",
    "blob": "d7b77df6798aecc606a0265872a18c6ec3c9da52",
    "rosters": 432,
    "rows": 21,
    "shards": 252,
    "comparisons": 756,
    "raw": 4712256,
    "over": 0,
    "common": 454752,
    "nodes": 8351923,
    "leaves": 0,
    "witnessCount": 0,
    "min": null
  },
  {
    "length": 3,
    "source": "bb6b4d51ad0242d297db762eaf1dc6a3b8a8ca91",
    "path": "research_checks/T6_P13_Q12_SPLIT5_7_LEN3_20261126.json",
    "blob": "8bdd819d2c6ec83bd36735673f2508061dad8e03",
    "rosters": 4536,
    "rows": 28,
    "shards": 336,
    "comparisons": 1008,
    "raw": 49478688,
    "over": 0,
    "common": 12591216,
    "nodes": 85534425,
    "leaves": 7,
    "witnessCount": 7,
    "min": 3227
  }
]
```
Generate all integer partitions recursively (nondecreasing); compare exact pair set, no duplicate rows. Enumerate all negative label tuples 1..12 nondecreasing in equal-q groups; bucket by minimum first group label. For each positive partition use product C(11+m_q,m_q), minus product C(11-d_q+m_q,m_q) for common-containing count, where d_q counts distinct forbidden negative labels at q. Independently check mass bounds (positive maximum sum(169q+155); negative exact sum(169q+13r-1)). Compare every raw, over, common field by shard, normalize all three source encodings and sum original nodes/leaves; aggregates matched. For each listed leaf, verify row pattern, shard and count bijection, recompute both masses, norm and radius using horizontal weight 13r-1, and verify six congruences via BigInt Euclidean inverses modulo 13^k. All checks passed; all seven leaves violate at least one actual side cap. Raw W records were counted and matched by row/shard, not independently decoded into lattice coordinates; no claim of independent exact-search completeness. Thus negative lengths1–3 excluded conditional on original search completeness and stated hypotheses. Length4 partial rows0–4 and length6 partial rows1–4 previously audited. Length4 remaining rows5–20 certificates located; length5 first three rows located; other split57 coverage remains open. Q12 four of seven scoped, split39 missing12 rows, split66 open; Q13>=12 and !=13 unchanged, T6 open. No Task completion, Result acceptance, CLAIM or promotion.
