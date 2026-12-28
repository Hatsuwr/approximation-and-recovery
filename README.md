# Approximation, information and recovery

**David LaPierre** · [ORCID](https://orcid.org/0009-0008-7307-922X) · [Nine papers](#column-selection) · [Proof coverage](RESEARCH.md#formal-proof-guide) · [Research record](RESEARCH.md) · [Worked examples](checks/examples.py)

Suppose you can read only a few columns of a large matrix. A good subset might exist. Can you find one without seeing the whole matrix? Can you tell from the entries you read whether it is safe to return an answer?

These nine papers study extremal approximation and representation. The common question is how a restriction on what we see, keep or return affects the best guarantee. A procedure might know the whole matrix but have to keep actual columns. Another might see only a few entries and have to decide whether to answer.

![Nine connected questions, from two ways to select columns to stored attention, value choice, query dimension, matrix certification, graphs, recovery and circle transport](assets/research-map.svg)

## Three reading routes

- **Attention.** Start with [information in the query](guides/attention.md#query-dimension). Then [test a stored cache](guides/attention.md#cache-certificates) or [choose its stored values](guides/attention.md#choosing-decoded-values). The two column bounds help certify kernel summaries.
- **Matrices.** Start with [what observed zeros permit](guides/graphs.md#observed-zeros). Compare the duty to answer at [a diagonal reference](guides/matrices.md#the-diagonal-reference) with the duty to serve [every low-rank input](guides/matrices.md#every-low-rank-input). The difference is visible on three coordinates.
- **Circle geometry.** Start directly with [arc mass and orbit records](guides/orbits.md#the-record-hull). For the matrix application, see the [transfer from a missed pair](guides/matrices.md#near-optimal-phase-laws) and [what changes under exact recovery](guides/orbits.md#exact-recovery-on-low-rank-inputs).

## Start with a concrete example

Take a three-by-three matrix with ones on the diagonal. The only off-diagonal correlation is 2/3 between the first two coordinates. Keep two columns.

- **The best subset** keeps the third column and either of the first two. Its residual trace is 5/9.
- **Sequential random pivots** sometimes choose the correlated pair. This happens with probability 5/21, leaves residual trace 1 and raises the mean trace to 125/189.
- **Certification** asks a different question. What can a procedure promise on *every* matrix compatible with its replies, given that it must answer on specified inputs?

[Work through the arithmetic](guides/columns.md#three-rows) or run `python -I -B -S checks/examples.py`. The script uses the Python standard library.

## Column selection

| Question | Paper and resources |
|---|---|
| How many sequential, diagonal-proportional pivots suffice in expectation or in one run? | [Pivot counts for randomly pivoted Cholesky](https://github.com/Hatsuwr/rpcholesky-pivot-counts/releases/tag/v1.0.0) · [Guide](guides/columns.md#sequential-pivots) · [PDF](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/VERIFICATION_STATUS.md) |
| If all entries are visible, how good can the best subset be? | [Sharp trace bounds for column selection and two-spike spectra](https://github.com/Hatsuwr/column-selection-trace-bounds/releases/tag/v1.0.0) · [Guide](guides/columns.md#best-columns) · [PDF](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/VERIFICATION_STATUS.md) |

The two papers share a construction that defeats every subset of a given size. The first uses it to bound a random algorithm. The second studies the best possible choice, including the effect of the eigenvectors.

At rank 100 and tolerance 0.1, the sufficient counts before dimension caps are **1,099** with full visibility, **1,575** for expected error under sequential pivots and **2,114** for a sequential run with at least 99.9% success. These [three guarantees](guides/columns.md#one-benchmark-three-guarantees) address different questions. Their ratios cannot predict speedup.

## Seven companion papers

Each title links to the paper’s versioned release. The guides explain how the results fit together. The [research record](RESEARCH.md) distinguishes written proofs, formal verification and measurements.

| Paper and resources | Central question or result |
|---|---|
| [Sharp dimension bounds for continuous and linear softmax attention sketches](https://github.com/Hatsuwr/softmax-query-dimension/releases/tag/v1.0.0) · [Guide](guides/attention.md#query-dimension) · [PDF](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/VERIFICATION_STATUS.md) | How much of a query must be sent? Sharp results for dropping one measurement, and finite codes for intermediate dimensions. |
| [Error certificates for kernel summaries and quantized attention caches](https://github.com/Hatsuwr/attention-cache-certificates/releases/tag/v1.0.0) · [Guide](guides/attention.md#cache-certificates) · [PDF](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/VERIFICATION_STATUS.md) | Can a supplied cache answer every query in a specified family? Error tests for kernels, tokens and mixed blocks, with measured costs. |
| [Choosing decoded values for softmax attention](https://github.com/Hatsuwr/softmax-value-selection/releases/tag/v1.0.0) · [Guide](guides/attention.md#choosing-decoded-values) · [PDF](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/VERIFICATION_STATUS.md) | Can the stored values be chosen efficiently? Continuous calibration, finite lists, binary balancing and the cost of precision. |
| [Orthogonal representations and colorable subgraphs of perfect graphs](https://github.com/Hatsuwr/orthogonal-graph-representations/releases/tag/v1.0.0) · [Guide](guides/graphs.md#projection-and-coloring) · [PDF](https://github.com/Hatsuwr/orthogonal-graph-representations/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/orthogonal-graph-representations/blob/v1.0.0/VERIFICATION_STATUS.md) | A coloring law with two color budgets for incomparability graphs. On even cycles a sharp test measures when prescribed edge probabilities violate a weighted path inequality. |
| [Minimax risk for low-rank matrix certification under a diagonal response requirement](https://github.com/Hatsuwr/diagonal-matrix-certification/releases/tag/v1.0.0) · [Guide](guides/matrices.md#the-diagonal-reference) · [PDF](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/VERIFICATION_STATUS.md) | When must every unread pair count against us? The exact tolerance interval for the risk formula, and the choices that improve it beyond the interval. |
| [Low-rank recovery with required coverage from column and entry queries](https://github.com/Hatsuwr/low-rank-query-coverage/releases/tag/v1.0.0) · [Guide](guides/matrices.md#every-low-rank-input) · [PDF](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/VERIFICATION_STATUS.md) | Which observations ensure recovery? In real rank two, cuts give exact optima at cut budgets from order five onward with at least two preselected columns and explicit bounds between them. |
| [Orbit records and transport under a lower bound on arc mass](https://github.com/Hatsuwr/orbit-records-and-transport/releases/tag/v1.0.0) · [Guide](guides/orbits.md#from-a-missed-pair-to-a-circle) · [PDF](https://github.com/Hatsuwr/orbit-records-and-transport/blob/v1.0.0/paper/v1/main.pdf) · [Proof scope](https://github.com/Hatsuwr/orbit-records-and-transport/blob/v1.0.0/VERIFICATION_STATUS.md) | How far can a law with near-uniform arc coverage move from rotational symmetry? The exact envelope, contact laws and quantitative stability. |

## Four comparisons

1. [Twelve, thirteen or twenty-four keys](guides/attention.md#keeping-original-keys). Compare raw and normalized scores with the same decoder freedom. Then keep the raw scores and restrict the decoder.
2. [One bank, three visibility rules](guides/attention.md#which-rows-are-visible). Four values can be rounded to bits with zero error when all rows are visible. Requiring every prefix costs 1/8 and requiring every subset costs 1/4.
3. [The price of an unread pair](guides/matrices.md#the-price-of-an-unread-pair). On five coordinates, six of ten pairs suffice for a risk of 2/5 in the stated model. A [second obligation](guides/matrices.md#both-duties) adds a recovery threshold.
4. [A distance gap at seven fifteenths](guides/orbits.md#three-pairs-at-seven-fifteenths). A shortage of rows can reduce attainable transport by 2/1575 of a turn. This number measures distance, distinct from a failure probability.

[Definitions and notation](guides/columns.md#shared-notation) · [Evidence, credits and citations](RESEARCH.md) · [Exact checks](checks/README.md)

## More worked examples

- [Twelve coordinates and a false certificate](guides/graphs.md#the-twelve-coordinate-example). A coloring can underestimate the projection capture even on a perfect graph.
- [The same observations under three duties](guides/matrices.md#one-column-two-answers). Changing which inputs must receive an answer changes the real risk between 1/6 and zero.
- [A gap of one and odds of nine](guides/attention.md#choosing-decoded-values). Two values can improve while the same adjustment fails in a bank of three.
- [A path with two colors](guides/graphs.md#what-a-rank-cap-changes). The path illustrates how a cap can change the smallest compatible tail.
- [Choosing the observations](guides/matrices.md#random-and-fixed-patterns). With two columns and rank five in order twelve, certainty costs 24 adaptive entries or 45 nonadaptive entries.
- [One entry worth two](guides/matrices.md#when-one-extra-entry-counts-twice). At rank two, the ninth extra pair improves guaranteed exact recovery from 28/66 to 30/66 on a complex matrix of order twelve.
- [A conflict between two allowed words](guides/attention.md#when-decoded-values-come-from-a-list). At an odds factor of nine, two simultaneous shifts miss the tolerance by 0.01.

## Looking more closely

- [From a sketch to a decoder](guides/attention.md#recovering-signed-moments). Guessing one coordinate avoids listing every support. Normalizing the nodes reduces the required precision.
- [Rounding on a fixed alphabet](guides/attention.md#rounding-on-a-fixed-alphabet). For scalar values the worst-case approximation factor grows as a square root for finding an assignment and a fourth root for estimating its error optimum.
- [How close are nearly optimal phases?](guides/orbits.md#the-stability-scale). At an arc fraction of 1/7 the maximum mean distance grows linearly up to 12/49 of a turn, then stays constant.
- [Which rotations matter?](guides/orbits.md#the-record-hull) An orbit can set a new one-sided approximation record and still fall below the optimal curve. At 6/37, the segment of length seven does exactly that.
- [A rule for every budget](guides/matrices.md#one-real-design-for-every-budget). A finite example with 87 rows shows the price of rounding between cuts.
- [The sharp cycle obstruction](guides/graphs.md#unequal-penalties-on-a-path). On a four-cycle, can an obstruction survive doubling the penalties on two edges?

## Reproducing the comparisons

The repositories include [signed-key witnesses](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/checks/ratio-obstruction.py), [pair coverage and cost checks](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/checks/window.py), [critical pairs for value selection](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/checks/critical-pairs.py) and [joint recovery checks](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/checks/joint-service.py). Each illustrates a finite calculation from a written argument.

The [six-bit decoder](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/checks/six-bit.py) uses 78 bits for the message in the signed example. The [odd-cycle test](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/checks/odd-cycle.py) treats a deficit of two columns, including triangle-free graphs.

## Citation and reuse

For a theorem or experiment, cite the paper and the version linked in its entry above. The [research record](RESEARCH.md) describes how the results depend on one another and identifies the parts checked in Lean.

David LaPierre offers the original guide and diagrams under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the [example program](checks/examples.py) under the [MIT license](LICENSE). The individual papers, proof projects and external materials retain the terms in their own releases.
