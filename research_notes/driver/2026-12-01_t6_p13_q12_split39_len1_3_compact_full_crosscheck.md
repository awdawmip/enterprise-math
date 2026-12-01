# T6 p13 Q12 split (3,9), lengths 1–3: complete compact-certificate scope crosscheck

2026-12-01; Driver EM-DVR-DEBB5E; shared informed context. Author EM-DIRECT-D03BC9 / RA-A468735D7C934B25C4B9614F; frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Source b93a866a620d3473582ab58ab8889110241fdfba:research_checks/T6_P13_Q12_SPLIT3_9_LEN1_3_SHARDED_AUTHOR_EXACT_CERT_20261125.json, actual blob 88dca4c100c4198d43281403cc1c147ca8c02850. H_j=sum(e/(e+1))^j equal j=1..6, separate mass cap2331, earlier valuation/lower-Q exclusions and common cancellation; vertical e=169q+13r-1, horizontal e=13r-1. No H0 equality or maximal prime restriction.

Prior report 1f3d2d04768bbf9b00891a68c8814302906d2965 checked only aggregate counts of this compressed certificate. This run fetched the immutable wrapper, decoded base64 and DEFLATE with a separate JS implementation, verified gzip CRC32 847996565 and length 11740. Did not independently calculate wrapper payload SHA256 or rerun original exact affine GS search. Enumerated all nondecreasing integer partitions of 9 of length <=3 and all partitions of 3; compared exact 36 ordered class keys. Enumerated label rosters 1..12 nondecreasing within equal-q groups, all pairs, assigned shards by first negative label; explicitly counted over-cap vertical masses and pairs containing any common atom. Verified every shard's first three counters (1296 comparisons), leaf counts per row, and full aggregate. For each witness recomputed roster membership, actual side masses, weighted square norm sum((13r-1)u_r)^2, relaxed radius (2331-V_A)^2+(2331-V_B)^2, and all six congruences using BigInt extended Euclidean inverses: sum_pos (13q+r)^(-j)-sum_neg(13q+r)^(-j)+sum_r u_r r^(-j) = 0 mod 13^j. 18 exact residues zero. All witnesses violate at least one cap. Conditional on original complete exact search, faithful compact encoding and prior necessary conditions; not a clean independent decisive review or acceptance.

Aggregate (raw, over, common, original nodes, leaves): [4650880,0,621000,9026729,3]. No valid nontrivial witness. Rows and explicit witness readback/recomputed values:

