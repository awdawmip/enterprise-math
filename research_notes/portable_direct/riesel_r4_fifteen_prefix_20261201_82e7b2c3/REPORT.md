# R4 budget fifteen: forced basic pair and shared-branch observer bound

Date: 2026-12-01 UTC. Independent portable continuation, author ChatGPT, native researcher identity unconfirmed. Mother OBJ-RIESEL-R4-FIFTEEN-OBSERVER-20261125. Scientific task reference RS-RIESEL-R4-FIFTEEN-OBSERVER-20261125 / TP2-0AB0894B59F512ED281E. No native CLAIM or formal Result. Preserve original authorship and frozen R4 74-root family, old dictionary P and supplementary cost δ_P; not unrestricted τ. No new native trajectory calculation or physical interpretation; P000 unchanged.

## Results

1. Every supplement of size at most 15 contains both 5 and 13.
2. An inclusion-minimal supplement after that pair either has only shared channels, or may be normalized at the same root without increasing size to the fixed prefix 5,13,19,73 and at most eleven canonical tail channels.
3. All-shared branches have a sufficient maximum multiplicative order of 36960. The canonical branch has a sufficient maximum order 1290240. Combining the frozen all-budget lower bound gives 80640 ≤ Ω15, widehatΩ15 ≤ 1290240. Exact sharp upper bound remains open.

## Sources

All scientific input remains frozen. Exact taskbook c814f9e2750cbf25a893beffbf4f825af6768113:research_tasks/RS-RIESEL-R4-FIFTEEN-OBSERVER-20261125.md (blob 249719328474ddef434ce503c34de2ef41dcccd7).
5b57c925c33c26b7f79db104e03716e4b3d55ab3:research_notes/portable_direct/riesel_r4_fourteen_sharp_20261125/REPORT.md
89afb234c152b2154ce0ac58a56da5eb02cb1f14:research_notes/portable_direct/riesel_r4_thirteen_sharp_fourteen_shared_20261125/REPORT.md and fourteen-prefix-replay.js, fourteen-shared-counterexample.js in the same directory.
d71ccc0f213f90988f59d0e5c77db41062610f2d:research_notes/portable_direct/riesel_r4_thirteen_prefix_20261125/REPORT.md
0aa079593e606e916cf72f37c37e750e89d6519a:research_notes/portable_direct/riesel_r4_twelve_prefix_20261125/REPORT.md
5c489fc73fef7d1fe5b4545bc6c393ce7cc0ac77:research_notes/portable_direct/riesel_r4_eleven_observer_20261125/REPORT.md
9b3680ea1c07b1364af5464a3469313ee616d408:research_notes/portable_direct/riesel_nine_frontier_20261124/README.md and prefix/proof.md.
2ae5de00bf7e8f1e2571ef5666e95f82a25dc429:research_notes/portable_direct/riesel_r4_twelve_observer_lower_20261125/REPORT.md

## Proof of forced basic pair

Use n=2u, original holes H modulo 105 as in verify.js. There are 36 residues. The fixed classes are 5: u=1 mod 2; 13: u=0 mod 6; 19: u=4 mod 9; 73: u=1 mod 9. The fixed 38737 and 246241 classes are respectively u=34 mod 36 and u=34 mod 54 (substitute n=8+12v into their frozen v=5 mod 6 and v=5 mod 9). In particular both miss odd u.

Double omission: x=u, L=315. Delete the chosen W classes (19 and/or 73) exactly, obtaining R within one period L. Normalize by N=36L/105. Let t=ord_q(4). Use the frozen all-order generic lower table indexed by gcd(t,105)=(1,3,5,7,15,21,35,105): (16,33,25,28,45,42,35,105), excluding W, period 11, period 13. Period 11 has at most 3 primes, period 13 at most 2. Additionally separate period 33, at most 3 primes, from Φ33(2)=599479 and Φ66(2)=67*20857. No assumption of independent phase for these three is needed.

Single omission: restrict to the parity missed by the other basic prime, u=ε+2x, ε=0 when 5 present, ε=1 when 13 present. Delete chosen W classes and chosen fixed 38737,246241 (if even; odd classes contribute nothing). L=lcm(315,18 if 38737 chosen,27 if 246241 chosen), N=L/105. Here e=ord_q(16), and the generic lower table in the same columns is (17,33,25,28,45,42,35,105) excluding W, the special fixed classes, periods 11,13,20,27. Periods 11 and 13 each have at most five primes; period 20 has at most the one 4278255361, period 27 has only active 246241; 38737 is the period-18 fixed exception. These inventories and lower bounds are inherited from the cited frozen proofs, with the extra t=33 split checked separately. The new computation does not assume that the surviving generic orders are populated.

