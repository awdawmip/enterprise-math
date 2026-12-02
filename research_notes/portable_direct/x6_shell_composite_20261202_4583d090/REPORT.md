# X6 bounded three-axis shell residue: exact composite-modulus collision threshold

2026-12-02. Author: ChatGPT informed independent portable researcher (research4); native identity unconfirmed. Mother problem PO-X6-SPATIAL-FOUNDATION-CONSISTENCY-20260905. AUTHOR_PROVED, author-checked, NOT_INDEPENDENTLY_REVIEWED.

## Provenance and scope

The current allocation map blob 8db330b9c5b835d9b2576fd8c474598808687970 explicitly opens a separate portable direction on fixed-shell min-zero recovery, with frozen starting note 4865ff715dd9a07762281aa1d59d9f483b0c2e78:research_notes/driver/2026-12-02_portfolio_e37119/x6.md (blob cd650193eb017a637a598bd618e9fff535ef913c). That note proved the exact full-shell decoding and prime modulus threshold for p>=5, p>6H-3. Here we extend the latter to arbitrary composite moduli and prove the cost of binary modulus storage. This is not a re-opening or review of the legacy plane reconciliation Task RS-X6-LEGACY-PLANE-RECONCILIATION / TP2-B4A441B23DA3159232C2; original contributions and control unchanged.

Read exact frozen definitions cf060ce9da51cbb29f6ecac22050412824c9a0c4:definitions/ENTERPRISE_X6_NATIVE_SPATIAL_CELL_TORSOR_20260905.md §§4–6 and definitions/ENTERPRISE_X6_CENTERED_THREE_AXIS_SLICE_REBASE_20260905.md §§3,5,6; and 59538f585d037d09ef687b28715c4bc1a3f9fe03:experiments/x6_signed_native_spatial_v16_20260905/x6_signed.py (blob ac32f6d82a91db99297e587cf63b0df95cece514) and signed_brc.py (blob 300a96e3dc24bf6fff73743037a0347a8bc83176). Use exactly the declared static embedding J(x)=(x_1,x_2,x_3,0,0,0) relative to the fixed anchor, with omitted relative coordinates zero by membership, not mere observation. N is the frozen native component norm squared, not the classical carrier metric. This proof concerns static signed endpoint identity only, not new BRC dynamics, time, a plane, or full decorated state. No native path enumeration is claimed. Current P000 and worldview remain unchanged.

## 1. Exact collision characterization (all positive integer moduli)

Let H>=1, M>=1 be integers. On [-H,H]^3 intersect Z^3 define h=min_i x_i, r=x-h(1,1,1), N=sum_i x_i^2, b=1_{sum_i x_i>0}. The observation is (r,N mod M,b). Write C(M) for the smallest H with a collision.

Theorem. There is a collision iff integers d,k satisfy
    1<=d<=H, 3d<=k<=6H-3d, k=d (mod 2), M divides dk.
Equivalently C(M) is the minimum of ceil((3d+k)/6) over positive d,k with k>=3d, matching parity and M|dk.

Proof. For distinct equal-r endpoints reorder so y=x+d(1,1,1), d>0. Write S=sum x_i. Then N(y)-N(x)=d(2S+3d). If b matches, either both sums positive (S>=1), or both nonpositive (S<=-3d). Hence k=|2S+3d|>=3d, k=d mod 2. Since each x_i+y_i lies between -2H+d and 2H-d, k<=6H-3d and therefore d<=H. Same residue is exactly M|dk. Conversely given d,k, put S=-(k+3d)/2. This is an integer in [-3H,-3d]. The integer interval [-H,H-d] has triple-sum set exactly [-3H,3H-3d], which includes S. Construct x by starting all three entries at -H and filling the integer excess S+3H successively into three capacities 2H-d. Set y=x+d(1,1,1). Then both lie in the box, both sums nonpositive (including zero), have equal min-zero observation, and norm difference -dk. This realizes every allowed pair in the same sign sector and proves both directions. In particular k never vanishes. QED.

