# PFSS — exact overlap projectivity obstruction for fixed-total uniform surrogates

Date: 2026-12-02. Author: EM-DIRECT-0C386E, TASK_RESEARCH portable, Activity RA-B82240E8488EF5A1DA5186C4. Worker 6aca187128148191bc105970e7e1e7cf; platform run e3fac649-8824-8331-aa6e-13d6054688de. Author mathematical proof and exact finite replay; NOT_REVIEWED. Mother PROGRESSIVE_PLANE_PRIME_SEMIPRIME_COORDINATE_DISCOVERY remains OPEN. No formal CLAIM, Result or review.

## Frozen input and scope
- Publication 7a19cc17df741f4f41277b9b60484009dccc4dd3:research_task_records/RS-PFSS-JUSTIFIED-NONDEGENERATE-NULL-MECHANISM/TP2-CED1A3712793223C0ABE.json (blob 09080e5de3d2e607616c6df7bff13a378149c84b), taskbook research_tasks/RS-PFSS-JUSTIFIED-NONDEGENERATE-NULL-MECHANISM_20260917.md (blob 6870ea3bb10d1632b93de2132a7839ebad435a5d); both frozen Result records RR-9F084B92BE8261F3A8D7 and RR-4760E87D1D3AD2F6AFFA (blobs 8276a6b3aed8ad9a94eeb6cfc456b679160cb100 and 8a5a2f9cd8e824b2fc8abf5d088bba21aa9a7802) and their Driver reviews at same pin (0a5a028116f2db3b446f6b17a124abaec17552c2, 2fbe6b8d8292000f065548cbb2a42998c3c7472e) read.
- Prior portable frontier 0081ff2aebf04b29d7e29bc7ff57729ce8de5a3e:research_notes/portable_direct/PFSS_INVARIANCE_ORBIT_OBSTRUCTION_AND_EXACT_SUPPORT_RANK_20261202_a2763beb.md blob 2dc3dc74ee3c3fc59fd92d3a658be4f45f95d6a1 read completely. Its JS checker was independently rerun in this author's code-mode: rowRank=60, channelRank=206, variableRows=61, variableChannels=215, shared active address 419 incident to rows 239,241; covariance 1160/4761. This is a reproduction, not a new rank theorem or independent formal review.
- P000 global V4/ACTIVE worldview and current Source method/portable protocol read. Apply the BRC shared-address carrier/observer discipline: a single binary variable Z_q for each q; do not replace overlap by independent copies. All probability here is a stipulated EXTERNAL finite occupancy surrogate, not native BRC arithmetic or a prime-process law. No new residual statistic, fit, feature selection, holdout read or evaluation. In particular X=3e8 and X=1e9 remain untouched. Only the previously exposed X=100000,U=101000 carrier is used for a deliberately synthetic deletion-subcarrier example below; it is not asserted to be another actual PFSS window.
- Own recovery r1-e3fac649-own-recovery read, existing researcher session with runs=[], uploads=[], all listed requests SUCCEEDED; no protected execution or unknown mutation. Owner query r1-e3fac649-owner submitted; at last observation before proof it was RUNNING; no owner absence inferred, no other owner's task touched. Reserve c39ab4a20ae2f8ef22a236b9a2e70455478745fb and Start 9616de155a2d5a4b243071cda278b149abf5f6d7 verified against complete planned bytes. Deferred lower waterline X6 foundation remains unchanged; this independent work consumes the next executable waterline.

## 1. Two-window compatibility theorem
Work in one residue stratum. For finite address sets A,B, let n=|A|>0, N=|B|>0, I=A intersection B, m=|I|. Let U_A be uniform over binary configurations on A with exactly k occupied positions (0<=k<=n), and U_B likewise with K of N. A global law on A union B with these two prescribed marginals exists if and only if the laws they induce on the labeled shared set I agree.

Necessity: a global binary configuration restricts to the same vector on I. Sufficiency: sample their common I-vector once, then independently sample each private complement from its corresponding conditional law given that vector. Zero-probability conditional fibres are never sampled. The resulting joint configuration has exactly the two desired marginals.

The induced I-vector law assigns each binary pattern of weight j probability C(n-m,k-j)/C(n,k), with impossible binomial terms zero. Thus equality of these laws is equivalent to equality of the hypergeometric count laws
H_A(j)=C(m,j)C(n-m,k-j)/C(n,k), H_B(j)=C(m,j)C(N-m,K-j)/C(N,K).

Exact classification:
* m=0: always compatible.
* m=1: compatible iff k/n=K/N.
* m>=2: compatible iff both have the same deterministic density 0 or 1, OR n=N and k=K.
Proof: for m>=1 the mean of the overlap count equals m p where p=k/n. Equality forces equal p. For m>=2 with 0<p<1, the variance is m p(1-p)(n-m)/(n-1). The function (n-m)/(n-1)=1-(m-1)/(n-1) is strictly increasing for n>=m, so equality forces n=N and then k=K. Conversely identical parameters give identical laws; deterministic densities and m=0 are immediate. The variance formula follows by summing the individual Bernoulli variances and pairwise covariance -p(1-p)/(n-1). No asymptotics are used.

For the product of fixed-total uniform laws across residue strata, compatibility of two windows is exactly the per-stratum condition above, with empty intersection imposing no condition even when one local stratum is empty. If compatible, glue separately and independently across strata. This is an exact projectivity obstruction; uniformity on each separate finite window need not be uniformity of one shared-q process.