For a class of period s on x, put g=gcd(s,L) and K_g=max_b |{x in R:x=b mod g}|. Its maximum normalized mass is exactly K_g*g/(s*N). This follows by counting in lcm(s,L). For every divisor g of L and each category gcd(s,143)=1 or >1, take the smallest s meeting the relevant lower table, exact gcd condition and exclusions. The mass is decreasing in s within a category and a fixed g, so these finite minima give upper bounds C0 and C1 over ALL orders, not a truncation at a guessed prime.

Choose j distinct mod-11 and k distinct mod-13 phases. Repeated phases and useless classes can be deleted in a hypothetical cover without increasing size. Since L is coprime to 143, the remaining mass is |R|D/N, where D=(11-j)(13-k)/143. Each generic class coprime to 143 has its mass multiplied by D (CRT). For a noncoprime class use the conservative unchanged bound C1. Thus each ordinary class costs at most U=max(D*C0,C1). Bound the special e20 class by Z=D times its mass and the selected c period-33 classes by T=c times their mass, without assuming a D saving for the latter.

For each geometry and allowed j,k,z,c, compute rem=B-j-k-Wcount-r-y-z-c, B=15 for double omission and 14 for single omission. Here r,y count selected fixed classes, z the e20 class. Negative rem is infeasible. A necessary covering inequality is |R|D/N ≤ rem*U+Z+T. Exact rational enumeration in verify.js rejects all 1631 branches of 24 fixed geometries. Minimal strictly positive gaps: double 35/1188 relative to old-hole mass, even and odd single 3/11 in absolute mass units. The associated full exponent uncovered density lower bounds are respectively (6/35)*(35/1188)=1/198 and (1/420)*(3/11)=1/1540. These are sufficient gaps, not claimed sharp. The naive additive extrapolation of the fourteen-budget screen is insufficient; it is the subtraction of actual overlapping fixed phases and t33 split that certifies the fifteen-budget statement. This proves both basic primes forced.

## All-shared branch

After 5,13 use n=8+12v and A={1,2,10,11,12,16,17,22,25,26,30,31,32} modulo 35. A channel of f=ord_q(2^12) coprime to 3 is shared; otherwise it is confined to one v mod 3. If an inclusion-minimal cover contains a dedicated channel and some mod-3 phase has no dedicated channel, the shared channels alone cover that phase and, by CRT, all phases, contradicting minimality. Thus all three phases have dedicated channels. Replace the first two phase groups by fixed 19,73, which are valid at every root in R4 and cover the corresponding phases. This yields the canonical branch with at most 11 remaining channels. Otherwise all channels are shared and there are at most 13.

Use the inherited shared-capacity bound: j≤10 counts f=11; z≤3 counts f=20; D11=(11-j)/11. A necessary condition is j/11+D11*z*5/52+(13-j-z)*max(D11/13,1/22)≥1. The only seven pairs meeting this condition are (0,0),(0,1),(0,2),(0,3),(9,0),(10,0),(10,1). These are necessary branches, not actual covers.

For j=0, in a full cover any generic shared channel has relative mass at least 1-(12/13+z/52)=(4-z)/52, since all other generic channels have cap 1/13, the z special channels cap 5/52. Its mass is at most 35/(13f): for g|35, K_g*g≤35 by direct counting of A. Thus f≤140/(4-z), and d=ord_q(2)≤12f≤1680. The f20 channels are also below this bound.

For j≥9 fix the f11 and f20 phases, let L=lcm(35,11,20 if z=1) and k=13-j-z. Every remaining channel of an inclusion-minimal cover has a private point x. On the progression x modulo L the channel has relative period m=f/gcd(f,L). The private-point digit lemma of the frozen proofs gives m≤2^(k-1): for each prime power p^e in m, vary each one of the e digits of x in the p-component to one of p-1 other digits, fixing all other components in the common period. Each altered point avoids the target, so another channel must cover it; no other class avoiding x can cover two distinct such digit changes, since then their difference and one change imply it also contains x. Consequently sum e(p-1)≤k-1 and log2(m)≤sum e(p-1). Thus d≤12L*2^(k-1). For (9,0),(10,0),(10,1) this yields respectively 36960,18480,36960. Hence all-shared branches have maximum sufficient order 36960, below the already established 80640 lower bound for the complete predicate.

## Canonical branch and scope

After the fixed prefix, the canonical remaining holes are in n=32+36w, with the frozen B modulo 35. There are at most eleven ordinary tails. The same private-point digit argument on base 35 gives h=ord_q(2^36)≤35*2^10 and d≤36h≤1290240. A sufficient observer includes all primes with d≤this bound (and fixed information already specified by R4); a future F_n at odd q determines a² mod q since 2 is invertible. The frozen lower bound 5040*2^(15-11)=80640 supplies the other endpoint. No new necessity switches, exact maximum order, full template inventory or density claimed.

## Verification and next action

