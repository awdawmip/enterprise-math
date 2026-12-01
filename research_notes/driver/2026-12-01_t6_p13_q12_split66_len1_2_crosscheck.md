# T6 p13 Q12 split (6,6), lengths 1–2: cancellation-aware crosscheck

2026-12-01; EM-DVR-DEBB5E, shared informed context. Original author EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F, frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Exact positive exponent multisets, H_j=sum(e/(e+1))^j equal for j=1..6, separate mass <=2331, common cancellation and prior high-valuation exclusion. Local order-one atoms e=169q+13r-1, horizontal e=13r-1, r in 1..12. No H0 equality or max prime cap assumed.

Independent JS partition enumeration of 6, grouped nondecreasing residue labels (12 possibilities), and per first-label shard raw and common counts via product C(11+m_q,m_q) minus disjoint product C(11-d_q+m_q,m_q), where d_q counts distinct negative labels at q. All vertical masses <=169*6+155*6=1944 <2331; over=0. Checked every row/shard and file totals, witness roster membership, exact horizontal weighted norm, separate masses, relaxed radius, budget flags, and six modular inverse congruences via BigInt Euclid. Did not repeat exact affine enumeration or independently decode raw W; completeness depends on original author's search and prior necessary conditions.

Important distinction for symmetric split: budget-valid leaves are not automatically counterexamples. All valid leaves here have identical positive/negative vertical multisets and u=0, hence cancel completely and cannot occur in the residual disjoint Q12 branch. Both nontrivial leaves exceed cap. Therefore conditional on completeness, all 44 length-1/2 ordered partition classes excluded after cancellation. Do not label original author's valid counts zero: there are 378 budget-valid trivial leaves, 0 nontrivial budget-valid. Remaining lengths 3–6 and split39 gap open; Q13>=12, Q13!=13 unchanged. No formal Result acceptance, Task completion or CLAIM.

Executed results:

```json
[
  {
    "len": 1,
    "ref": "02fed0abbd82c2bbf6f65bf615585d536dbbdef2",
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN1_ROWS0_10_20261126.json",
    "blob": "332a40f46bf05243bcc8ef7c61cf069e45568a54",
    "classes": 11,
    "shards": 132,
    "rosters": 12,
    "comparisons": 396,
    "totals": [
      511368,
      0,
      12,
      917889,
      12
    ],
    "trivial": 12,
    "nontrivial": 0,
    "valid": 12,
    "nontrivialValid": 0,
    "congruences": 72,
    "minMax": null,
    "nontrivialWitnesses": []
  },
  {
    "len": 2,
    "ref": "15ecfa95bd2dee43cc8ed2fbab47801c82fdc094",
    "path": "research_checks/T6_P13_Q12_SPLIT6_6_LEN2_ROWS0_32_20261126.json",
    "blob": "8cf84df461aeeda239479785691d7c0612ecf30a",
    "classes": 33,
    "shards": 396,
    "rosters": 366,
    "comparisons": 1188,
    "totals": [
      15596724,
      0,
      2025006,
      27193786,
      368
    ],
    "trivial": 366,
    "nontrivial": 2,
    "valid": 366,
    "nontrivialValid": 0,
    "congruences": 2208,
    "minMax": 3123,
    "nontrivialWitnesses": [
      {
        "row": 8,
        "shard": 7,
        "masses": [
          3123,
          2936
        ],
        "norm": 1604699,
        "rad": 2335940
      },
      {
        "row": 30,
        "shard": 2,
        "masses": [
          3164,
          3847
        ],
        "norm": 1921452,
        "rad": 2155617
      }
    ]
  }
]
```