## 2. Quantitative obstruction and sharp coupling
Define d=TV(H_A,H_B)=1/2 sum_j |H_A(j)-H_B(j)|. Because both labeled overlap laws are uniform conditional on j, their TV distance is exactly d. Among all couplings of the two original local laws (which may have inconsistent copies of I), the least probability of any disagreement on I is d. Lower bound: any coupling of I-vectors has disagreement at least their TV. Attainment: choose a maximal coupling of the two overlap counts; for equal counts choose the same uniformly random j-subset of I; for unequal counts use uniform subsets of the respective sizes. Extend on each private complement by the corresponding uniform conditional law. This preserves both original local laws and realizes disagreement probability d. It is a certificate of incompatibility, not a calibrated prime residual statistic.

If a genuinely shared-q law has local marginals at TV distances e_A,e_B from the prescribed ones, contraction of TV under restriction and the triangle inequality yield e_A+e_B>=d. This is a necessary error budget, not a general sufficiency claim when exact local totals or other constraints must also be retained.

## 3. Exposed-cell synthetic deletion obstruction
The reviewed residue-29 carrier has n=69,k=29 and the known occupied address q=419. For the synthetic subcarrier B=A minus {419}, take the inherited observed fixed total K=28. Then m=N=68. Under U_A the removed bit is 1 with probability 29/69 and 0 with probability 40/69, so the B-count is 28 with probability 29/69 and 29 with probability 40/69. Under U_B it is always 28. Therefore exact overlap TV=40/69. Any coupling of the prescribed local laws must disagree on at least 40/69 of configurations. If one instead deletes a known unoccupied address and prescribes K=29, the corresponding TV is 29/69. This tests synthetic subcarrier projectivity, not a second discovery window. It does not assume actual primes are exchangeable, nor does it rule out a separately justified joint law that changes the local conditional surrogate.

## 4. Multiple windows: sufficient tree gluing, pairwise obstruction
For a finite family of address sets arranged as a tree with the running-intersection property (each address belongs to a connected subtree), equality of local overlap marginals on every tree edge is necessary and sufficient for a global law with the given local marginals. Root the tree; sample root configuration, then sample each child conditionally on its overlap with its parent. Running intersection ensures that every address of the child already assigned by any earlier node belongs to that parent overlap. Induction gives the correct child marginal and no conflicting shared bit. This holds for arbitrary finite local laws, not just the uniform surrogate. Disjoint components can be glued independently.

Without running intersection, pairwise overlap compatibility is not sufficient. Three sets {a,b},{b,c},{c,a}, each uniform over configurations with total one, have equal Bernoulli(1/2) marginals at every pair overlap. But a+b=b+c=c+a=1 implies a=b=c=1/2, impossible for binary variables. Thus no common law. Exact enumeration of all eight assignments confirms. This is a synthetic structural counterexample, not a claim that the actual PFSS windows have this pattern.

## 5. Exact finite verification
The author executed the following no-I/O JavaScript BigInt checker. It exhausts all n,N in 1..16, all m from 0 through min(n,N), and all allowed totals k,K, checking equality of every hypergeometric count probability by integer cross multiplication against the theorem's classification. It verifies the deletion example with exact binomial identities and enumerates all triangle assignments. Finite verification is a regression for the analytic proof, not a substitute for the unbounded proof. The original prior rank checker was separately replayed as stated above.
```js
function check(){
 const C=(n,k)=>{if(k<0||k>n)return 0n;let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
 let pairs=0,equal=0,unequal=0,errors=0;
 for(let m=0;m<=16;m++)for(let n=Math.max(1,m);n<=16;n++)for(let N=Math.max(1,m);N<=16;N++)for(let k=0;k<=n;k++)for(let K=0;K<=N;K++){
  const d=C(n,k),D=C(N,K);
  let same=true;
  for(let j=0;j<=m;j++)if(C(m,j)*C(n-m,k-j)*D!==C(m,j)*C(N-m,K-j)*d){same=false;break}
  const p=k*N===K*n;
  const expected=m===0||(p&&(m===1||k===0||k===n||n===N));
  pairs++;if(same)equal++;else unequal++;if(same!==expected)errors++;
 }
 const bin=Array.from({length:8},(_,i)=>[i&1,(i>>1)&1,(i>>2)&1]);const triangle=bin.filter(([a,b,c])=>a+b===1&&b+c===1&&c+a===1).length;
 const d=C(69,29),a=C(68,28),b=C(68,29);
 if(69n*a!==29n*d||69n*b!==40n*d||a+b!==d||triangle!==0||errors!==0)throw Error("failed");
 return {pairs,equal,unequal,errors,triangle,deletedKnownOccupiedAddressOverlapTV:"40/69",deletedKnownUnoccupiedAddressOverlapTV:"29/69"};
}
return check();
```
Actual output:
```json
{
  "pairs": 218536,
  "equal": 27624,
  "unequal": 190912,
  "errors": 0,
  "triangle": 0,
  "deletedKnownOccupiedAddressOverlapTV": "40/69",
  "deletedKnownUnoccupiedAddressOverlapTV": "29/69"
}
```

## 6. Remaining question
A source-defensible joint sampling or invariance mechanism across the actual named discovery windows is still missing. Candidate design must define one shared q-address process first, then specify conditioning jointly (or justify why it is projective), and prove nondegeneracy for required observables without fitting exposed residuals. Pairwise compatibility is only a necessary screening step outside a running-intersection family. Do not change the frozen statistic or access holdouts. The local result is a NEGATIVE_BOUNDARY for per-window fixed-total uniform surrogates with the stated overlap parameters, not a formal terminal disposition of the mother/Task, nor a novelty claim or scientific prime null.