Source code verify.js saved at 9cb9d16f0b61bb7c84baa45e1606ef4ad28a28c6 (blob a406479a4dad1e4ef139c6bd5e3fc9902c1764db). Executed via new Function(file_text)(), forward and reverse iteration, then exact file readback and identical rerun. The code is a pure JS function body. The output below is a fresh execution of the saved code. Mathematical proof uses frozen all-order inventory and the finite exact rational branch certificate; no independent reviewer or native BRC execution. Current task read confirmed NEEDS_DISPATCH, owner taskbook/unassigned, no claim; fixed snapshot owner query empty LEASED list. Both queries SUCCEEDED; transient unknown read was reconciled under original ID. Next when allocated: tighten eleven-tail canonical bound through actual fixed-class inventories and exact phase-capacity screening, then test the 80640 boundary. Activity association and independent review remain pending.

```json
{
  "branches": 1631,
  "geometryCount": 24,
  "minGaps": {
    "both": "35/1188",
    "even": "3/11",
    "odd": "3/11"
  },
  "records": [
    {
      "eps": null,
      "wm": 0,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 108,
      "capCoprime": "1/16",
      "capShared": "23/468",
      "gap": "1/16",
      "arg": [
        0,
        0,
        0,
        0
      ]
    },
    {
      "eps": null,
      "wm": 1,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 95,
      "capCoprime": "1/18",
      "capShared": "23/468",
      "gap": "1115/15444",
      "arg": [
        3,
        2,
        0,
        3
      ]
    },
    {
      "eps": null,
      "wm": 2,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 95,
      "capCoprime": "1/18",
      "capShared": "23/468",
      "gap": "1115/15444",
      "arg": [
        3,
        2,
        0,
        3
      ]
    },
    {
      "eps": null,
      "wm": 3,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 82,
      "capCoprime": "1/18",
      "capShared": "23/468",
      "gap": "35/1188",
      "arg": [
        0,
        0,
        0,
        3
      ]
    },
    {
      "eps": 0,
      "wm": 0,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 108,
      "capCoprime": "11/5",
      "capShared": "23/11",
      "gap": "9/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 0,
      "r": 0,
      "y": 1,
      "L": 945,
      "residual": 311,
      "capCoprime": "94/45",
      "capShared": "23/11",
      "gap": "70/33",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 0,
      "r": 1,
      "y": 0,
      "L": 630,
      "residual": 203,
      "capCoprime": "61/30",
      "capShared": "23/11",
      "gap": "19/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 0,
      "r": 1,
      "y": 1,
      "L": 1890,
      "residual": 596,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "113/33",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 1,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 95,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "6/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 1,
      "r": 0,
      "y": 1,
      "L": 945,
      "residual": 272,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "61/33",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 1,
      "r": 1,
      "y": 0,
      "L": 630,
      "residual": 177,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "16/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 1,
      "r": 1,
      "y": 1,
      "L": 1890,
      "residual": 518,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "104/33",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 2,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 95,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "6/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 2,
      "r": 0,
      "y": 1,
      "L": 945,
      "residual": 272,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "61/33",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 2,
      "r": 1,
      "y": 0,
      "L": 630,
      "residual": 177,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "16/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 2,
      "r": 1,
      "y": 1,
      "L": 1890,
      "residual": 518,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "104/33",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 3,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 82,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "3/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 3,
      "r": 0,
      "y": 1,
      "L": 945,
      "residual": 233,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "52/33",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 3,
      "r": 1,
      "y": 0,
      "L": 630,
      "residual": 151,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "13/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 0,
      "wm": 3,
      "r": 1,
      "y": 1,
      "L": 1890,
      "residual": 440,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "95/33",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 1,
      "wm": 0,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 108,
      "capCoprime": "11/5",
      "capShared": "23/11",
      "gap": "9/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 1,
      "wm": 1,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 95,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "6/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 1,
      "wm": 2,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 95,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "6/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    },
    {
      "eps": 1,
      "wm": 3,
      "r": 0,
      "y": 0,
      "L": 315,
      "residual": 82,
      "capCoprime": "2/1",
      "capShared": "23/11",
      "gap": "3/11",
      "arg": [
        5,
        0,
        0,
        0
      ]
    }
  ],
  "shared": [
    {
      "j": 0,
      "z": 0,
      "cap": "1/1",
      "orderUpper": 420
    },
    {
      "j": 0,
      "z": 1,
      "cap": "53/52",
      "orderUpper": 560
    },
    {
      "j": 0,
      "z": 2,
      "cap": "27/26",
      "orderUpper": 840
    },
    {
      "j": 0,
      "z": 3,
      "cap": "55/52",
      "orderUpper": 1680
    },
    {
      "j": 9,
      "z": 0,
      "cap": "1/1",
      "orderUpper": 36960
    },
    {
      "j": 10,
      "z": 0,
      "cap": "23/22",
      "orderUpper": 18480
    },
    {
      "j": 10,
      "z": 1,
      "cap": "577/572",
      "orderUpper": 36960
    }
  ],
  "sharedMax": 36960,
  "canonicalTailUpper": 1290240
}
```
