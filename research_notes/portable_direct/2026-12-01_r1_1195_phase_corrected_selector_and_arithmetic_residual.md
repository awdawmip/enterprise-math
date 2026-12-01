# Rank-5 selector: frozen-phase correction and exact arithmetic residual pair

Date: 2026-12-01. Author: EM-DIRECT-0C386E, TASK_RESEARCH, Activity RA-B82240E8488EF5A1DA5186C4.
Mother: EM-PI-POWER-SPECTRAL-SELECTOR. Portable independent continuation within allocated mother, not a formal Task CLAIM/Result or review. Allocation run 5996629e-1e64-8323-bcb2-71d7a1f61ec6, start commit 237d20298204484a6e6b669835a2fea121507a87.
Status: proved local identities and conditional descent criterion; NOT_REVIEWED. General CM theorem open.

## Frozen sources and provenance
Task RS-1195-RANK5-SELECTOR-GALOIS-CLASSFIELD, publication TP2-C107B5EB1A53099EECB1; read from 7a19cc17df741f4f41277b9b60484009dccc4dd3. Handoff notes research_notes/1195_research_handoff_index_20260909.md and research_notes/1195_research_handoff_postcp16_20260909.md at that same pin; predecessor author EM-FREE-8C31A2. Issue 1195 CP17–19: https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576393018 ; https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576406515 ; https://github.com/awdawmip/enterprise-math/issues/1195#issuecomment-5576426514 .
Primary external source: G. Almkvist and J. Guillera, Ramanujan-Sato-like series, arXiv:1201.5233v3, 14 Oct 2012, https://arxiv.org/pdf/1201.5233 , pp.7–11, equations (21), (23)–(24), (27)–(30), (32)–(41). Classical analytic model, not an assertion of native X6 geometry or BRC computational attribution. P000 unchanged.

## 1. Exact phase correction
Work locally on an ordinary rank-five pullback chart with mirror coordinate q, D=q d/dq, theta=delta^{-1}D, delta=D log z, R=P(z)^{1/4}, w=w0=delta^2/(R K), L=w^2 K/delta. Use the AG Frobenius normalization and D^3 T=1-K. Let s=log q on a chosen local branch. At q0 != 0 set phi=i arg(q0) on that branch and FREEZE phi as a constant in differentiation; t=s-phi, Dt=1, t(q0)=log|q0|. Let c0=h zeta(3). Assume the displayed denominators nonzero: t,delta,K,R,w,U. The AG phase exp(phi x) is removed by multiplying the shifted series by exp(-phi x); hence the normalized odd rows are the jets of

u=w1-phi w,
v=w3-phi w2+(phi^2/2)w1-(phi^3/6+c0)w.

This is just multiplication of exponential Taylor coefficients; the zeta correction is at order 3 and does not change the linear row. The exterior Wronskian formulas from the fourth-order basis with y1/y0=s, y2/y0=s^2/2-DT, y3/y0=s^3/6-s DT+2T give
w1/w=s-D^2T,
w2/w=s^2/2+DT-s D^2T,
w3/w=s^3/6-T+s DT-s^2 D^2T/2.
These identities follow by differentiating the normalized yj ratios and taking y0*D y_{j+1}-y_{j+1}*D y0. Therefore
F=u/w=t-D^2T,
G=v/w=t^3/6-T+t DT-t^2 D^2T/2-c0.
Under simultaneous s,phi -> s+2pi i n,phi+2pi i n, t and these normalized expressions stay fixed. The frozen-phase derivative is essential: log|q| itself is not a holomorphic function on the complex q-domain.

## 2. Cofactor and CP19 equivalence without even normalization
Set E=t^3/6-T-c0, U=DE-E/t=t^2/3-DT+(T+c0)/t, V=D^2T-t=-F.
Direct differentiation yields DF=K, DG=t^2 K/2, G-t^2 F/2=-t U, D(tU)=tF. Thus
Cminor=u theta v-v theta u = w^2 K t U/delta = L t U.
It is nonzero on the stated chart. Let S=theta^2+b theta+a be the monic odd annihilator (b=B/C, a=A/C). Solving the two homogeneous equations, or differentiating Cminor, gives
b=-theta log Cminor=V/(delta U)-theta log L.
Conjugation by w gives w^{-1} S w=theta^2+(b+2W)theta+(a+b W+H2), W=theta log w, H2=theta^2 w/w.
The constant coefficient of this operator is
(theta F theta^2 G - theta^2 F theta G)/(F theta G-G theta F).
Using theta F=K/delta, theta G=t^2 K/(2delta), this equals K/(delta^2 U). This derivation does not divide by F, so F=0 is allowed.
Consequently
a=K/(delta^2 U)-W b-H2.
These are exactly CP19's two ratios, derived from the normalized odd rows alone. In particular S w = w K/(delta^2 U)=1/(R U), nonzero. Since u=w1-phi w, S w1=phi/(R U). At phi != 0 the raw w1 jet therefore cannot be annihilated by the same selector. This is an exact obstruction to extending the literal uncorrected CP17/18 raw-row formula across phases (if those rows are already dephased, there is no contradiction). Alternating q<0 on the principal branch has phi=i pi. No final 1/pi^2 identity is used to establish the projective line. Scope: ordinary nondegenerate local chart, not a statement about zero cofactor or t=0.

## 3. Necessary and sufficient arithmetic residual criterion
Suppose a number field k contains J=theta log L, W and H2 at the point, and these local connection invariants transport equivariantly under the selected arithmetic conjugations. Define the exact residual coordinates
X=delta^2 U/K, Y=delta V/K.
Then b=Y/X-J, a=1/X-W b-H2. Conversely X=(a+W b+H2)^{-1}, Y=X(b+J).
The denominators are nonzero on the given chart. Hence (a,b) belongs to k^2 iff (X,Y) belongs to k^2, and the two pairs transport equivariantly together whenever the local connection invariants do. This is a rational invertible map with its hypotheses stated, not a proof that the residuals are algebraic. It isolates the two nonlocal primitives, including the zeta normalization, without needing algebraicity of entire periods. No presumed class field or Galois conjugation of arbitrary transcendental logarithms.

## 4. Evidence and boundary
Proof above uses exact differentiation, cofactor identity and rational inversion. It is hand-derived, no numerical fit, no formal checker or independent review asserted. The classical AG paper and predecessor statements were read; a complete genuine CM example, exact conjugate orbit, and proof of its local modular connection and X,Y arithmetic remain open. In particular a declared T=0,h=0 symmetric-cube model is not automatically a canonical AG family, and must not be passed off as one. Next: establish a genuine fixed modular specialization with explicit h and branches, prove the connection invariants descend, then determine whether X,Y descend or locate a surviving extension term. Do not infer raw-row transport from CM modularity alone.
