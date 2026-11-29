# T6 p=13 v=1 Q21: exact cross fiber joins

Author exact auxiliary computation, UNREVIEWED / NOT_ADMITTED. Frozen science d84bd940cfb093cdc60e569f15cad58772a51dca, cap2331. Consume exact fiber theorem Q23_THREE_ATOM_FIBER.md @4f9e1b1323c4a959667d97ea8cc522622437b27e and Q22_THREE_ATOM_FIBER.md @5c7b572f15282cefc1b776b38b7769ea4b1deac3. No re-proof of completed theorem. Total Q21 and both side orders <=13 imply exactly (11,10),(12,9),(13,8) up to exchange. Retain base identity, quotient key, raw upper residues and mass budget; unique centered difference of three peeled zero-order atoms and two minimal filler cost checks give the exact join predicate. All three cross joins use the same disjoint recursion and exact integer observer as Q23.

Actual g++ Debian 14.2.0-19 -O3 -pthread, four worker threads:
- (11,10): 24,739,092 vs 186,722,182 base rosters; 50,218,526 vs 346,979,387 recursion visits; 1,364,402,306 exact quotient pairs, zero budget hits, zero full matches; 22.41 s wall, 610,556 KiB max RSS, exit 0.
- (12,9): 1,179,995 vs 701,567,521 bases; 2,642,363 vs 1,210,518,334 visits; 109,193,252 quotient pairs, zero budget hits/full matches; 10.55 s wall, 53,308 KiB max RSS, exit 0.
- (13,8): 8,053 vs 1,615,733,203 bases; 20,766 vs 2,625,071,189 visits; 3,669,482 quotient pairs, zero budget hits/full matches; 18.51 s wall, 25,844 KiB max RSS, exit 0.
Independent DP and exact three-filler convolution matched every mass coefficient for all six side orders. Q8 has 827 nonzero base mass coefficients, 902 full coefficients and 179,489,834,036 full rosters. These are exact fiber coverage counts, not explicit enumeration of every full roster. This unit used one actual execution per split plus independent DP; no second full rerun claimed. Source code based on tested Q22 route. No native benchmark claim.

Immutable evidence readbacks match local Git blobs:
- q21_fiber.cpp @c44300e6415dc542453b04d002a73ef2ad918472 SHA256 bfa0526e321fdc275a63da9247170796ed725d0c1b5f7f71e675765a39c1e1a5
- verify_q21.py @02849a25d2a9e77eae1d13c4c24f74f0d7bc2466 SHA256 e589c8eed3664134b57447638b9db557f60cd7cc3f931d873a9685bf06db0975
- q21_11.txt @27108ef0042e5cc6928d927ea137fc21b4894816 SHA256 78dbadde8af67c6f4adc7fe03bc732a47840e201f60581896fcc264fc9b72753
- q21_12.txt @a334c6094db8d4728138e80596176383882a7413 SHA256 e8e06e39a3ab0d8e2ec7988fa81856c58bd39041cfac08b5285888fbf6f8b951
- q21_13.txt @73e24b0a66b4e06e3bc9579174dd67bf14f74d30 SHA256 a858ac9045da6874f27cf60e13a6d3558bfbce3923113d6311b71e2ce753f06d
- verification_q21.txt @beab466ca44a02f110173fe8105984d06663b87e SHA256 a4069339c9e9b017de055d1becda643e6eff44d6e8ccb9697b099dd6cef66df2
- high_q.cpp @9a875b3001e20931c8fb9a7395d3ba9b38cf6163 unchanged.
Publication of q21_11.txt initially rejected HTTP 409 due to branch head moving from 02849a25d2a9e77eae1d13c4c24f74f0d7bc2466 to 30c4309a16739bc38edea6c1efce81596ffbb956. Checked actual head and path absence (404) before one corrected create; readback succeeded. No blind replay.

Thus Q21..26 excluded in the stated p13 v1 cap2331 auxiliary model. T6=2332 remains OPEN. Next Q20 splits (10,10),(11,9),(12,8),(13,7). The Q10 self join with the existing three-filler representation would require 186,722,182 base records, exceeding the present 4 GiB host memory at 24 bytes each before overhead; use a leaner two-stage quotient range join or bucket/shard streamed self join with provable coverage. Do not repeat Q13 or Q21..26. Q14..20, Q1..12 historical inventory, other primes and H0/lower-layer obligations remain. Own RA-A468735D7C934B25C4B9614F, EM-DIRECT-D03BC9; Sites SID MCP-7f3df4435e40430b832e8d5ff2137718; own recovery no run/upload; original #7066 unresolved; no protected claim/run/progress, Result or review. D24 native obligation separate. No scheduler changes.
