"""Outward dyadic certificate that no nonzero linear combination is affine."""
from pathlib import Path
import json, sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import D, PREC, BASE, q, resolve, implicit_hessians


def main():
    locations = [(-8,-8),(8,-8),(-8,8),(8,8),(0,0)]
    rows, contractions = [], []
    for a,b in locations:
        z = (BASE[0]+q(a,10**5),BASE[1]+q(b,10**5))
        blocks = []
        for j in range(7):
            _, J,H,t = resolve(j,z)
            contractions.append(t)
            blocks.append(implicit_hessians(J,H))
        rows += [sum(parts,()) for parts in zip(*blocks)]
    # First 14 rows. Track pivoting to retain the determinant sign.
    A = [list(row) for row in rows[:14]]
    det = q(1)
    pivots = []
    for i in range(14):
        k = max(range(i,14),key=lambda j:abs(A[j][i]).l)
        if k != i:
            A[k],A[i] = A[i],A[k]
            det = -det
        pivot = A[i][i]
        assert abs(pivot).l > 0
        pivots.append([k+1,pivot.l.bit_length(),pivot.h.bit_length(),
                       1 if pivot.l > 0 else -1])
        det *= pivot
        for j in range(i+1,14):
            multiple = A[j][i]/pivot
            for l in range(i+1,14):
                A[j][l] -= multiple*A[i][l]
    assert abs(det).l > 0
    assert max(contractions)*(1<<300) < D
    out = {"output_offsets_times_1e5":locations, "contractions_below_2^-300":len(contractions),
           "precision_bits":PREC, "rows":len(A), "columns":len(A),
           "determinant_numerators":[det.l,det.h],"denominator_exponent_two":PREC,
           "pivot_row_and_endpoint_bitlengths_and_sign":pivots}
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
