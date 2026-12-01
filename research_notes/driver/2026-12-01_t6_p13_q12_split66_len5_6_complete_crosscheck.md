# T6 p13 Q12 split (6,6), lengths 5–6: complete scope crosscheck

2026-12-01. Driver EM-DVR-DEBB5E; shared informed context; original EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F, frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Equal H_j=sum(e/(e+1))^j j=1..6; separate mass <=2331; prior valuation exclusions and common-atom cancellation. Vertical e=169q+13r-1, horizontal e=13r-1, 1<=r<=12. No H0 equality or maximal-prime restriction.

Executed separate JS crosscheck of all 12 immutable author certificates. For each partition of 6, positive roster count is product over multiplicities k_q of binom(11+k_q,k_q). Enumerate every negative roster in nondecreasing labels within repeated q groups, shard by first label, compute common-containing pairs by subtracting product binom(11+k_q-d_q,k_q), where d_q counts distinct excluded negative labels of type q. All vertical masses fit cap. Verified all 264 unique partition/shard pairs, raw/over/common ledger entries, file aggregate counters, witness/leaf ledger and expected diagonal count. Compact rows reconstruct diagonal multiplicity exactly by negative roster count when partitions agree; diagonal u=0, pos=neg, mass <=2331. For each explicit witness recompute membership, signed horizontal mass, squared weighted norm, radius=(2331-V_A)^2+(2331-V_B)^2 and six congruences sum_pos (13q+r)^(-j)-sum_neg (13q+r)^(-j)+sum_r u_r r^(-j)=0 mod 13^j using exact BigInt modular inverse. Verify recorded classifications. Raw W line counts checked, not decoded. No full original affine lattice search replay; compact underlying full local bytes not independently matched. Conditional on original exact search completeness and faithful compact encoding and prior necessary conditions. All budget-feasible witnesses cancel. No nontrivial budget-feasible witness. No clean independent decisive review or Result acceptance.

Aggregate (raw, over, common, nodes, leaves):
```json
{
  "5": {
    "files": 7,
    "shards": 132,
    "comparisons": 396,
    "counts": [
      698017320,
      0,
      450543168,
      1121319799,
      16392
    ],
    "diag": 16380,
    "non": 12,
    "nv": 0,
    "congruences": 72,
    "min": 3160
  },
  "6": {
    "files": 5,
    "shards": 132,
    "comparisons": 396,
    "counts": [
      527390864,
      0,
      381655402,
      827121142,
      12377
    ],
    "diag": 12376,
    "non": 1,
    "nv": 0,
    "congruences": 6,
    "min": 3967
  }
}
```

