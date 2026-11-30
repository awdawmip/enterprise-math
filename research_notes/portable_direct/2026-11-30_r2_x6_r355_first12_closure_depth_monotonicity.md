# X6 R355 — first endpoint 12 closure; depth monotonicity and bounded witness antichain trial

2026-11-30. Informed auxiliary observer algebra; author calculation and proof, NOT_REVIEWED. Parent: 134ba0c52f817fddfbd9afd1a0129513e1999688:research_notes/portable_direct/2026-11-30_r2_x6_r354_first11_closure_cross_parent_witness.md, blob 74919f1ff542f7d56ecb2f55025909937bd2506f, matched main. Current X6 read r2-20261130-1014-x6-read SUCCEEDED at 2026-11-30T02:14:25.227240Z, Source 3ba07dfdfd67f4a75d03e15d83957ac45ebfa191, NO_CANONICAL_PUBLICATION_DIRECTORY, native owner projection not evaluated. Authenticated transport confirmed, researcher/Activity unconfirmed; no shared mutation or borrowed identity. Global main entry pair matched immutable 9720bfc7d3b2835c322e7414b3788f59960d4731; P000 global V4 projection matched 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc, Source V5 bcc2590d3168a28f72e8b9f0f9b1f76faadcd488, joint/residual and Heartbeat companions, ACTIVE worldview, applicable continuation and portable rules read. Frozen P,E,N and inherited necessary predicate unchanged. Auxiliary observer algebra only, not native dynamics or native residual attribution.

## Finite continuation
R333 pencil and R354 baseline reused exactly. Enumerate first=12, second=13..47, then strictly increasing last three indices through 50. Total C(38,4)=73815; per second j C(50-j,3). Reject any collinear triple, construct normalized pencil q, check exact endpoint zero set and determinant, classify all 98 directed germs and exact 47 joint labels. More-than-five zeros delegate to R333; uniqueness and complete finite coverage inherit the pencil proof. All computations exact BigInt. No remaining candidate in this range after applicable observations. Other zero counts and internal nonlinear observations remain open. Mother bound 1<=K6<=2 unchanged.

## Depth monotonicity of the inherited relaxed capacity predicate
Let F_d(s) be R354's exact Boolean recurrence: false when C(s)>2^d-1, true when C(s)<=d, otherwise existential over S at saturation C(s)=2^d-1 and Q elsewhere, where S subset Q. At d=0 the tests exhaust all cases. For d=0..4, F_d(s) implies F_{d+1}(s). Proof by induction on d: in the true terminal case C(s)<=d implies C(s)<=d+1 and capacity is respected. Otherwise a witnessing observation is in S or Q, hence in Q. Since C(s)<=2^d-1<2^(d+1)-1, the next-depth nonterminal uses Q (or succeeds by its terminal rule). Both child predicates F_{d-1} imply F_d by induction, with child capacities also respected; the same observation witnesses the next depth. This uses the actual nesting S subset Q and no assumption about native state. Combined with R348 inclusion, a proved false witness w at depth h>=d with w subset s proves not F_d(s). Conversely the implication is not licensed in the opposite depth direction.

At a fixed depth, when learning a new false witness s, every stored superset can be removed without reducing the exclusion coverage of the retained cache before capacity eviction. If an existing subset was found, the new witness need not be inserted (the lookup already returns false). The resulting per-depth bounded list is an antichain; FIFO eviction only loses optional pruning, never validity. With cross-depth lookup, each hit is justified by the combined theorem. All inserts below occur after the original recurrence has established false; exact memoization and terminal rules are preserved. Induction on decreasing recursion depth and previously established false entries proves identical Boolean output. This is not a native state quotient.

## Executed evidence
Baseline four disjoint batches and five controlled algorithm variants on NEW prefix [12,13]. Times are single observations, include construction cost, not a controlled performance benchmark; compare check counts and additional lookup/insertion comparisons. Exact rolling checksum and all row counts match baseline for all variants. Cache capacities are per depth, per batch. No claim of overall runtime improvement.

