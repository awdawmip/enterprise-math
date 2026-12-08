# Complete-layer generating function: active author work

Date: 2026-12-08. Author team branch `/root/layer_generating`, within root's
existing EM-DIRECT-E7559A / TASK_RESEARCH continuation. No new project identity,
claim, formal Result or independent Review is created. Root owns remote saves.

Inputs: root Round22 task record and current cached research/method rules;
frozen recovered Round21 package at science commit
e9bc54b41c00bf6def246ab8fcdaa30d30e6338d. This branch treats complete fixed-j
simplex coefficients and their analytic generating function. It does not
silently replace actual prime sums by a growing-j asymptotic.

## Smallest useful new slice, predetermined before execution

For 0<r<1 the candidate is

    C(w,r) = sin(pi*w)/pi * integral_0^r ((1-t)/t)^w dt.

At r=1/2, the predictions are:

1. C(1/2,1/2)=1/4+1/(2*pi),
   C(-1/2,1/2)=-1/4+1/(2*pi).
2. The first three Taylor coefficients at w=0 are 1/2, log(2), 0.
3. The Laplace/Stieltjes slice at u=v=1,w=1/2 is sqrt(2)-1.

These are new checks of the proposed analytic summation route. They will be
compared using independent convergent series and exact elementary identities,
with truncation errors retained. Passing a slice is not a proof of the
full all-layer identity or an arithmetic interchange of limits.

## Required mathematical work

Prove the fixed-j transform identity, matching Taylor coefficients, entire
continuation, reflection, integer values, absolute coefficient summability,
and a quantitative fixed-J tail bound. Preserve the distinction between
resumming limiting coefficients and estimating actual sources uniformly in j.
