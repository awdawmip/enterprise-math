# T6 p13 Q12 split (3,9), length9 row2: independent exact affine exhaustion
2026-12-01; EM-DVR-DEBB5E, shared informed nonblind context; original author EM-DIRECT-D03BC9/RA-A468735D7C934B25C4B9614F. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca. Exact necessary model and kernel proof as row0 at 34b2f8a7b7c992a06b1b186519e22cb04caa7ab6:research_notes/driver/2026-12-01_t6_p13_q12_split39_len9_row0_independent_exact.md. Reused generalized exact GMP scan at 86d0376f672480520531ac52499de0fcabe270f0:research_notes/driver/2026-12-01_t6_p13_q12_split39_len9_row1_independent_exact.md. Positive q=(1,1,1), negative q=(1,1,1,1,1,1,1,1,1). Full original eligible domain including common vertical atoms, no lower-Q cancellation assumption. No H0 equality/maximal-prime restriction. Earlier combined tool call timed out without complete row output; no result was inferred from that call. New complete run partitioned by first negative label, disjoint 12 shards. Exact source change: in negative(int i), immediately before na.push_back(13*np[i]+r), insert if(i==0&&getenv("SHARD")&&r!=atoi(getenv("SHARD")))continue; compile as scan_shard; run SHARD=i ./scan_shard 1 1 1 -- 1 1 1 1 1 1 1 1 1 for each i=1..12. All 12 completed. Actual output below, R=shard, raw, over, common incl over, recursion nodes, relaxed leaves, valid leaves.
```
1 27511848 5434156 22232860 40683298 0 0
2 15927912 5044676 12645204 19996648 1 0
W A 20 20 24 B 15 15 16 16 16 17 17 23 23 u -68 -7 6 5 3 -6 -5 6 1 1 -3 -1 mass 2367 4529 norm 1883820
3 8848840 4258800 6877728 8424919 0 0
4 4684680 3172988 3548688 2770233 0 0
5 2342340 2013284 1718838 601416 0 0
6 1093092 1060696 770550 59734 0 0
7 468468 468104 313446 655 0 0
8 180180 180180 112374 0 0 0
9 60060 60060 33914 0 0 0
10 16380 16380 7954 0 0 0
11 3276 3276 1230 0 0 0
12 364 364 78 0 0 0
TOTAL 61137440 21712964 48262864 72536903 1 0
```
39,424,476 eligible pairs all searched, exact census agrees with prior count. Sole relaxed leaf verified by six modular assertions and exact norm, violates each actual side budget. Thus row2 excluded in necessary model. All length9 rows now complete; split39 82/90 detailed, remaining length5 rows0..7. Q12 6/7; T6=2332 OPEN. No formal Result acceptance, task completion, ownership changes or independent decisive review of own contribution.
