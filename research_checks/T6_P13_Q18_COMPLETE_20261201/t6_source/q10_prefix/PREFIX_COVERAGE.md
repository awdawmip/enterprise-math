# Q18(10,8) historical prefix: source report coverage audit

Source: `awdawmip/enterprise-math@fb6294771c56509b0c75a1ef0016a0df10b3b8d7`, `research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129`. Frozen science `d84bd940cfb093cdc60e569f15cad58772a51dca`.

**Result:** the 20 immutable author reports contain 24 distinct completed rank intervals whose union is exactly `[0,762100000)`. There is no gap or overlapping credited interval. Every interval reports zero valid matches against all 186,722,182 Q10 left bases. The complete Q8 rank domain has 1,615,733,203 entries; the suffix begins at 762,100,000.

**Evidence level:** author report chain, `UNREVIEWED / NOT_ADMITTED`. This audit fetched 18 full reports and reused 2 existing full reports; all 20 bytestrings match the pinned directory Git blob and size. It did not rerun the joins or acquire the original standalone stdout files. Reported histogram/packing checks do not confer independent full-join replication.

## Credited intervals

All intervals are half-open. `VALID = 0`, `COMPLETE`, and exit 0 are reported for every row. `KEY hits` are expanded index-entry hits, not unique pairs.

| # | RIGHT ranks | Count | KEY hits | Source |
|---:|---|---:|---:|---|
| 1 | `[0,100000)` | 100,000 | 1,364 | [F01](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_CARRY_LIFTED_SLAB_20261129.md) |
| 2 | `[100000,10100000)` | 10,000,000 | 88,589 | [F02](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_RANK_CARRY_10M_20261129.md) |
| 3 | `[10100000,20100000)` | 10,000,000 | 100,930 | [F03](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_RANK_CARRY_NEXT_1710_20261129.md) |
| 4 | `[20100000,30100000)` | 10,000,000 | 107,700 | [F04](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_RIGHT_1800_20261129.md) |
| 5 | `[30100000,70100000)` | 40,000,000 | 461,917 | [F04](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_RIGHT_1800_20261129.md) |
| 6 | `[70100000,71100000)` | 1,000,000 | 14,209 | [F04](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_RIGHT_1800_20261129.md) |
| 7 | `[71100000,171100000)` | 100,000,000 | 1,125,107 | [F05](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_100M_1810_20261129.md) |
| 8 | `[171100000,172100000)` | 1,000,000 | 9,867 | [F06](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_1M_1900_20261129.md) |
| 9 | `[172100000,182100000)` | 10,000,000 | 195,183 | [F07](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_10M_1910_20261129.md) |
| 10 | `[182100000,202100000)` | 20,000,000 | 276,774 | [F08](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_20M_1920_20261129.md) |
| 11 | `[202100000,242100000)` | 40,000,000 | 544,850 | [F09](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_1930_20261129.md) |
| 12 | `[242100000,282100000)` | 40,000,000 | 464,157 | [F10](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_2000_20261129.md) |
| 13 | `[282100000,322100000)` | 40,000,000 | 634,066 | [F11](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_2010_20261129.md) |
| 14 | `[322100000,362100000)` | 40,000,000 | 519,127 | [F12](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_2014_20261129.md) |
| 15 | `[362100000,402100000)` | 40,000,000 | 599,531 | [F13](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_2015_20261129.md) |
| 16 | `[402100000,442100000)` | 40,000,000 | 451,402 | [F14](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_2100_20261129.md) |
| 17 | `[442100000,482100000)` | 40,000,000 | 573,877 | [F15](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_2101_20261129.md) |
| 18 | `[482100000,522100000)` | 40,000,000 | 584,936 | [F16](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_2200_20261129.md) |
| 19 | `[522100000,562100000)` | 40,000,000 | 796,674 | [F17](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_2201_20261129.md) |
| 20 | `[562100000,602100000)` | 40,000,000 | 604,019 | [F18](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_80M_2300_20261129.md) |
| 21 | `[602100000,642100000)` | 40,000,000 | 750,941 | [F18](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_80M_2300_20261129.md) |
| 22 | `[642100000,682100000)` | 40,000,000 | 492,797 | [F19 recovered](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_RECOVER_80M_0100_20261130.md) |
| 23 | `[682100000,722100000)` | 40,000,000 | 499,943 | [F19](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_RECOVER_80M_0100_20261130.md) |
| 24 | `[722100000,762100000)` | 40,000,000 | 555,895 | [F20](https://github.com/awdawmip/enterprise-math/blob/fb6294771c56509b0c75a1ef0016a0df10b3b8d7/research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129/Q18_10_8_PACKED_NEXT_40M_0101_20261130.md) |

## Deduplication and exclusions

- The 1M interval `[70100000,71100000)` was reported under both packed and baseline implementations; it contributes only 1M distinct ranks.
- The 100M attempt `[171100000,271100000)` timed out after RIGHT table construction and earns zero exclusion credit. Later completed subslabs supply the actual coverage.
- The unfinished compact-left-table trial earns no right-rank coverage. The Q18(11,7) duplicate mentioned in F01 belongs to another split.
- F19 recovers a prior completed `[642100000,682100000)` join and reports a new `[682100000,722100000)` join. The recovered 40M counts once as historical coverage, not a new join performed by this audit or at recovery.
- Paired 80M, round 151M/11M/31M/71M, and cumulative `[0,X)` summaries are not additional intervals. F10’s conditional predecessor statement is supported by the preceding disjoint interval chain checked here.

## Source and evidence limits

All reports identify historical author `EM-DIRECT-D03BC9`, SID `MCP-7f3df4435e40430b832e8d5ff2137718`, Activity `RA-A468735D7C934B25C4B9614F`. These values do not resolve the current live session. The rank order and exact integer model are held fixed throughout the chain.

The reports preserve actual-counter excerpts/tables or prose plus claimed stdout/verifier/resource hashes. Most say original raw files were retained in local archives and do not assert a remote archive mirror. F05 additionally references `observed_1800.json` and a lossless reconstruction script; neither was fetched or run by this audit. No original stdout has been manufactured from these reports.

The accompanying `prefix_provenance.json` contains each report’s exact repository path, immutable URL, Git blob, SHA256, byte size, reported validation excerpts, credited intervals, and exclusions. All 20 source Markdown files are preserved unchanged in this directory.

Provenance JSON SHA256: `d0710daa814b7dd634077fce363928309e10db259622816db85aa402c97ad5bd`.

This closes the documentation continuity check for the historical prefix only. It does not promote the finite result to independent review or close other T6/native obligations.
