import EnterpriseMath.PrimeFusion

open EnterpriseMath.PrimeFusion

#print axioms EnterpriseMath.PrimeFusion.orientedRoots91_exact
#print axioms EnterpriseMath.PrimeFusion.fusedRoots91_exact
#print axioms EnterpriseMath.PrimeFusion.orientedRoots91_ne_fusedRoots91

set_option maxHeartbeats 3000000 in
theorem oriented91_kernel : orientedRoots91 = {18, 44, 60, 86} := by
  decide +kernel

set_option maxHeartbeats 3000000 in
theorem fused91_kernel : fusedRoots91 = {9, 16, 18, 44, 60, 74, 81, 86} := by
  decide +kernel

theorem comparison91_kernel : orientedRoots91 ≠ fusedRoots91 := by
  rw [oriented91_kernel, fused91_kernel]
  decide +kernel

#print axioms oriented91_kernel
#print axioms fused91_kernel
#print axioms comparison91_kernel