```json
{
  "rows": [
    {
      "P": [
        3
      ],
      "N": [
        9
      ],
      "totals": [
        144,
        0,
        0,
        303,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        9
      ],
      "totals": [
        1728,
        0,
        0,
        3471,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        9
      ],
      "totals": [
        4368,
        0,
        0,
        8528,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        1,
        8
      ],
      "totals": [
        1728,
        0,
        0,
        3605,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        1,
        8
      ],
      "totals": [
        20736,
        0,
        1728,
        41707,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        1,
        8
      ],
      "totals": [
        52416,
        0,
        11232,
        101776,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        2,
        7
      ],
      "totals": [
        1728,
        0,
        0,
        3616,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        2,
        7
      ],
      "totals": [
        20736,
        0,
        1728,
        41576,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        2,
        7
      ],
      "totals": [
        52416,
        0,
        0,
        102319,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        3,
        6
      ],
      "totals": [
        1728,
        0,
        144,
        3629,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        3,
        6
      ],
      "totals": [
        20736,
        0,
        0,
        41852,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        3,
        6
      ],
      "totals": [
        52416,
        0,
        0,
        101928,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        4,
        5
      ],
      "totals": [
        1728,
        0,
        0,
        3595,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        4,
        5
      ],
      "totals": [
        20736,
        0,
        0,
        41778,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        4,
        5
      ],
      "totals": [
        52416,
        0,
        0,
        101639,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        1,
        1,
        7
      ],
      "totals": [
        11232,
        0,
        0,
        23334,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        1,
        1,
        7
      ],
      "totals": [
        134784,
        0,
        20736,
        267306,
        1
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        1,
        1,
        7
      ],
      "totals": [
        340704,
        0,
        125280,
        652666,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        1,
        2,
        6
      ],
      "totals": [
        20736,
        0,
        0,
        43063,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        1,
        2,
        6
      ],
      "totals": [
        248832,
        0,
        39744,
        493678,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        1,
        2,
        6
      ],
      "totals": [
        628992,
        0,
        134784,
        1204390,
        1
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        1,
        3,
        5
      ],
      "totals": [
        20736,
        0,
        1728,
        43112,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        1,
        3,
        5
      ],
      "totals": [
        248832,
        0,
        20736,
        494851,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        1,
        3,
        5
      ],
      "totals": [
        628992,
        0,
        134784,
        1204694,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        1,
        4,
        4
      ],
      "totals": [
        11232,
        0,
        0,
        23227,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        1,
        4,
        4
      ],
      "totals": [
        134784,
        0,
        11232,
        268487,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        1,
        4,
        4
      ],
      "totals": [
        340704,
        0,
        73008,
        652674,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        2,
        2,
        5
      ],
      "totals": [
        11232,
        0,
        0,
        23294,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        2,
        2,
        5
      ],
      "totals": [
        134784,
        0,
        20736,
        266178,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        2,
        2,
        5
      ],
      "totals": [
        340704,
        0,
        0,
        652355,
        0
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        2,
        3,
        4
      ],
      "totals": [
        20736,
        0,
        1728,
        43003,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        2,
        3,
        4
      ],
      "totals": [
        248832,
        0,
        20736,
        496302,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        2,
        3,
        4
      ],
      "totals": [
        628992,
        0,
        0,
        1205446,
        1
      ]
    },
    {
      "P": [
        3
      ],
      "N": [
        3,
        3,
        3
      ],
      "totals": [
        4368,
        0,
        936,
        8987,
        0
      ]
    },
    {
      "P": [
        1,
        2
      ],
      "N": [
        3,
        3,
        3
      ],
      "totals": [
        52416,
        0,
        0,
        104476,
        0
      ]
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        3,
        3,
        3
      ],
      "totals": [
        132496,
        0,
        0,
        253884,
        0
      ]
    }
  ],
  "witnesses": [
    {
      "P": [
        1,
        2
      ],
      "N": [
        1,
        1,
        7
      ],
      "a": [
        11,
        4
      ],
      "b": [
        2,
        10,
        3
      ],
      "u": [
        8,
        -5,
        -9,
        9,
        -8,
        14,
        3,
        2,
        -6,
        6,
        0,
        -1
      ],
      "m": [
        3583,
        3543
      ],
      "norm": 2999567,
      "radius": 3042085
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        1,
        2,
        6
      ],
      "a": [
        7,
        10,
        10
      ],
      "b": [
        2,
        3,
        5
      ],
      "u": [
        28,
        5,
        6,
        -7,
        9,
        -9,
        0,
        5,
        -8,
        -1,
        0,
        3
      ],
      "m": [
        3100,
        3755
      ],
      "norm": 2479254,
      "radius": 2645065
    },
    {
      "P": [
        1,
        1,
        1
      ],
      "N": [
        2,
        3,
        4
      ],
      "a": [
        1,
        6,
        9
      ],
      "b": [
        7,
        9,
        4
      ],
      "u": [
        15,
        5,
        0,
        -13,
        6,
        -1,
        -3,
        5,
        0,
        9,
        3,
        4
      ],
      "m": [
        4123,
        2788
      ],
      "norm": 2892901,
      "radius": 2926970
    }
  ]
}
```

Split39 now has 78/90 classes with detailed scope crosschecks; missing length5 rows0–8 and length9 rows0–2 remain, not excluded. Q12 full splits 6/7; Q13>=12 and Q13!=13 unchanged; global T6=2332 OPEN. No new Result acceptance, Task completion, promotion or owner change.
