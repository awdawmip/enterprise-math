# Six states at length two

On the word `aa`, six states never achieve fixed cost six with adaptive depth two. The only 180 labelled tables having fixed cost six have adaptive depth three. Together with the length-three witness this gives exact minimum length three at six states. The hidden pair is `(a,0)`. Swapping symbol names and renaming the distinguished state cover the other choices. The unused symbol's transition table has no effect on a physical input.

## Information in the two native entries

Both hidden cells are physical entries. For a hidden action, follow the actual deterministic trajectory from each until halt, exit or the first repeated cell. Denote its named exit (zero for no exit) by E and the set of states visited after a strictly positive number of steps by P. Include the repeated vertex when recording P. The two E values and the two bits testing whether F intersects P are read directly from the native packet. Conversely, from any cell the public prefix up to the first hidden cell, including all strict/immediate flags, is independent of the action. If such a cell is reached, its inclusive set is P together with state zero. This reconstructs all raw exit and acceptance fields, and every named entry's strict field. Thus for a *fixed* probe F the four observed values give exactly the native packet partition.

## Exhaustive certificate

There are 19 actions at each of five public states. Renaming these five states and reversing the two physical positions permutes the probed sets, candidate labels, cell bits and named exits bijectively. Each orbit consequently has the same fixed cost and adaptive depth. The two traversals of the hidden cells in `enumerate.cpp` are direct walks. Enumerating the orbits using all 240 permutations and orientations, an array marks each of the 2,476,099 concrete tables once. The resulting 12,660 representatives have the following certificates.

| Certificate | Orbits | Labelled tables | Checked implication |
|---|---:|---:|---|
| P | 12,658 | 2,475,919 | The listed five masks separate all universally distinguishable actions. |
| T | 2 | 180 | For every first mask, the listed action identifies a first-response block on which every second mask leaves a distinguishable pair tied. |

Each line in `orbits.txt` begins with the base-19 public table (least significant digit for state 1), orbit size and tag. Action zero means undefined. Action IDs for (r,d) equal 3r+2+d. A P tail is a list of integer F masks. A T tail gives 64 action IDs in order of first mask. For fixed cost, each distinguishable pair requires a probe in its separating-mask set. Searching for at most five probes branches on every element of a smallest outstanding set. A sibling choice already tried can dominate the current choice if it intersects every pair set hit by that choice. The only two negative searches occur in the T orbits.

A second implementation uses the frozen R43 profile to check all P panels. On both T representatives it builds and verifies all 2,432 actual R37 packets, tests each of the 4,096 ordered probe positions per representative with the published failed first block, finds exact minimum fixed cost by independent exhaustive hitting-set recursion, and computes exact adaptive depth by the tree recurrence directly on native bytes. Each has 19 classes, fixed cost six and depth three. The representatives are 297073 (60 tables) and 298108 (120 tables).

A separate Burnside sum derives the orbit count. If a public-source permutation has cycle lengths L, a cycle of length k offers

`1 + (1 + sum(j for j in L if j divides k)) * D`

possible fixed outgoing rules. The first 1 is halt and the second 1 is the distinguished destination. D is 3 except that a reflected odd cycle has D=1. Multiply over source cycles, sum over all permutations and both orientations, and divide by 240. All seven cycle types and their two contributions are in `checked.json`.

## All-state stationary obstruction

For any number of states s at least four, suppose every public rule on a is a halt or a stay transition.

* A moving hidden action with destination r and direction + immediately gives R_r at the right pivot. At the left pivot it can only give zero or R_r. Negative directions have the reflected behavior. Thus the pair of named exits singles out every moving action.
* The other s+1 candidates (halt and the s stay actions) have no exit. Their positive state sets are identical at the two pivots, so a probe supplies one binary bit within this block. If there are K observational classes there, at most K−1 fixed probes distinguish them for K≥2. Indeed, repeatedly choose a probe separating a tied pair. Each refinement augments the number of partition classes. For K=1 a single probe already exposes the endpoints. Thus saturating fixed cost s requires K=s+1. Any adaptive tree then needs depth at least `ceil(log2(s+1))`, which is at least three.

There is an exact form for every public stationary tree directed toward q. Adjoin a virtual root denoting hidden halt and make q its only child. A stay action leading to r exposes the state labels along the unique path from q to r, including both ends. Its acceptance bit is a test for whether F intersects that path. The possible positive answers are exactly the upward-closed sets of the tree (descendants are greater), excluding the virtual root. Given an active set of candidate rows, the top half in a linear extension is realized by the upward closure of those chosen states in the ambient tree. The closure cannot add another active row. The same binary decision tree resolves the initial no-exit block and the named exits resolve the moving actions on its first query. Thus adaptive cost is exactly `ceil(log2(s+1))`.

Fixed panels are equivalent to distinct binary codes on the vertices with zero at the virtual root and coordinates monotone along root paths. One distinct coordinate per edge always works. If x and y are incomparable vertices with different parents, label their incoming edges with one shared coordinate, leaving all other edge labels distinct. The root-path label sets still distinguish all vertices. A path contains at most one repeated-label edge. A collision of two unequal paths would force the two paths to differ solely in the respective edges entering x and y, which would give them the same parent. Thus this shape uses at most s−1 probes.

Otherwise all incomparable pairs are siblings, forcing a handle whose only branch is its last group of k leaves (a chain uses k=1). With h edges from the virtual root to the final parent, handle codes need at least h distinct coordinate increases. The k leaf codes need k different nonempty patterns on coordinates still zero at that parent. Hence the exact fixed cost is `h+ceil(log2(k+1))`, realized by that code assignment. It equals s=h+k precisely for k=1 or k=2. The two six-state exceptional orbits have these two shapes. In this stationary-tree family the all-s labelled count of saturated tables is `(s−1)!+(s−1)!/2` for s≥3: the sole symmetry in the second tree exchanges its two last leaves. Nonstationary tables for s≥7 are outside the six-state census.

## Replay

From this directory, compile the C++17 enumerator and compare its certificate with the stored table. Python uses only the standard library and local R37/R43 implementations.

```sh
c++ -std=c++17 -O3 -Wall -Wextra -pedantic enumerate.cpp -o /tmp/family129-r45-six
/tmp/family129-r45-six > /tmp/family129-r45-six-orbits.txt
cmp orbits.txt /tmp/family129-r45-six-orbits.txt
python3 -B check_certificates.py > /tmp/family129-r45-six-checked.json
cmp checked.json /tmp/family129-r45-six-checked.json
```