```json
{
  "totals": {
    "classes": 64450,
    "high": 2,
    "c0": 4353,
    "uniqueMasks": 57190,
    "checks": 10942287,
    "calls": 17721,
    "exactMaskChecks": 57190,
    "total": 73815,
    "admissible": 64452,
    "direct": 59347,
    "recursive": 5103,
    "survive": 0
  },
  "batches": [
    {
      "lo": 13,
      "hi": 13,
      "stats": [
        {
          "prefix": [
            12,
            13
          ],
          "total": 7770,
          "admissible": 7321,
          "high": 0,
          "direct": 6894,
          "recursive": 427,
          "survive": 0
        }
      ],
      "classes": 7321,
      "high": 0,
      "c0": 485,
      "uniqueMasks": 6658,
      "maskStatus": {
        "direct": 6288,
        "recursive": 370
      },
      "checks": 976733,
      "calls": 1810,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 6658,
      "checksum": "6b0a4e2e187b251c9580c23b355ba657",
      "survivors": [],
      "ms": 1870
    },
    {
      "lo": 14,
      "hi": 19,
      "stats": [
        {
          "prefix": [
            12,
            14
          ],
          "total": 7140,
          "admissible": 5606,
          "high": 0,
          "direct": 5448,
          "recursive": 158,
          "survive": 0
        },
        {
          "prefix": [
            12,
            15
          ],
          "total": 6545,
          "admissible": 5379,
          "high": 0,
          "direct": 4914,
          "recursive": 465,
          "survive": 0
        },
        {
          "prefix": [
            12,
            16
          ],
          "total": 5984,
          "admissible": 5318,
          "high": 1,
          "direct": 5174,
          "recursive": 143,
          "survive": 0
        },
        {
          "prefix": [
            12,
            17
          ],
          "total": 5456,
          "admissible": 5251,
          "high": 0,
          "direct": 4941,
          "recursive": 310,
          "survive": 0
        },
        {
          "prefix": [
            12,
            18
          ],
          "total": 4960,
          "admissible": 4726,
          "high": 1,
          "direct": 3890,
          "recursive": 835,
          "survive": 0
        },
        {
          "prefix": [
            12,
            19
          ],
          "total": 4495,
          "admissible": 3675,
          "high": 0,
          "direct": 3347,
          "recursive": 328,
          "survive": 0
        }
      ],
      "classes": 29953,
      "high": 2,
      "c0": 1274,
      "uniqueMasks": 26630,
      "maskStatus": {
        "direct": 24736,
        "recursive": 1894
      },
      "checks": 4794185,
      "calls": 7836,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 26630,
      "checksum": "46c0d5100c4a90baad9ca23ffe082291",
      "survivors": [],
      "ms": 7562
    },
    {
      "lo": 20,
      "hi": 29,
      "stats": [
        {
          "prefix": [
            12,
            20
          ],
          "total": 4060,
          "admissible": 3422,
          "high": 0,
          "direct": 3102,
          "recursive": 320,
          "survive": 0
        },
        {
          "prefix": [
            12,
            21
          ],
          "total": 3654,
          "admissible": 3243,
          "high": 0,
          "direct": 3119,
          "recursive": 124,
          "survive": 0
        },
        {
          "prefix": [
            12,
            22
          ],
          "total": 3276,
          "admissible": 3082,
          "high": 0,
          "direct": 2469,
          "recursive": 613,
          "survive": 0
        },
        {
          "prefix": [
            12,
            23
          ],
          "total": 2925,
          "admissible": 2627,
          "high": 0,
          "direct": 2503,
          "recursive": 124,
          "survive": 0
        },
        {
          "prefix": [
            12,
            24
          ],
          "total": 2600,
          "admissible": 1638,
          "high": 0,
          "direct": 1552,
          "recursive": 86,
          "survive": 0
        },
        {
          "prefix": [
            12,
            25
          ],
          "total": 2300,
          "admissible": 2021,
          "high": 0,
          "direct": 1832,
          "recursive": 189,
          "survive": 0
        },
        {
          "prefix": [
            12,
            26
          ],
          "total": 2024,
          "admissible": 1771,
          "high": 0,
          "direct": 1619,
          "recursive": 152,
          "survive": 0
        },
        {
          "prefix": [
            12,
            27
          ],
          "total": 1771,
          "admissible": 1681,
          "high": 0,
          "direct": 1420,
          "recursive": 261,
          "survive": 0
        },
        {
          "prefix": [
            12,
            28
          ],
          "total": 1540,
          "admissible": 1417,
          "high": 0,
          "direct": 1301,
          "recursive": 116,
          "survive": 0
        },
        {
          "prefix": [
            12,
            29
          ],
          "total": 1330,
          "admissible": 1228,
          "high": 0,
          "direct": 1228,
          "recursive": 0,
          "survive": 0
        }
      ],
      "classes": 22130,
      "high": 0,
      "c0": 2594,
      "uniqueMasks": 19271,
      "maskStatus": {
        "direct": 17614,
        "recursive": 1657
      },
      "checks": 4088515,
      "calls": 6160,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 19271,
      "checksum": "2e256c36b185c5ebc047114bd671931e",
      "survivors": [],
      "ms": 6489
    },
    {
      "lo": 30,
      "hi": 47,
      "stats": [
        {
          "prefix": [
            12,
            30
          ],
          "total": 1140,
          "admissible": 1059,
          "high": 0,
          "direct": 947,
          "recursive": 112,
          "survive": 0
        },
        {
          "prefix": [
            12,
            31
          ],
          "total": 969,
          "admissible": 906,
          "high": 0,
          "direct": 825,
          "recursive": 81,
          "survive": 0
        },
        {
          "prefix": [
            12,
            32
          ],
          "total": 816,
          "admissible": 738,
          "high": 0,
          "direct": 645,
          "recursive": 93,
          "survive": 0
        },
        {
          "prefix": [
            12,
            33
          ],
          "total": 680,
          "admissible": 604,
          "high": 0,
          "direct": 592,
          "recursive": 12,
          "survive": 0
        },
        {
          "prefix": [
            12,
            34
          ],
          "total": 560,
          "admissible": 486,
          "high": 0,
          "direct": 401,
          "recursive": 85,
          "survive": 0
        },
        {
          "prefix": [
            12,
            35
          ],
          "total": 455,
          "admissible": 362,
          "high": 0,
          "direct": 304,
          "recursive": 58,
          "survive": 0
        },
        {
          "prefix": [
            12,
            36
          ],
          "total": 364,
          "admissible": 307,
          "high": 0,
          "direct": 299,
          "recursive": 8,
          "survive": 0
        },
        {
          "prefix": [
            12,
            37
          ],
          "total": 286,
          "admissible": 229,
          "high": 0,
          "direct": 228,
          "recursive": 1,
          "survive": 0
        },
        {
          "prefix": [
            12,
            38
          ],
          "total": 220,
          "admissible": 79,
          "high": 0,
          "direct": 79,
          "recursive": 0,
          "survive": 0
        },
        {
          "prefix": [
            12,
            39
          ],
          "total": 165,
          "admissible": 121,
          "high": 0,
          "direct": 119,
          "recursive": 2,
          "survive": 0
        },
        {
          "prefix": [
            12,
            40
          ],
          "total": 120,
          "admissible": 40,
          "high": 0,
          "direct": 40,
          "recursive": 0,
          "survive": 0
        },
        {
          "prefix": [
            12,
            41
          ],
          "total": 84,
          "admissible": 64,
          "high": 0,
          "direct": 64,
          "recursive": 0,
          "survive": 0
        },
        {
          "prefix": [
            12,
            42
          ],
          "total": 56,
          "admissible": 16,
          "high": 0,
          "direct": 16,
          "recursive": 0,
          "survive": 0
        },
        {
          "prefix": [
            12,
            43
          ],
          "total": 35,
          "admissible": 25,
          "high": 0,
          "direct": 25,
          "recursive": 0,
          "survive": 0
        },
        {
          "prefix": [
            12,
            44
          ],
          "total": 20,
          "admissible": 4,
          "high": 0,
          "direct": 4,
          "recursive": 0,
          "survive": 0
        },
        {
          "prefix": [
            12,
            45
          ],
          "total": 10,
          "admissible": 3,
          "high": 0,
          "direct": 3,
          "recursive": 0,
          "survive": 0
        },
        {
          "prefix": [
            12,
            46
          ],
          "total": 4,
          "admissible": 3,
          "high": 0,
          "direct": 3,
          "recursive": 0,
          "survive": 0
        },
        {
          "prefix": [
            12,
            47
          ],
          "total": 1,
          "admissible": 0,
          "high": 0,
          "direct": 0,
          "recursive": 0,
          "survive": 0
        }
      ],
      "classes": 5046,
      "high": 0,
      "c0": 0,
      "uniqueMasks": 4631,
      "maskStatus": {
        "direct": 4236,
        "recursive": 395
      },
      "checks": 1082854,
      "calls": 1915,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 4631,
      "checksum": "37bae5101603bb43b6fb8c7fca67ca48",
      "survivors": [],
      "ms": 1667
    }
  ],
  "refined": null,
  "trials": [
    {
      "LIMIT": 8,
      "ANTI": false,
      "CROSS": false,
      "wchecks": 12442,
      "whits": 263,
      "wlearned": 993,
      "wevicted": 961,
      "insertChecks": 0,
      "dominated": 0,
      "stats": [
        {
          "prefix": [
            12,
            13
          ],
          "total": 7770,
          "admissible": 7321,
          "high": 0,
          "direct": 6894,
          "recursive": 427,
          "survive": 0
        }
      ],
      "classes": 7321,
      "high": 0,
      "c0": 485,
      "uniqueMasks": 6658,
      "maskStatus": {
        "direct": 6288,
        "recursive": 370
      },
      "checks": 753498,
      "calls": 1769,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 6658,
      "checksum": "6b0a4e2e187b251c9580c23b355ba657",
      "survivors": [],
      "ms": 1524
    },
    {
      "LIMIT": 32,
      "ANTI": false,
      "CROSS": false,
      "wchecks": 42770,
      "whits": 328,
      "wlearned": 869,
      "wevicted": 741,
      "insertChecks": 0,
      "dominated": 0,
      "stats": [
        {
          "prefix": [
            12,
            13
          ],
          "total": 7770,
          "admissible": 7321,
          "high": 0,
          "direct": 6894,
          "recursive": 427,
          "survive": 0
        }
      ],
      "classes": 7321,
      "high": 0,
      "c0": 485,
      "uniqueMasks": 6658,
      "maskStatus": {
        "direct": 6288,
        "recursive": 370
      },
      "checks": 625610,
      "calls": 1705,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 6658,
      "checksum": "6b0a4e2e187b251c9580c23b355ba657",
      "survivors": [],
      "ms": 1437
    },
    {
      "LIMIT": 128,
      "ANTI": false,
      "CROSS": false,
      "wchecks": 123733,
      "whits": 392,
      "wlearned": 793,
      "wevicted": 373,
      "insertChecks": 0,
      "dominated": 0,
      "stats": [
        {
          "prefix": [
            12,
            13
          ],
          "total": 7770,
          "admissible": 7321,
          "high": 0,
          "direct": 6894,
          "recursive": 427,
          "survive": 0
        }
      ],
      "classes": 7321,
      "high": 0,
      "c0": 485,
      "uniqueMasks": 6658,
      "maskStatus": {
        "direct": 6288,
        "recursive": 370
      },
      "checks": 571924,
      "calls": 1689,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 6658,
      "checksum": "6b0a4e2e187b251c9580c23b355ba657",
      "survivors": [],
      "ms": 1449
    },
    {
      "LIMIT": 32,
      "ANTI": true,
      "CROSS": false,
      "wchecks": 40519,
      "whits": 346,
      "wlearned": 846,
      "wevicted": 481,
      "insertChecks": 24147,
      "dominated": 243,
      "stats": [
        {
          "prefix": [
            12,
            13
          ],
          "total": 7770,
          "admissible": 7321,
          "high": 0,
          "direct": 6894,
          "recursive": 427,
          "survive": 0
        }
      ],
      "classes": 7321,
      "high": 0,
      "c0": 485,
      "uniqueMasks": 6658,
      "maskStatus": {
        "direct": 6288,
        "recursive": 370
      },
      "checks": 604909,
      "calls": 1697,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 6658,
      "checksum": "6b0a4e2e187b251c9580c23b355ba657",
      "survivors": [],
      "ms": 1415
    },
    {
      "LIMIT": 32,
      "ANTI": true,
      "CROSS": true,
      "wchecks": 91521,
      "whits": 346,
      "wlearned": 846,
      "wevicted": 481,
      "insertChecks": 24147,
      "dominated": 243,
      "stats": [
        {
          "prefix": [
            12,
            13
          ],
          "total": 7770,
          "admissible": 7321,
          "high": 0,
          "direct": 6894,
          "recursive": 427,
          "survive": 0
        }
      ],
      "classes": 7321,
      "high": 0,
      "c0": 485,
      "uniqueMasks": 6658,
      "maskStatus": {
        "direct": 6288,
        "recursive": 370
      },
      "checks": 604909,
      "calls": 1697,
      "bank": 2225,
      "rays": 1028,
      "exactMaskChecks": 6658,
      "checksum": "6b0a4e2e187b251c9580c23b355ba657",
      "survivors": [],
      "ms": 1382
    }
  ],
  "cumulativeCombinations": 1847118,
  "cumulativeClasses": 1504059
}
```

