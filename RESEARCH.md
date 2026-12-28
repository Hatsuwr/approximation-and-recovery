# Research record

[Overview](README.md) · [Column selection](guides/columns.md) · [Attention](guides/attention.md) · [Certification](guides/matrices.md) · [Orbit records](guides/orbits.md) · [Graphs](guides/graphs.md)

**David LaPierre** · [ORCID 0009-0008-7307-922X](https://orcid.org/0009-0008-7307-922X) · Edition of 28 December 2026

This index links nine papers by David LaPierre. The links identify the first edition of each work (v1.0.0). Cite the individual paper for its theorems and include the version when referring to checks or formal proofs. The release tags identify the files and imply no journal publication or peer review.

## Column selection

### Pivot counts for randomly pivoted Cholesky

David LaPierre (2026), proof version 1.0.0. [Release and downloads](https://github.com/Hatsuwr/rpcholesky-pivot-counts/releases/tag/v1.0.0) · [Guide](guides/columns.md#sequential-pivots) · [Citation file](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/PROVENANCE.md)

The algorithm and earlier bounds are due to [Chen, Epperly, Tropp and Webber](https://arxiv.org/abs/2207.06503) and subsequent work. Ezzeri Esa established the linear order for expected trace and supplied the formalization on which the later project builds. The release records the roles of Divan and Gilles, Epperly, Guruswami and Sinop, Osinsky and others. See its verification guide for the exact Lean statements and separate numerical checks.

### Sharp trace bounds for column selection and two-spike spectra

David LaPierre (2026), proof version 1.0.0. [Release and downloads](https://github.com/Hatsuwr/column-selection-trace-bounds/releases/tag/v1.0.0) · [Guide](guides/columns.md#best-columns) · [Citation file](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/PROVENANCE.md)

The volume upper bound is background. [Alexander Osinsky](https://doi.org/10.1134/S0965542523110167) supplied the pseudoinverse reduction and a repeated real example. For two spikes, the written proof uses the second-moment estimate in equation (2.8) of [Yuri Nesterenko's paper](https://arxiv.org/abs/2604.24087), adapting it to regularized trace and the real case. The formal proof uses a separate averaging argument. The two column papers share a simultaneous lower-bound construction.

## Seven companion papers

All seven papers include written proofs and targeted Lean supplements. The query and cache papers share a measurement protocol. The cache paper also includes a device study. See the [formal proof guide](#formal-proof-guide) for coverage and limits.

| Paper and guide | Where to look |
|---|---|
| [Sharp dimension bounds for continuous and linear softmax attention sketches](https://github.com/Hatsuwr/softmax-query-dimension/releases/tag/v1.0.0) · [Guide](guides/attention.md#query-dimension) · [Citation file](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/PROVENANCE.md) | Theorems 8 and 10 give the exact cost of losing one measurement. Section 5.5 and Example 15 compare raw scores, normalized weights and fixed ratios. Lemma 19 inverts signed moments. Theorem 20 bounds the precision for an additive margin above a proved upper bound. The exact intermediate optimum remains open. |
| [Error certificates for kernel summaries and quantized attention caches](https://github.com/Hatsuwr/attention-cache-certificates/releases/tag/v1.0.0) · [Guide](guides/attention.md#cache-certificates) · [Citation file](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/PROVENANCE.md) | Section 2.1 connects the query lower bound to pivot projections. Proposition 5 gives the signed pair test and its exactness under free shared biases. Proposition 6 gives the sharp relaxed mixing factor. Sections 4 and 5 use separate measurement protocols. |
| [Choosing decoded values for softmax attention](https://github.com/Hatsuwr/softmax-value-selection/releases/tag/v1.0.0) · [Guide](guides/attention.md#choosing-decoded-values) · [Citation file](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/PROVENANCE.md) | Section 1 compares three visibility rules. Proposition 2 and Theorem 3 treat continuous calibration. Theorem 4 uses rational pair odds. Theorem 5 shows binary hardness under one full mask with zero bias. Theorems 7 and 8 compare growing precision and fixed inputs. |
| [Orthogonal representations and colorable subgraphs of perfect graphs](https://github.com/Hatsuwr/orthogonal-graph-representations/releases/tag/v1.0.0) · [Guide](guides/graphs.md#projection-and-coloring) · [Citation file](https://github.com/Hatsuwr/orthogonal-graph-representations/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/orthogonal-graph-representations/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/orthogonal-graph-representations/blob/v1.0.0/PROVENANCE.md) | Theorem 1 gives the two-budget law. Theorems 16 and 17 study prescribed edge probabilities. Section 10.2 treats odd antiholes. Section 11 gives the tail identity and Proposition 19 studies the rank cap. Appendix B gives the weighted cycle bound. |
| [Minimax risk for low-rank matrix certification under a diagonal response requirement](https://github.com/Hatsuwr/diagonal-matrix-certification/releases/tag/v1.0.0) · [Guide](guides/matrices.md#the-diagonal-reference) · [Citation file](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/PROVENANCE.md) | Theorem 2 handles adaptive procedures. Theorem 10 gives the sharp tolerance interval under mandatory correct service. Corollary 11 converts risk into a hard cost. Section 6 treats one unread real pair. Section 7 gives optimal phase laws and Proposition 19 transfers the matrix problem to the circle. Section 8 treats issuance alone. |
| [Low-rank recovery with required coverage from column and entry queries](https://github.com/Hatsuwr/low-rank-query-coverage/releases/tag/v1.0.0) · [Guide](guides/matrices.md#every-low-rank-input) · [Citation file](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/PROVENANCE.md) | Theorems 4 and 6 give the adaptive thresholds. Theorem 7 and Corollary 8 cover joint service. Proposition 9 bounds the probability of seeing only prescribed zeros. Theorems 14–16 treat rank-two designs. Sections 5.6 and 5.7 identify the worst split and solve the finite cut budgets. |
| [Orbit records and transport under a lower bound on arc mass](https://github.com/Hatsuwr/orbit-records-and-transport/releases/tag/v1.0.0) · [Guide](guides/orbits.md#from-a-missed-pair-to-a-circle) · [Citation file](https://github.com/Hatsuwr/orbit-records-and-transport/blob/v1.0.0/CITATION.cff) · [Proof scope](https://github.com/Hatsuwr/orbit-records-and-transport/blob/v1.0.0/VERIFICATION_STATUS.md) · [Contributions](https://github.com/Hatsuwr/orbit-records-and-transport/blob/v1.0.0/PROVENANCE.md) | Theorem 1 gives the record hull. Theorem 4 tests finite attainment. Theorems 13–15 classify rational contact laws. Corollary 16 counts gaps. Section 9 gives sharp stability scales, programs and endpoints. Section 10 computes the three-pair example. |

## Formal proof guide

Each supplement identifies the specific Lean declarations and their assumptions. For each of the seven companion papers, the verification workflow rebuilds the Lean project and compares the selected types and axiom reports with the release. In particular, checking a discrete reduction leaves the analytic estimates and complexity argument to be proved separately. The scope below follows the individual project records.

### [Information in a query](guides/attention.md#recovering-signed-moments)

A linear map of the softmax response gives a bound at every scale. Its best large-scale error is half the Gelfand width of the ℓ₁ ball in ℓ∞. This sharp limit assumes that the measurements are linear in the response. The unrestricted intermediate-dimension problem remains open.

Lean 4.37.1 verifies the two constrained paths in Lemma 12 through the comparison of the original logit expressions. For Lemma 19 it proves signed inversion on the separated grid, Lipschitz stability and the sparse list guarantees. Selection of the minimizing profiles, the other cases, the complete minimax result, the final decoder and the bit and time bounds remain written.

### [Certificates for attention caches](guides/attention.md#cache-certificates)

Lean verifies the signed pair criterion of Proposition 5, including necessity for free shared biases. The sharp mixing bound has a written proof. The experiments test particular formats and the displacement guard. [Formal statement and proof](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/lean/P13Cache/Softmax.lean).

### [Choosing stored values](guides/attention.md#choosing-decoded-values)

The code checks examples of calibration and cancellation. With fixed alphabets the approximation factors for assignments and two-sided estimates have different orders. The general fixed positive radius and norm extension uses written arguments.

Lean 4.37.1 checks the two-coordinate reductions and selected scalar error estimates. For Theorem 8 it proves the four-row exponential gap and decoding under the splitting hypotheses, the path energy bounds and the greedy estimate under feature assumptions. The tensor construction, isolation argument, nonlinear transfer for the paths, hardness source and complexity analysis remain outside Lean.

### [Certification from a diagonal](guides/matrices.md#near-optimal-phase-laws)

With two unread columns and a uniform diagonal, equal ranks give positive arc fractions below 1/6. For target rank n−2, allowing output rank at least n−1 fills the range from 1/6 up to, but excluding, 1/2. For example n = 3 at zero tolerance with target rank one and output rank two gives complex risk 5ρ/18. The paper also characterizes optimal complex outputs and transfers the finite-action formula.

Lean verifies the sharp equality ranges and strict converse in Theorem 10, the cost in Corollary 11, mixed-budget lower bounds and the one-miss reduction, and the phase criterion in Corollary 18. The quantitative gain estimate and two-way transfer have written proofs. The project also covers the compact game, countable tests, zero-tolerance obstructions and equal-rank two-coordinate bounds. The full zero-tolerance formula, detector and its cost rely on written arguments. The optimal output classification, support bounds and general issuance-only analysis use written proofs.

### [Arc mass and transport](guides/orbits.md#the-record-hull)

The written proofs characterize the concave envelope and its contact laws. A prescribed number of phase distributions may fail to reach that envelope. The [three-pair calculation](guides/orbits.md#three-pairs-at-seven-fifteenths) gives a gap of 2/1575 of a turn.

Lean 4.37.1 checks the Dirichlet approximation step and centered sums. Under the comparison and budget hypotheses it proves the 7/12 estimate used in Theorem 17 and the rational linear bound in Corollary 19. The sharp 1/8 and 1/2 constants, the general record hull, classification, endpoint proofs and finite programs rely on written arguments. The Python checks cover finite cases. The [diagonal paper](guides/matrices.md#near-optimal-phase-laws) gives the matrix reduction.

### [Orthogonality and coloring](guides/graphs.md#the-even-cycle-bound)

On six vertices the simultaneous clique bounds allow marginals that no mixture of legal two-color choices and complements can realize. A single Chvátal–Gomory cut separates them. The example extends to any two color budgets of at least two. The projection marginals still admit the rounding of Theorem 1.

Lean 4.37.1 verifies selected rounding, obstruction and witness results. It proves the unweighted cycle bound for finite positive contractions and for orthogonal projections over either field and verifies the attaining frame in dimension four. The weighted extension, spectral proof, rigidity, faithful constructions, dimension thresholds, full optimization and spectral application remain written.

### [Recovery across a family](guides/matrices.md#one-real-design-for-every-budget)

For real rank at most two, positive diagonal, N ≥ 5 and k ≥ 2 preselected columns, a complete bipartite cut is optimal at every cut budget in the nonadaptive model. For positive loss with a maximizing split of size at least three, the padded graph is unique up to labels. At intermediate budgets the adjacent cuts bound the optimum within L/N + (L/N)², with L = 1 + log₂ N. Exact formulas for all intermediate budgets remain open.

Lean 4.37.1 verifies the finite comparisons of Theorem 15, the four- and five-vertex estimates, the independent-sample inequality with edit penalty on finite weighted graphs for large tests, and the stopping and active-size comparisons. The measurable extension, transfer to samples without replacement, coverage formulas, stability, the six-vertex certificates, finite cut optimality and uniqueness, the adjacent cut bracket and relative limits remain written. Lean also verifies the zero-observation bounds of Proposition 9 for finite adaptive rules and their sharpness in a two-batch model for low-rank coverage alone, without a budget. The joint-service interval has a written proof.

## Credit and verification

David LaPierre directed the research. AI systems collaborated through Nousphere on derivations, counterexamples, implementation, writing and independent checks. Each of the nine projects has a separate contribution record linked above. Codex prepared these reading guides and the [finite examples](checks/README.md). The guides state which claims use the earlier results and which share only techniques or data.

The two column-selection projects retain their original pinned dependencies and license terms. See the [pivot project](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/LICENSE_SCOPE.md) and the [column project](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/LICENSE_SCOPE.md). The [worked examples](checks/README.md) are finite calculations. Consult the proofs for the general results.