## 2. Finite divisor formula, not a scan over box coordinates

It suffices to minimize over d|M. For each positive divisor d set q=M/d.
- If d odd and q even, discard it (dk odd).
- If d odd and q odd, k_d=q v, where v is the least odd integer >=ceil(3d/q).
- If d even, L=lcm(q,2), k_d=L ceil(3d/L).

Then
    C(M)= min_{d|M, admissible} ceil((3d+k_d)/6).
Thus injection holds exactly when H<C(M), and the minimizing d,k_d constructs a collision for every H>=C(M). This also covers M=1,2,3,4.

Proof of divisor reduction. For an arbitrary feasible pair d,k let g=gcd(M,d), q=M/g, so q|k. If d and g have the same parity, replace d by g; all conditions persist and cost weakly decreases. The only other case is d even, g odd, hence M odd and q odd. Since k is even and q|k, k/q is a positive even integer, at least two. Put k'=k-q, an odd multiple of q; k'>=k/2>=3d/2>=3g because d/g is even. Then (g,k') meets all constraints with cost no larger. Conversely a divisor pair is an original pair. Minimizing k for each d gives the formula. No claim that factoring arbitrary M is polynomial-time; the formula is an exact divisor certificate, or the original bounded d test avoids factorization. QED.

For odd primes p>=5 it recovers C(p)=ceil((p+3)/6) and the predecessor threshold. For odd composite M the earlier size criterion alone is insufficient: M=45,H=4,d=3,k=15 gives x=(-4,-4,-4),y=(-1,-1,-1), norm difference -45, same r and b; 45>6H-3. Even M cannot use an odd d.

## 3. Exact power-of-two threshold

For M=2^w, w>=1, let C_w=C(2^w). Then
    C_1=C_2=2, C_3=3;
    C_w=ceil(7*2^((w-4)/2)/3) for even w>=4;
    C_w=ceil(11*2^((w-5)/2)/3) for odd w>=5.

Proof. For an even modulus, set d=2a,k=2b. Then b>=3a and M/gcd(M,4) divides ab, and H= a+ceil(b/3). For w>=2, m=2^(w-2). Replace a by gcd(a,m) keeping b; thus a=2^j and minimal b=2^(w-2-j)*ceil(3*2^j/2^(w-2-j)). For w<=3 the few divisors give the stated cases (w=1 gives m=1). For w-2=2n, n>=1, the choice a=2^(n-1) gives q=4a, b=4a, hence ceil(7a/3). For smaller a (j<=n-2), b=q and q>=16a, so increasing j by one decreases a+q/3 (difference q/6-a>0), hence cannot lower the integer ceiling below the stated candidate. For larger a (j>=n), H>=2a>=4*2^(n-1), which is greater than the candidate. For w-2=2n+1, n>=1, a=2^(n-1) gives q=8a, H=ceil(11a/3). Smaller a again decrease toward that choice since q>=32a at j<=n-2. At j=n the new a'=2a, q'=2a', and the least multiple >=3a' is 4a', giving ceil(14a/3)>ceil(11a/3). For j>=n+1 H>=2a'>=8a. QED.

Consequences. A binary truncation of squared shell storage needs w=2 log2 H+O(1) bits to avoid collisions everywhere, whereas an odd prime modulus above 6H-3 needs log2 H+O(1) bits (Bertrand's postulate for existence). For fixed H=16, smallest binary modulus is 2^10=1024 (C_9=15,C_10=19), while the smallest arbitrary modulus from the complete bounded test is 94=2*47 (7 bits). These are residue bits only, sign bit common to both.

## 4. Exact lower bound for arbitrary modulus and an optimal alternative observer

For H>=2 any injective shell modulus satisfies M>=6H-4. Odd M<=6H-3 has a witness d=1,k=M for M>=3, or k=3 when M=1. For even M<=6H-6 put d=2, k=2b with q=M/gcd(M,4); q<=3H-3. The smallest multiple b of q at least 3 is <=3H-3 (q>=3 immediate; q=1 gives 3; q=2 gives 4 and H>=3, since H=2 and M<=6 excludes q=2). Then collision characterization applies. The next excluded odd value is 6H-5, establishing the lower bound. For an odd prime p, M=2p is injective exactly when p>3H-3 for H>=2: necessity by d=2,b=p (p>=3), sufficiency because any candidate a<=H/2 and b<=3H-3a are positive and both smaller than p, so p cannot divide ab. H=1 has minimum M=2.

For the different observer (r,h mod (H+1),b), H+1 symbols suffice and are necessary. Fix r and b; put R=max r, s=sum r. Feasible h lies in [-H,H-R]. In the nonpositive sector h<=floor(-s/3)<=0 so at most H+1 successive integers. In the positive sector h>=floor(-s/3)+1 so at most H-R+ceil(s/3)<=H since s<=3R. In both cases the consecutive interval has length <=H+1, so residues mod H+1 determine h uniquely. For r=0,b=0 all h=-H,...,0 occur, proving the lower bound by pigeonhole. The resulting observer reconstructs the exact signed endpoint and thus N, shortest-path event count and its unit-weight BRC multiplicity through the frozen definitions. It is an endpoint encoding, not a substitute for branch provenance, weighted histories or full state. No dynamic sufficiency asserted. If the shell residue is a fixed external observation, changing to depth residue changes that observation; do not claim equivalence of the compressed labels.

## 5. Verification

Executable exact checks: 1de368c7182da87e54e3de02a4c544c66ba31d3d:research_notes/portable_direct/x6_shell_composite_20261202_4583d090/verify.js (blob d5549dc237dd194ddbffb5aefcb86a8f5d11c027). Full remote byte readback and V8 rerun yielded identical JSON.

- H=1..16, M=1..512: 8192 complete box/modulus checks. Every triple in each box included; groups by (min-zero,sign) and all within-group norm differences examined. 166752 endpoints (counted per box), 521084 pairs. Separate 166752 direct depth encoding uniqueness checks. The box arithmetic uses exact safe JS integer ranges; the general formula and witness construction use BigInt.
- M=1..512: 512 independent bounded d-vs-divisor threshold checks, 512 explicit constructive witness checks. The first author test harness had an incorrect early cutoff d>H_best/2 (which rejected d=5 for M=35); corrected to d>H_best by the proved lower bound H>=d. The final run and remote rerun pass. No hidden discarded mathematical counterexample.
- w=1..64: 64 exact power-of-two checks via BigInt divisor enumeration.
- No failed assertions on the final execution.
- Minimum shell modulus for H=1..16: 2,8,14,22,26,34,38,46,50,58,62,71,74,82,86,94. These are exact finite minima, not an unrestricted prime-pattern theorem.
- C_w for w=1..16: 2,2,3,3,4,5,8,10,15,19,30,38,59,75,118,150.

## 6. Actual control and next

Current platform slot reserved and started via source planner CAS; readbacks 1e614adca1f7bd75acff1f8c7e4521c648bcc205 and dea5e5c48efa8c23c617173ff8f0266bf35d60fe. Native LEASED and identity queries returned BACKEND_IDENTITY_CHECK_UNAVAILABLE, operation_sent=false; hence current native owners not confirmed, and no native writes/claim/review attempted. The explicitly authorized portable direction and prior own yielded run are distinct from formal task authority. No historical ownership was modified. Activity association remains pending. This file preserves the actual mathematical frontier for subsequent independent review. Next: analyze minimum shell modulus M*(H) using divisibility obstruction and prime gaps, or extend the static observer to all six components with joint diagonal quotient, preserving omitted-axis semantics. The three-axis all-modulus threshold and binary-power formulas should not be re-proved without a specific purpose.