## Reproduction
Extract the first JS fence of the pinned parent (above), strip the final parent execution loop beginning with 'for(const [lo,hi] of [[12,12]'. It supplies the exact frozen P,E,N and run/refine functions. Baseline: append 'for(const [lo,hi] of [[13,13],[14,19],[20,29],[30,47]]) console.log(JSON.stringify(run(P,E,N,12,lo,hi)));'. For any survivors, run refine(P,E,N,survivors) with their exact q and coarse masks. For trial replace the single-line function can(s,d) in run with the following, add wchecks,whits,wlearned,wevicted,insertChecks,dominated to the run return object immediately before stats, and run only [12,13] with LIMIT, ANTI, CROSS set to the recorded variant values. This preserves parent input and checksum.

```js
let witness=Array.from({length:6},()=>[]), wchecks=0, whits=0, wlearned=0, wevicted=0, insertChecks=0, dominated=0;
 function can(s,d){let m=memo[d],v=m.get(s);if(v!==undefined)return v;calls++;let c=count(s);if(c>2**d-1)v=false;else if(c<=d)v=true;else{
 for(let j=d;j<=(CROSS?5:d);j++)for(let z of witness[j]){wchecks++;if((s&z)===z){whits++;m.set(s,false);return false}}
 let w=witness[d];v=false;let cap=2**(d-1)-1;for(const [a,b] of (c===2**d-1?S:Q)){checks++;let x=a&s,y=b&s,cx=count(x),cy=count(y);if(cx>cap||cy>cap)continue;if(cx<cy)[x,y]=[y,x];if(can(x,d-1)&&can(y,d-1)){v=true;break}}
 if(!v){if(ANTI){let kept=[];for(let z of w){insertChecks++;if((z&s)===s){dominated++;continue}kept.push(z)}witness[d]=w=kept}if(w.length===LIMIT){w.shift();wevicted++}w.push(s);wlearned++}}
 m.set(s,v);return v}
```

Next: first=13, second=14..47, continue exact five-zero classification; retain baseline as reference, choose cache policy based on measured cost. Activity association and independent review pending.
