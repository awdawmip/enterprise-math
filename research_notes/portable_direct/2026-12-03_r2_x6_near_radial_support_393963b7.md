# Fixed deletion table: exact near-radial lower support and a larger realizability lemma

2026-12-03 local. Mother OBJ-X6-CRAIG-PATH-REFINEMENT. PORTABLE independent mathematical continuation, author ChatGPT (native Researcher identity unconfirmed), worker 6aca191dbd7c8191a2ba3714fcc5be7d, platform run 393963b7-d54c-8323-a48b-9cdb1e030fb6. Existing same-run START observed at ledger blob b1d66857c3caed95c94ebcb6496f6a9c652f18c6, rev590; original reserve fb81f504a8fb376c319b16ba64ddf76377323b93, start bbb0992f3babbbcf3bff4307b8547de9e3886e6b. No new reservation or formal task mutation. Native owner observation request r2-393963b7-owner-recovery-read initially QUEUED; this unit only uses independent portable science, no native CLAIM, review or Activity asserted. AUTHOR_PROVED, NOT_REVIEWED.

Source: de88db9a22a0640347944f705bcac47c2088d765:research_notes/portable_direct/2026-12-02_onhour_x6_deletion_fixed_table_radial_and_diameter_cf6c9193.md (blob df718cbd3ce9c021136799dfaa826e6ab4ddde53), especially sections 1–4. Its frozen scientific inputs remain 2565d7618b5062dbbc49174fc30f7ddae2c2483d:research_notes/public_math_intake_20261116/craig_path_restriction/{identification3.md,boundary3.md,phase2.md,witness3.md}; this is a consequence of the already established observer identities and block construction, not a new input. P000 V4 projection c6d4d2d79b09537bdae55253baef9c28583e44dc canonical blob verified 770e1b157fc10aab7b25d80c2cd52d6fcd07c9dc; ACTIVE worldview blob 739bec415eb8e0772cce0b015232ef6eddead908. Source foundation startup e187042f8b16f974c962609b9c69c457e6a84a02. Account entry snapshot 4ceb4f5284d851d5c27d96ed6bc336121f615489. Ordered two-colour auxiliary model, not a native 2D plane or native heartbeat computation.

## 1. Exact realization theorem for asymmetric area laws

Use the frozen complete word table mu*=(1/4,1/12,1/4,1/12,1/12,1/4), order XXYY,XYXY,XYYX,YXXY,YXYX,YYXX. Let Y=2theta-1 be centered pair-order area, E Y=0, E Y^2=v=1/6. The previous ordered block tower with X masses theta-r, 2r, 1-theta-r separated by two Y blocks of mass 1/2 is compatible under deletion for each theta,r with 0<=r<=min(theta,1-theta). The previous paper computed its exact conditional word probabilities:
(theta^2-theta*r+r^2, 2r(theta-r), 2theta(1-theta)-r, 2r^2, 2r(1-theta-r), (1-theta)^2-(1-theta)r+r^2).
Mixing over any theta,r preserves consistency, including nonsymmetric laws. Therefore the following five moments suffice for precisely mu*: E theta=1/2, E theta^2=7/24, E r=1/6, E r^2=1/24, E(theta*r)=1/12. This follows by substitution in all six conditional probabilities; no symmetry hypothesis is necessary.

Claim: Every probability law of Y supported on [-2/3,2/3], with E Y=0 and E Y^2=1/6, is realized by actual compatible labelled deletion towers with the full fixed table mu*.

Proof. Set theta=(1+Y)/2, M=(1-|Y|)/2, so M>=1/6. Conditional on Y choose either the constant r=1/6, or a two-point r in {0,M} with P(r=M|Y)=1/(6M). Both choices have conditional first moment 1/6; the second choice has second moment M/6. Let lambda be the (Y-independent) mixing probability of the second choice:
lambda=(1/24-1/36)/(E M/6-1/36)=1/(12 E M-2).
By Cauchy-Schwarz E|Y|<=sqrt(1/6)<1/2, so E M>1/4 and 0<lambda<1. Both choices respect the allowed radii, including M=1/6 at the outer endpoints. Thus E r=1/6 and E r^2=1/24, while E theta*r=E theta/6=1/12. The five moment conditions hold, so all six word probabilities agree exactly. The original independent labelled block sampling and mixing supply a genuine compatible tower. This extends the previous sufficient symmetric-law construction: asymmetric laws are now included, with a uniformly larger support allowance. It is not a necessity statement for all possible area laws.

## 2. Exact lower support in a new cone of near-radial directions

Let alpha=pi/4 from the declared auxiliary character, R+iT=E exp(i alpha Y). For a>0 and real b set L=sqrt(a^2+b^2), c=atan(b/a)/alpha, d=sqrt(v+c^2). Then
aR+bT=L E cos(alpha(Y-c)).
Claim: whenever |c|<=5/24 (equivalently |b/a|<=tan(5pi/96)), the exact minimum over full-table-compatible towers is
L cos(alpha sqrt(1/6+c^2)).
It has a unique area law: atoms x=c-d and y=c+d, probabilities y/(y-x) and -x/(y-x), respectively. The full towers need not be unique.

Proof: write f(z)=cos(alpha sqrt(z)). For 0<=z<=(1+|c|)^2, f is strictly convex: for t=alpha sqrt(z)>0, f''(z)=alpha^4(sin t-t cos t)/(4t^3)>0 by the integral int_0^t u sin(u)du, since t<=29pi/96<pi; at zero the limit is alpha^4/12. E(Y-c)^2=v+c^2, so Jensen gives the stated lower bound. Equality iff (Y-c)^2=d^2 a.s. The mean-zero condition fixes the weights, positive because d>|c|; the second moment equals -xy=v. The largest atom absolute value is |c|+sqrt(v+c^2); it is <=2/3 iff |c|<=5/24 (at equality the atoms are -1/4 and 2/3, or their reflection). The realization lemma therefore attains Jensen exactly while preserving every coarse word probability, not merely the first two area moments. At c=0 the formula recovers the prior sharp radial minimum; nonzero c provides genuinely new exposed support points with area asymmetry. This proof is analytic and uses no unexecuted numerical claim.

## 3. Exact rational endpoint check

For c=5/24, x=-1/4, y=2/3, weights 8/11 and 3/11. Then E|Y|=4/11, E M=7/22, lambda=11/20. Conditional radii are 1/6, 0, M (M=3/8 or 1/6). Direct substitution: E r=1/6; E r^2=(9/20)/36+(11/20)*(7/22)/6=1/24; E theta*r=1/12. The reflected direction follows by reflection. This rational check is part of the analytic proof; no native BRC runtime experiment or independent review claimed.

Next: characterize the upper support near radial via quadratic majorants with endpoint/interior contacts, and test full-table attainability outside the new lower-support cone; determine necessary conditions on general asymmetric area laws. Do not repeat the previous radial/tangent diameter result or this lower cone as new science. Original owner read receipt and Activity association remain separate.
