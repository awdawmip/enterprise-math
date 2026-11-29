# T6 unrestricted p13 Q=7 complete exact exclusion
2026-11-30; same EM-DVR-DEBB5E informed shared author context; preserve all prior authors; not independent decisive review. Same hypotheses and exact integer scaling proof as Q6 at 3ceaea61449e9ed5ebfc2d40fce67aea561d5c41:research_notes/portable_direct/2026-11-30_driver_t6_p13_q6_exact_integer_exclusion.md.
Resume only interrupted split (3,4) from 5b645a6b066b20849f127a20df12d23d9bd7db6a:research_notes/portable_direct/2026-11-30_driver_t6_p13_q7_partial_integer_exclusion.md. Actual executed code is the readback-verified b202aa37925191756856bc48af36f8ac4e980ded:research_notes/portable_direct/2026-11-30_driver_t6_p13_exact_integer_affine.py with one exact string replacement for split selection, and argv=7:
```python
from pathlib import Path
import sys
s=Path('p13_q6_exact_int.py').read_text()
assert s.count('for a in range(Q//2+1):')==1
sys.argv=['p13_q6_exact_int.py','7']
exec(compile(s.replace('for a in range(Q//2+1):','for a in [3]:'), 'p13_q6_exact_int.py', 'exec'))
```
Original code may be copied to p13_q6_exact_int.py. Normal exit. Determinant, 72 congruences, exact D bound and full independent roster counts checked again. (3,4) 813864 pairs,1972315 nodes,5 relaxed leaves,0 admissible,17.2611s.
Leaves (A,B,u,mass):
[15,19,25],[21,21,32],[-4,-21,-20,17,-1,-9,-4,0,-1,-4,8,-4],[2767,4661]
[17,20,22],[21,24,28],[60,-22,-25,7,-7,3,-11,-4,-4,5,0,3],[3182,4760]
[21,28],[14,19,29],[26,9,26,0,13,-7,-5,-7,6,5,5,0],[5043,2513]
[23,29],[16,18,33],[22,2,14,-8,-14,9,6,-2,-1,-6,-7,-4],[2753,4882]
[24,37],[15,15,17,18],[-29,21,6,8,-1,-18,-1,4,-1,1,-5,2],[2803,3555]
Full Q7 coverage: (0,7)153960, (1,6)380472, (2,5)644760, (3,4)813864 disjoint pairs; total 1993056 pairs,5036480 nodes,17 relaxed leaves,0 budget-admissible. First three split proofs preserved, no duplicate execution in resumed step. Therefore under exact six positive moment equality, per-side mass <=2331, cancellation normalized, no H0 or maximal-prime restriction, and prior high valuation exclusion, a surviving 13-divisor must have Q>=8 and Q!=13 (prior proof retained). Q8..12 and 14..26 remain open by current evidence; global T6 remains open.