Per-certificate immutable inputs and executed summaries:
```json
[
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN5_ROWS0_0_20261126.json",
    "ref": "aee880830dee4eca5d99ac3d8fdd1b8fb137c3c4",
    "blob": "cd3a4e6f58250bdbc8a0370fe287026282e53f9f",
    "compact": false,
    "shards": 12,
    "comparisons": 36,
    "counts": [
      196560,
      0,
      0,
      350969,
      0
    ],
    "diag": 0,
    "non": 0,
    "nv": 0,
    "cong": 0,
    "min": null
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN5_ROWS1_3_20261126.json",
    "ref": "388a06ecc78b7a9192e95de8074b10407d3b5a92",
    "blob": "2bb007e4c6728ff19ed3ae64bb5582e3d8da3a63",
    "compact": false,
    "shards": 36,
    "comparisons": 108,
    "counts": [
      5995080,
      0,
      825552,
      10406709,
      0
    ],
    "diag": 0,
    "non": 0,
    "nv": 0,
    "cong": 0,
    "min": null
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN5_ROWS4_6_20261126.json",
    "ref": "a4797a9ff55a6bca2b7233da1bbba642e41945eb",
    "blob": "db1ab3d5a6f585f0869b7286a1df6b1ede29e73d",
    "compact": false,
    "shards": 36,
    "comparisons": 108,
    "counts": [
      49598640,
      0,
      17361864,
      83690517,
      4
    ],
    "diag": 0,
    "non": 4,
    "nv": 0,
    "cong": 24,
    "min": 3971
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN5_ROWS7_7_20261126.json",
    "ref": "7be6e5c359357b899e2d0cefb5ed291f3dca0e46",
    "blob": "6bf98606a89510ffe6eacb10115690e5f0671386",
    "compact": false,
    "shards": 12,
    "comparisons": 36,
    "counts": [
      71547840,
      0,
      40545792,
      117434606,
      1
    ],
    "diag": 0,
    "non": 1,
    "nv": 0,
    "cong": 6,
    "min": 5096
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN5_ROWS8_8_20261126.json",
    "ref": "fdebfe162bf875939a9ccc923d3de933d951b852",
    "blob": "352c0c5a513be1328615562a6f8ea78789e7cdde",
    "compact": false,
    "shards": 12,
    "comparisons": 36,
    "counts": [
      99655920,
      0,
      52767936,
      163583765,
      1
    ],
    "diag": 0,
    "non": 1,
    "nv": 0,
    "cong": 6,
    "min": 3160
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN5_ROW9_COMPACT_20261126.json",
    "ref": "262708ec7da44624fff6bf966984e61bf1acc585",
    "blob": "53b37d5bf2f74232fb934e4381fa87bb80b46c4c",
    "compact": true,
    "shards": 12,
    "comparisons": 36,
    "counts": [
      268304400,
      0,
      183344976,
      429328038,
      16386
    ],
    "diag": 16380,
    "non": 6,
    "nv": 0,
    "cong": 36,
    "min": 3705
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN5_ROWS10_10_20261126.json",
    "ref": "7b2b0d1a7c28ae02559822d6321e731e1b94fcca",
    "blob": "c1fabd05b67f1af649c66debbf45790ad52260b4",
    "compact": false,
    "shards": 12,
    "comparisons": 36,
    "counts": [
      202718880,
      0,
      155697048,
      316525195,
      0
    ],
    "diag": 0,
    "non": 0,
    "nv": 0,
    "cong": 0,
    "min": null
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN6_ROWS0_3_20261126.json",
    "ref": "db85aea770ed0da2a84bd4173b0c306ce1c713cc",
    "blob": "d89aa848800eab8a68cc4cd8797ddd7c34ada815",
    "compact": false,
    "shards": 48,
    "comparisons": 144,
    "counts": [
      4678128,
      0,
      628992,
      7953653,
      0
    ],
    "diag": 0,
    "non": 0,
    "nv": 0,
    "cong": 0,
    "min": null
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN6_ROWS4_6_20261126.json",
    "ref": "bd00bf3b74bb7a364c8100ef3f7324fc255868ad",
    "blob": "fb12fc382cc5dc54c781c3156c3973c1ed0b54ab",
    "compact": false,
    "shards": 36,
    "comparisons": 108,
    "counts": [
      37474528,
      0,
      14014728,
      61813098,
      0
    ],
    "diag": 0,
    "non": 0,
    "nv": 0,
    "cong": 0,
    "min": null
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN6_ROWS7_8_20261126.json",
    "ref": "fe9cac6974212c2d7eaf5d962904c0375e7d0ce7",
    "blob": "4e75210d0158faa0722e87619b905e89a278f742",
    "compact": false,
    "shards": 24,
    "comparisons": 72,
    "counts": [
      129353952,
      0,
      79083732,
      207393030,
      1
    ],
    "diag": 0,
    "non": 1,
    "nv": 0,
    "cong": 6,
    "min": 3967
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN6_ROWS9_9_20261126.json",
    "ref": "0f6a26115e3ebc1e159ba4e3856349de78707377",
    "blob": "2f558ae4bc797f842310063913e3f84e2c5912e8",
    "compact": false,
    "shards": 12,
    "comparisons": 36,
    "counts": [
      202718880,
      0,
      155697048,
      316525195,
      0
    ],
    "diag": 0,
    "non": 0,
    "nv": 0,
    "cong": 0,
    "min": null
  },
  {
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN6_ROW10_COMPACT_20261126.json",
    "ref": "ec2f63ddbadd2d68436dd5b71f0570d666553b6f",
    "blob": "3aebacbb9923dcd7d70a4824a26b103a4717b24f",
    "compact": true,
    "shards": 12,
    "comparisons": 36,
    "counts": [
      153165376,
      0,
      132230902,
      233436166,
      12376
    ],
    "diag": 12376,
    "non": 0,
    "nv": 0,
    "cong": 0,
    "min": null
  }
]
```

With previous length1–4 scope reports at e8c9f71356c8105bf3dfc878d8fb491777443efb, 707d3ad51ec71269c92591e10d1270465849ae14, f5db31a405e21ce2baa9ff50e125fb2345bfad7c, all 121 ordered partition classes of (6,6) are crosschecked under the stated limitations. Q12 six of seven split scopes checked; (3,9) 12 missing classes remain. Q13>=12 and Q13!=13 unchanged; global T6=2332 open.
