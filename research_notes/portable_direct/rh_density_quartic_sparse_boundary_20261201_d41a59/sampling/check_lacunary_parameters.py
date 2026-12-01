"""Exact finite arithmetic checks for the lacunary construction.

The output checks parameter identities and exponent gaps. It does not evaluate
the infinite integer source or claim finite exhaustion of the theorem.
"""
from fractions import Fraction
from pathlib import Path
import json


def spectral_row(j):
    scale = 4 ** j
    window = 32 * 8 ** j
    beta = Fraction(3, 4) - Fraction(1, 8 * 2 ** j)
    main_exponent = beta * window - 2 * scale
    assert main_exponent == Fraction(3, 4) * window - 6 * scale
    gaps = []
    for ell in range(max(1, j - 4), j + 5):
        if ell == j:
            continue
        other_beta = Fraction(3, 4) - Fraction(1, 8 * 2 ** ell)
        other = other_beta * window - 2 * 4 ** ell
        gap = main_exponent - other
        assert gap > 0
        if ell < j:
            assert gap >= Fraction(5, 2) * scale
        else:
            assert gap >= 4 * scale * 4 ** (ell - j - 1)
        gaps.append({"mode": ell, "gap": str(gap)})
    return {"j": j, "L_j": scale, "negative_peak_window": window,
            "beta_j": str(beta), "main_log2_amplitude_without_constant": str(main_exponent),
            "nearby_mode_gaps": gaps}


def grid_row(r):
    # These windows make sqrt(k), k**(2/3), and k**(3/4) integers.
    window = 2 ** (12 * r)
    mesh_log2 = 2 ** (6 * r)
    selected_j = 4 * r
    scale = 4 ** selected_j
    assert scale == 2 ** (8 * r)
    assert scale >= mesh_log2 + 1
    # M_j / (2m_k) is an integer power of two, so every midpoint has phase +1.
    phase_divisibility_exponent = scale - mesh_log2 - 1
    assert phase_divisibility_exponent >= 0
    deficit = Fraction(window, 8 * 2 ** selected_j) + 2 * scale
    assert deficit == Fraction(17, 8) * scale
    resolved_deficit = Fraction(2 ** (9 * r), 8)
    gap = resolved_deficit - deficit
    assert gap > 20
    reflected_gap = Fraction(7, 16) * window - deficit
    assert reflected_gap > 20
    return {"r": r, "window_k": window, "mesh_log2": mesh_log2,
            "selected_mode": selected_j, "selected_frequency_log2": scale,
            "phase_divisibility_exponent": phase_divisibility_exponent,
            "positive_mode_deficit": str(deficit),
            "resolved_mode_gap": str(gap), "reflected_mode_gap": str(reflected_gap)}


def main():
    certificate = {
        "scope": "Exact parameter identities and exponent gaps only; not infinite-source evaluation",
        "theta": "3/4",
        "grid": "m_k = 2**floor(sqrt(k))",
        "negative_peak_checks": [spectral_row(j) for j in range(3, 13)],
        "positive_grid_checks": [grid_row(r) for r in range(5, 11)],
        "checks_passed": True,
    }
    destination = Path(__file__).with_name("lacunary_parameter_certificate.json")
    destination.write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps({"checks_passed": True, "negative_peak_windows": 10,
                      "positive_grid_windows": 6, "certificate": str(destination)}))


if __name__ == "__main__":
    main()
