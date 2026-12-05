# One public exit on aab gives seventeen states at most

For the original full native packets, D=1 and a depth-two adaptive strategy imply **f≤17**. Thus a sharp, fully identifiable example satisfies **s≤17**. If the single public exit is at the physical a end, then **s≤16**. The argument counts the second questions that can actually be needed. Several queries can return the same two free endpoint values.

## Turning any successful tree into a fixed panel

Let q be the hidden a-state, u₀ the physical a pivot, and u₁ the internal a pivot. At fixed accepting set F, the physical hit varies through its strict positive bit p₀. Its inclusive hit is p₀ OR membership of q in F. The internal pivot supplies only the inclusive bit h₁, always true whenever q belongs to F. Given the endpoint information E₀,E₁, these are all the varying native fields, by the cut-at-both-pivots theorem. An internal endpoint without a named witness contributes only its exit-existence bit. With one public exit this still distinguishes zero from the only positive possibility.

Every outward action Oᵣ=(r,−1) has its own named E₀=Lᵣ. Unless Lᵣ equals the unique public exit X, that action is already isolated in the first packet. The remaining candidates are halt, all s stays, all s inward moves, and O_z when X=L_z. Each of their two endpoints takes only zero or X. For the extra O_z this holds because any use of a hidden physical exit also gives L_z. Call these the active candidates. At most g=4 endpoint bins occur for them.

Fix any legal first question F of a depth-two tree. A resulting block is pending if it contains more than one universal action class. Before observing anything, ask F and preselect one successful follow-up for *every* pending block. This is a fixed panel and separates all candidate classes. Within a fixed nonempty endpoint bin the first question admits at most β=4 responses if q is absent, or β=2 when q belongs to F. If the bin contains m distinct classes it has at most floor(m/2) pending responses. Consequently

**f ≤ 1 + number of pending first responses ≤ 1 + Σ_E min(β, floor(m_E/2)).**

In particular f≤17, or f≤9 if even one successful first question contains q. The fixed-panel argument also holds for recovery of observational classes when some actions are equivalent. With arbitrary D its corresponding endpoint-only estimate is 1+4(D+1)² whenever the adaptive depth is at most two. These are query bounds, independent of how one discovers the tree.

## Necessary conditions near the ceiling

* If s≥10 is sharp, *every* successful first mask omits q. Then halt and (q,0) have identical first packets. A follow-up separating those two must contain q, so the internal hit becomes constant and only one physical bit can vary. Thus this particular first block consists of exactly those two actions in the fully identifiable problem. The full (0,0) endpoint bin has at most 2+3·4=14 classes for this root.
* If s≥14, all four endpoint bins must occur. At s=17 every bin must have all four possible first responses pending. There are at least eight active candidates in each bin. In the right-exit case their total is 35, so each bin has between eight and eleven classes. The unresolved-response count must be exactly sixteen.
* If f=17, the sets of successful second masks of all sixteen pending first responses must be pairwise disjoint. Any shared mask would serve both branches and give a fixed panel of size at most sixteen. More generally, a matching of k disjoint pairs of branches having a common valid follow-up saves at least k questions in the displayed panel bound. This is a finite, computable requirement on a proposed table.

## A stronger result for a left public exit

Suppose X=L_z. Every path of an active **stay or inward** action from the internal pivot to X must first enter the physical a position through T=(0,z). Indeed, the only public a rules with negative motion have destination z, and a hidden stay or inward action cannot take that leftward step. The same statement holds for the extra O_z, whose internal pivot jumps immediately to T. Starting from T in the public graph cut at both hidden pivots, there are four possibilities. If T halts or cycles before reaching a pivot or exit, no internal trajectory can exit. If it reaches u₁ first, an internal trajectory returning to its own pivot cannot exit. If it reaches u₀ first, an exiting internal trajectory has the same exit as the physical pivot. In all three cases the endpoint bin (0,X) is absent and the bound is 13.

In the remaining case the cut path from T exits publicly at X. It must first follow a nonempty stationary a chain of state names C_z beginning with z, then take a public negative rule directly at the physical end. A first step to the right before exit would force the path to come back through T and cycle. The chain avoids q. Whenever E₁=X, the internal path visits every state of C_z. A first mask hitting C_z therefore forces h₁=1 in both E₁=X bins, leaving at most 2·2+2·4=12 pending first responses. Again f≤13.

It remains to consider a successful first mask omitting both q and C_z. The outward action O_z and the stay A_z=(z,0) give (X,X) endpoints. Their internal positive sets both equal C_z. Their physical positive sets are respectively empty and C_z. They fall in the same first block and any separating second mask must hit C_z. For such a mask every action in that block has h₁=1, since E₁=X. Only the single physical bit can vary. The block therefore consists of exactly O_z and A_z. A single second query {q,z} resolves *both* this block and the mandatory halt/(q,0) block. They have different endpoints. This saves one preselected question and proves f≤16. Moreover every stay (r,0) with r in C_z lies in that same first block, because its physical path is a suffix of C_z and its internal path covers C_z. Full identifiability forces |C_z|=1. Thus any sharp left-exit instance with s≥14 must have the public rule δ(a,z)=(z,−1).

## Full-packet checks and four-bin counterexamples

Two explicit five-state machines below show that all four endpoint bins really can occur together with D=1, full identifiability and (f,d)=(5,2). Zero codes denote a missing instruction, the hidden slot a₀ is left vacant, and (r,d) has code 3r+2+d. These examples invalidate a proposed universal reduction to three endpoint bins. The endpoint counts below include halt and the active O_z, when present.

| Only public exit | Public a row | Public b row | Active bins (00,01,10,11) |
|---|---|---|---|
| L₂ | 0,11,7,9,5 | 4,8,13,7,11 | 4,2,4,2 |
| R₃ | 0,11,3,9,11 | 12,12,0,12,8 | 3,2,4,2 |

Run `python -B check_upper.py` and compare with `checked.json`. All accepting sets and hidden actions of both tables and the R46 nine-state single-R₃ example are evaluated, giving 15,360 actual packets. Each is checked with the R37 verifier and decoded against the R43 signature. For every possible first mask the test intersects the separating-mask sets of all pairs inside each first-response block, obtaining all legal roots and all their valid second questions. The five-state machines' complete sets of 41,449 fixed panels of size below five are challenged individually for each table. The left example has two legal roots, both realizing the shared secondary probe {0,2}. The five-state right example has one legal root. For the retained nine-state machine, 4 is the unique legal root mask. Its bins including halt have sizes 6,7,6, and this root has nine pending responses. The R46 fixed lower certificate for the nine-state machine is retained in the parent source.

The universal estimates above follow from decision trees and trajectories. The finite examples and replay test the use of the native observation and the attainability of four bins, without deciding whether sixteen or seventeen is attained.
