# When does a procedure have to answer?

[Research overview](../README.md) · [Column selection](columns.md) · [Orbit records](orbits.md) · [Projection and coloring](graphs.md)

The two papers in this guide use a known diagonal and exact observations of individual entries or whole columns of a positive semidefinite matrix $A$. Let $r$ be the benchmark rank and $\ell$ the rank cap on a returned matrix $B$. An issued answer fails if

$$
\|A-B\|_* > (1+\varepsilon)\tau_r(A).
$$

The risk is the worst probability of issuing a wrong answer over compatible inputs. Abstaining costs no failure, so a service requirement is essential. Under (I) the procedure must issue with probability at least $\rho$. Under (C) it must issue a **correct** answer with probability at least $\rho$. Both probabilities are unconditional.

## The diagonal reference

[Release v1.0.0](https://github.com/Hatsuwr/diagonal-matrix-certification/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/VERIFICATION_STATUS.md)

*Minimax risk for low-rank matrix certification under a diagonal response requirement* imposes service on the matrix $D$ that has the given diagonal and zeros elsewhere. A nonzero correlation rules out $D$. This observation allows a reduction to a game over the pairs inspected on the reference path and the matrix returned there.

The game includes a zero-tolerance formulation, an unequal-diagonal detector, and exact results at two unread coordinates. Once the set of observed zeros is fixed, the smallest possible spectral tail is a [weighted projection problem](graphs.md#observed-zeros). That calculation tests the safety of a particular answer on one transcript. It does not choose the optimal randomized strategy.

Part I of the certification paper asks what can be gained by adapting the next query to previous replies. On the diagonal reference every reply is known in advance. Simulate that path for each random tape, and then abstain if any actual reply disagrees. This preserves the required service and cannot increase risk. Part II studies uniform sampling and its cost. Part III asks which answers are optimal on agreement. All three parts allow randomized procedures.

## The price of an unread pair

Assume that the known diagonal is constant and positive, the target and allowed output ranks agree with $1\le r=\ell<n$, and the procedure owes **correct service at the diagonal** at rate $0<\rho\le1$. Count an off-diagonal pair only once, since either orientation reveals the other. With up to $k$ columns and $e$ entries, define

$$
K=\min(k,n),\qquad M=\binom n2,\qquad
q=\max\left\{0,\binom{n-K}2-e\right\},\qquad g=n-r.
$$

Even the most informative legal list leaves $q$ pairs unread. **Theorem 10** shows that the optimal risk is at most $\rho q/M$. It is exactly $\rho q/M$ in these ranges, where $\varepsilon_0=1/(2g-1)$.

| Inputs | Tolerance |
|---|---|
| Real | $0\le\varepsilon<\varepsilon_0$ |
| Complex and $g\ge2$ | $0\le\varepsilon\le\varepsilon_0$ |
| Complex and $g=1$ | Every finite nonnegative tolerance |

For $0<q<M$ the risk is strictly smaller outside the displayed ranges. Full observation gives zero risk at every tolerance. The strict-improvement statement makes no claim when nothing can be observed.

**Why is there a threshold?** Scale the reference to the identity. Change one off-diagonal pair to ones. This lowers the rank-$r$ tail from $g$ to $g-1$. For any proposed answer of rank at most $r$ the sum of its two nuclear errors is at least $2g$. The allowed errors sum to $(1+\varepsilon)(2g-1)$. Below the threshold no answer can succeed on both inputs. Each tape issuing correctly at the reference therefore fails on every one of its missed unit pairs. Averaging gives the lower bound. A uniformly relabeled maximal list followed by a diagonal truncation on agreement attains it.

At the tolerance threshold a real guess can get one sign right. For complex inputs each reference-correct guess can cover at most one unit phase, a set of zero angular length. With $g=1$ the perturbed input has zero tail and always demands exact reproduction. Beyond the interval, guessing a random unread pair improves the bound in the partially observed case.

**Cost of a prescribed risk.** Now charge one unit for each distinct pair revealed, with arbitrary entry access and a hard cap per run. In the stated equality ranges Corollary 11 gives the least budget for a risk limit $v\ge0$ as

$$
b_{\min}=\max\{0,\lceil M(1-v/\rho)\rceil\}.
$$

Take $n=5$, $r=1$, $\rho=1$, $\varepsilon=0.1$. A risk of at most $2/5$ needs six of ten pairs. One column and two new entries suffice. Removing one entry raises the risk to $1/2$. These counts describe worst-case access per run. They do not price a full column as a single pair.

This result uses (C). At $n=3$, $r=k=1$, $e=0$, $\rho=1$ and tolerance $1/4$, real inputs give risk $2/7$ under issuance alone and $1/3$ under (C). [Exact finite checks](https://github.com/Hatsuwr/diagonal-matrix-certification/blob/v1.0.0/checks/window.py) verify selected counting steps. The general result uses a written proof.

## Conditioning a pivot rule

Suppose a [one-run pivot guarantee](columns.md#sequential-pivots) bounds failure by $\delta<1$ for every fixed input. The column budget and output rank cap must both allow the sufficient count. The residual is positive semidefinite, hence its trace is its nuclear norm. Under (I) it suffices to run the rule with probability $\rho$, giving risk at most $\rho\delta$.

For (C), first draw the random tape conditionally on a successful run on $D$. That conditional law depends only on known data. Then, with probability $\rho$, run the actual procedure with that tape. The actual pivot choices still depend on the observed matrix. For every fixed input,

$$
\Pr(\text{failure on }A\mid\text{success on }D)
\le \min\{1,\delta/(1-\delta)\}.
$$

The numerator of the conditional probability is bounded by the original failure probability. The denominator is at least $1-\delta$. This gives a feasible risk bound. The certification paper also considers procedures that return arbitrary permitted matrices.

## Returning a known block

Suppose every possible input has the form $C\oplus A$. The first block is known, the cross block vanishes and the second block has known diagonal. Among rank-limited outputs confined to the first block, truncate its eigenvalues. The nuclear error is then the omitted trace of $C$ plus the entire trace of $A$, for every completion. The smallest target tail is obtained by assigning the available eigenvalue positions between the two blocks and using the [largest compatible projection capture](graphs.md#what-a-rank-cap-changes) in the unknown one. This tests an output on one transcript. A policy may randomize over many transcripts.

The tail inside the known block uses its own trace. For measured bounds inside the other block, remove the small entries and enlarge the diagonal enough to dominate the original block in positive semidefinite order. The resulting zero pattern bounds the top eigenvalue sums. This sufficient test needs exact zero cross entries. A rank cap on the original matrix can be invalid after the diagonal increase, even with arbitrarily small observed entries.

## Correlations on a bipartite graph

Take the unknown block in the diagonal paper, with exact zero entries between it and the known block. Suppose the unknown block has rank at most two and the observed graph is bipartite. On each observed edge bound the absolute inner product of the normalized rays by $\eta_{ij}$. Projection onto one axis gives squared lengths $p_i$. The exact largest leading eigenvalue maximizes $\sum_i w_i p_i$ under $0\le p_i\le1$ and

$$
\sqrt{p_i(1-p_j)}+\sqrt{(1-p_i)p_j}\ge\sqrt{1-\eta_{ij}^2}.
$$

This is a second-order cone program. Two real planar directions, with a different angle convention on each side, attain the bound simultaneously on all edges. On a complete bipartite graph with equal side masses of $1/2$ and common bound $\eta$, the answer is $(1+\eta)/2$. On a fixed connected graph with equal side masses, increasing the edge angle limits from zero in proportion to fixed lengths has first-order cost given by optimal transport between the two sides. For graphs growing in size, even uniformly small correlations can have a large effect.

In the bipartite block calculation, the squared difference of the two eigenvalues has a second-order expansion uniform through equal side weights. Taking the square root yields a linear response at balance and a quadratic change for fixed unequal masses. The graph stays fixed in this comparison.

## One unread real pair

Suppose a query budget lets a procedure observe every off-diagonal pair except one. For each possible omission, vary the normalized entry from $-1$ to $1$. A particular answer is correct on an interval. Only the intervals that contain zero are correct on the reference. The resulting finite optimization has both a cover requirement for each pair and one shared allowance for all probability mass giving wrong answers at the reference. This extension of the one-dimensional covering argument works for arbitrary benchmark and output ranks when correct issuance at the reference is feasible.

For example take diagonal $(1,1,3)/5$, both ranks equal to two, tolerance $3/2$ and required response probability one. Only the pair of small entries passes the endpoint test. The risk with required correctness at the reference is $1/(3+1)=1/4$ over the reals. The complex endpoint has continuously many phases and the risk is $1/3$.

## What changes with one more output rank?

With two unread columns and a uniform diagonal, equal ranks give positive arc fractions below 1/6. For target rank n−2, allowing output rank at least n−1 fills the range from 1/6 up to, but excluding, 1/2. For example n = 3 at zero tolerance with target rank one and output rank two gives complex risk 5ρ/18. The paper also characterizes optimal complex outputs and transfers the finite-action formula. The extra rank makes the [exceptional rotation family](orbits.md#three-pairs-at-seven-fifteenths) accessible in this matrix model.

## All optimal phase laws and outputs

For equal benchmark and output ranks in the positive-arc regime under (C), or under unclipped (I) including the tie, every optimal law misses one uniformly chosen pair. Conditional phases are uniform for irrational arc length and mixtures of regular q-point orbits for rational length of reduced denominator q. We characterize every allowed output block, including non-Hermitian choices.

Each success arc has to fill the entire available fraction of the circle. Equality at both endpoints fixes the pair block up to its allowed phase and diagonal twist. The off-pair projection may depend on the phase.

## Finite budgets of actions

In the complex phase regime, the optimal risk for each finite action budget follows from weighted arcs and an integer allocation. For a rational arc fraction of reduced denominator q, the minimum optimal support is q times the number of pairs.

Count the mask and output together as one action. In the three-coordinate example a budget of 14 actions gives normalized risk 1/3, 15 gives 12/37 and 39 gives 4/13. The first improvement requires enough actions to place 13 equally spaced phases on one pair while retaining the other two. Here the unrestricted optimal law is atomless.

The exact equal-rank risk under correct reference issuance extends to any column budget $0\le k\le n-2$ with $e=\binom{n-k}{2}-1$ entries. Every legal list misses at least one pair. For any prescribed pair, query columns outside it and all remaining pairs except that one. This also gives the converse in the transfer below. The end of Section 7.4 gives a lower bound beyond the sharp tolerance interval for partially observed problems with more than one pair left unread.

## Near-optimal phase laws

Use a uniform diagonal, complex inputs, $k=n-2$ and no extra entries. In the positive single-arc regimes of Section 7.4 an answer can succeed on unit phases inside an arc of length $\gamma$ turns. This includes equal ranks under (C), the unclipped equal-rank case under (I) including the tie, and target $n-2$ with output cap at least $n-1$ and $0\le\varepsilon<1$ under either requirement. It excludes the clipped mixture of two arc lengths.

**Proposition 19** transfers the matrix problem to the circle in both directions. Let $M=\binom n2$ and consider actions after normalizing the required reference service to one. Put $w_j=\Pr(\text{miss pair }j)$ and $P=\sum_j w_j\ge1$. A list can miss more than one pair. For each positive row, let $\mu_j$ describe the starting point of an enclosing arc, conditional on missing pair $j$. Write $e(\mu_j)$ for the shortfall of its least arc mass from $\gamma$. A normalized risk cap $V$ forces

$$
w_j(1-\gamma+e(\mu_j))\le V .
$$

The weights $s_j=w_j/P$ now sum to one, satisfy the same constraint at cap $V/P$ and preserve the mean transport distance. With $V=(1-\gamma+\delta)/M$ the chance of multiple misses is at most $P-1\le\delta/(1-\gamma)$.

An enclosing arc may contain unsuccessful phases. In the reverse direction one chooses a single pair from the normalized rows, reads all other columns and constructs an answer that succeeds throughout its arc and at every smaller radius. This realizes the statistic with a new procedure. The original risk scale is restored by issuing on agreement at rate $\rho$.

See the orbit paper for the [sharp stability estimates](orbits.md#the-stability-scale), [finite-row tests](orbits.md#the-record-hull) and [three-pair example](orbits.md#three-pairs-at-seven-fifteenths). The distance concerns a distribution of phase guesses. It gives no bound on the norm difference between output matrices.

## Every low-rank input

[Release v1.0.0](https://github.com/Hatsuwr/low-rank-query-coverage/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/low-rank-query-coverage/blob/v1.0.0/VERIFICATION_STATUS.md)

*Low-rank recovery with required coverage from column and entry queries* instead requires service separately on every input of rank at most $r$. The main risk still ranges over all positive semidefinite completions. On the reference family $\tau_r=0$, so a correct answer must be exact. The finite change-point example in the last part deliberately restricts the adversary as well.

Assume $N$ positive diagonal entries, $\ell\ge r$, exact observations and jointly measurable procedures. Let $k<r$ be the column budget, $t=r-k$, $h=N-r$ and $D=(t-1)h+\binom t2$. The smallest number of individual entries allowing **some** positive uniform chance of correct recovery is

| Field and missing pivots | Additional entries |
|---|---:|
| Real, $t\ge1$ | $D$ |
| Complex, $t=1$ | $h$ |
| Complex, $t\ge2$ | $D+\lceil h/2\rceil$ |

For $N=12,r=5,k=2$ these thresholds are 17 and 21. Both fields require exactly 24 additional entries for certain recovery with adaptive queries. This budget also permits zero worst risk on all positive semidefinite inputs. In the special case $k=r-1$ and at least one entry, the paper also gives the exact risks for both response requirements.

**Why the first entry matters.** Take two equal positive diagonal entries, real rank one and tolerance below one. The two rank-one completions differ by the sign of their off-diagonal entry. With no observations an answer law must give each of them probability at least $\rho$ under (C) on this family. Both answers fail at the diagonal. Therefore $\rho>1/2$ is impossible. For $0<\rho\le1/2$ the exact risk is $2\rho$, attained by assigning each atom mass $\rho$ and otherwise abstaining. One entry reveals the whole matrix and reduces risk to zero.

## One column, two answers

Take three equal diagonal entries of $1/3$, one column, no additional entries, rank one, relative tolerance $1/2$ and correct service at rate one. Over the reals the diagonal-reference minimax risk is $1/6$. Requiring service on every rank-one input gives zero risk.

Read any column. Subtract its rank-one reconstruction. Issue only when every entry of the residual diagonal vanishes. A positive semidefinite residual with zero diagonal is zero, and this rule serves every rank-one reference. It abstains on the diagonal matrix. The two reference sets are not nested.

## Both duties

Require exact recovery on every input of rank at most r and retain the response requirement on the diagonal. In the three-row real example the optimal joint risk is 1/6. Theorem 7 of the recovery paper shows how to keep the optimal diagonal risk whenever recovery with certainty is feasible and at least r−1 columns are available, for r below the matrix order. An observed clique of r+1 vertices can rule out low rank on a matching transcript. The proof orders the observations so a mismatch still leaves enough budget for exact pivots. With uniform diagonal, equal ranks and zero tolerance, the joint risk is the required diagonal response rate times the fraction of pairs left unread at maximal coverage.

For the [uniform problem with correct diagonal service](#the-price-of-an-unread-pair), use $n$ for the order as before. Joint service adds the exact feasibility threshold

$$
e\ge e_\star=\max\left\{0,\binom{n-K}2-\binom{n-r}2\right\}.
$$

At every feasible budget, Corollary 8 of the recovery paper gives the same risk $\rho q/M$ throughout the displayed tolerance ranges. When $q>0$ feasibility implies $n-r\ge2$. Beyond the interval both risks are strictly smaller than $\rho q/M$. The bound alone gives no general equality between them beyond the interval. With arbitrary entries and a hard cap on distinct revealed pairs, take the maximum of the earlier $b_{\min}$ and $M-\binom{n-r}2$.

Low-rank service alone has zero risk at the same feasible budgets. A plan for both duties first protects the pivots needed for exact recovery. Only then may it toss the response coin on a full match.

**Which phase laws survive?** For a complex uniform diagonal with $n\ge3$, $k=r=n-2$ and no additional entries, the [phase strategy](orbits.md#exact-recovery-on-low-rank-inputs) still works under the extra recovery requirement. Complete agreement excludes the promised low ranks. On a mismatch switch to residual pivots. Section 4 of the recovery paper and Section 10 of the orbit paper explain why the same mean distance $S_M$ remains attainable. Here $M=\binom n2$ counts possible pairs.

Returning to the recovery notation, let N denote the matrix order. At a deficit of two columns, write m = N−k. Proposition 10 gives the exact joint value by optimizing over padded masks with an odd cycle among the m remaining vertices. Above ⌊m²/4⌋ additional entries every padded mask qualifies. At m = 8 and 13 entries, subdividing one edge of the complete bipartite graph on parts of size three and four gives an admissible mask with no triangle on those vertices.

## Zero observations

The [graph paper](graphs.md#observed-zeros) determines which spectral tails a pattern of zeros permits. Proposition 9 of the recovery paper asks how often a procedure can see only pairs in a prescribed graph $G$ on its diagonal transcript, counting even cases of abstention. Let this probability be $p_G$, using $N$ for matrix order. Suppose a rank-at-most-$r$ completion vanishes on every edge of $G$, where $r<N$, and exact recovery must have probability at least $\gamma$ on each low-rank input. Then

$$
p_G\le
\begin{cases}
\min\{1,(1-\gamma)/(1-2^{r-N})\} & \text{over the reals},\\
1-\gamma & \text{over the complex field}.
\end{cases}
$$

Sign changes give at least $2^{N-r}$ real completions with the same replies on those tapes. Complex phases give arbitrarily many. Averaging the required success probability over indistinguishable inputs gives these limits. Both are sharp without query limits. For certainty $\gamma=1$, the probability must vanish in either field.

## Two complex dimensions

With two missing pivots, a useful construction chooses two anchor rays, then resolves other rays in pairs by intersecting circles. The centered projectors $aa^*-I/2$ lie on a sphere. Choosing a closest distinct pair of anchors rules out simultaneous ambiguity in both cyclic orders. A favorable guess has positive probability uniformly, even on degenerate inputs. The probability bound can be very small.

Centered projectors also appear in the [two-spike analysis](columns.md#best-columns). The geometric representation is shared. The objectives are recovery from entries and optimal column selection, respectively.

## Random and fixed patterns

A random observation pattern can be chosen before the replies while preserving the existence of a positive chance of exact service. Guess a padded pattern and simulate the adaptive rule. Retain an issued answer only when the guessed pattern is the canonical padding of the simulated transcript. The cost can be a very small probability of retaining an answer.

A single fixed graph of observed pairs behaves differently. A real rank-one matrix leaves a finite set of signs. For real rank two or complex rank one, connectedness is necessary and sufficient for uniform positive correct coverage. A real rank-two tree on $N$ vertices has exact best correct coverage $2^{2-N}$. In real rank at least three or complex rank at least two, a missing edge can conceal a continuum of exact answers, so every pair is required.

For $k<r$ full columns the exact adaptive entry budget for certainty over either field is

$$
\binom{N-k}{2}-\binom{N-r}{2}.
$$

Theorem 6 uses the partition adversary of [Liu and Mukherjee](https://proceedings.mlr.press/v178/liu22a.html). Zero replies force the partition. Within each class, signed Gram vectors require additional pairs to connect all relative signs. Charging only distinct revealed pairs lets the argument cover interleaved columns and entries.

For $r\ge 2$, certainty with queries fixed in advance requires every pair, even if the pattern is randomized. Theorem 13 computes the maximum worst-case coverage when a single pair remains unread. With two columns in order twelve and rank five, 44 entries give $10/11$ in the real case and $28/33$ in the complex case. All 45 give certainty. This optimizes exact service on the reference family without imposing a separate upper bound on errors elsewhere.

## Two lines and a star

Fix $N\ge5$ and $k\ge2$ columns in advance. Optimize the probability of exact recovery for every matrix of rank at most two with the prescribed positive diagonal. A hard input can be supported on just two orthogonal lines. If all the observed columns lie on one line, consider the graph induced by rows on the other. With $c$ nonempty components the best chance is $2^{1-c}$ over the reals. Over the complex numbers it is one for a connected graph and zero otherwise. A uniform random relabeling transfers these counts to a finite game.

A star is optimal for $0\le e\le N-k-1$ extra entries. At $N=12$, $k=2$ and $e=9$, the complex probability is $30/66$. The real probability is about $70.91\%$. For fixed $k$ and large $N$ the leading coefficient of real coverage in units of $(\log_2 N)/N$ changes from $k$ to $k+1$ near a full star. The transition takes place within order $N/\log N$ of the final edge.

## When one extra entry counts twice

Assume a known positive diagonal, complex rank at most two, $N\ge5$ and $k\ge2$ columns selected before the replies. The design can be randomized. We maximize the minimum probability of returning the exact answer over this family, with no separate bound on the risk at higher ranks. Put $M=\binom N2$ and $t=\max(0,\binom{N-k}2-e)$, where $e$ counts additional entries. Theorem 14 gives

$$
\rho_{\max}=1-\frac{t+\mathbf{1}_{\{k=2,\ e<N-3\}}}{M}.
$$

Two selected columns can lie on a line perpendicular to the remaining vectors. Their relative phases then depend on connections inside the remaining $N-2$ positions. A spanning tree needs $N-3$ entries. Reaching this threshold removes a loss beyond the ordinary missing-pair cost. At order twelve and two columns, eight entries give $28/66$ while nine give $30/66$. Adaptive selection of two columns already gives certainty.

A separate block construction attains a sharp pair bound over both fields for many unread pairs. In the real case one unresolved sign can still be guessed with probability one half.

## One column and a cycle

With one complex column and $N-1$ extra entries, $N\ge6$, mix a uniformly labeled cycle and a uniformly labeled star with an extra edge between two leaves. For $N=7$ the cycle probability is $5/29$ and the optimal correct coverage is $108/203$. This is a nonadaptive design. Classical reliability theory supplies related counts of connected subsets. Here the objective is worst-case recovery across possible line sizes.

## Dense real observations

Take $N=102$ rows and $k=2$ full columns. There are $m=100$ positions left. Of their $4{,}950$ unordered pairs, read $1{,}900$. The exact dense formula compares two ways to hide information. The smaller class on one of the two lines can have either two or three members. The three-member class is harder here. Optimal coverage is about $69.90\%$.

An attaining design begins with two groups of 25 and 74 vertices and all $1{,}850$ cross pairs. Connect the last row to 50 members of the larger group, then uniformly relabel the rows. A larger budget can move the worst case to the two-member class. Theorem 15 determines the exact change by minimizing a weighted count of triples.

The choice of edges can stop mattering altogether. For $N\ge 5$ and $k\ge 2$, every residual observation graph attains the pair bound after uniform relabeling at every budget precisely when $k\ge3$, $3k\ge N-2$ and $(N,k)\ne(11,3)$. In this range a single formula gives the best coverage, one minus half the fraction of all pairs left unread.

## One real design for every budget

Return to $N\ge5$, $k\ge2$ full columns and $m=N-k$ remaining positions. The objective is worst-case correct recovery under the real rank-two promise, with no separate constraint on higher ranks. For $m\le1$ the full columns suffice. Otherwise proceed as follows.

1. Take the largest integer $j\le m/2$ with $j(m-j)\le e$.
2. Read every cross pair of parts of sizes $j$ and $m-j$. Put the remaining entries on a star inside the larger part. At balance any padding works.
3. Relabel the entire pattern, including the columns, uniformly at random before observing replies. Use the component rule of Section 5.2.

Along every sequence of budgets the ratio of the design's coverage to the optimum tends to one. So does the corresponding loss ratio, on indices where it is defined. The second conclusion matters when a small error in success can be large compared with the remaining failure probability.

For $N\ge5$, Theorem 16 gives **exact optimality** at every cut budget $e=j(m-j)$, simultaneously over $k$ and $j$. At an intermediate budget, the optimal loss lies between the two adjacent cut losses. Their difference is at most

$$
 \frac{L}{N}+\left(\frac{L}{N}\right)^2,\qquad L=1+\log_2 N.
$$

At $N=32{,}768$ this is $2049/4194304$, less than 0.049 percentage points. Both conclusions apply to every admissible order. They use written proofs and exact finite comparisons.

Between cuts a finite adjustment can help. For $N=87$, $k=2$ and $e=1{,}385$, use parts 21 and 64 and a star with 41 edges. This guarantees $14{,}918/21{,}199$, about 70.37%. Alternatively start with a 21-by-63 complete bipartite graph and join the remaining row to 62 of the 63. This attains the finite optimum $300{,}061/423{,}980$, about 70.77%, by Theorem 15. The [exact calculations](../checks/README.md) reproduce the gap.

## Which split is worst?

Write $a$ for the limiting fraction $m/N$ of positions outside the full columns and $p$ for the limiting observed fraction among the remaining pairs. When $0\le p\le1/2$ solve $x+y=1$, $2xy=p$, $x\le y$. The limiting optimal loss is the supremum for integer $s\ge2$ of

$$
 a^s(1-2^{1-s})(x^s+y^s).
$$

The three factors describe avoiding the columns, unresolved signs and staying on one side of the cut. If $a>0$ and $ay<1$, stop at the first test whose successor is no larger. Equality makes those two tests the only maximizers. At $a=1,p=0$ the supremum is one and is approached only as $s$ grows. Above half density the pair gives the loss $a^2(1-p)/2$. With $a=0$ the limiting loss is zero.

For $a=1$ five vertices suffice down to the unique root of $31p^3-129p^2+72p-4$ in $[0,1/2]$, about 6.24%. Below it larger splits matter. At 2% density with $a=1$ the worst split has size seven. Reading 5% of the columns lowers it to five. A limiting column fraction of at least $1/31$ guarantees that five suffice at every density.

## When optimal designs resemble cuts

For $a>0$ and $0<p\le1/2$, if a maximizing split has at least three rows, near-optimal designs must approach complete bipartite graphs. This includes ties. The cut may depend on the randomly chosen design. Section 5.6 bounds the expected fraction of edits in terms of excess loss, deviation of the two densities and inverse residual size.

At $a=1$ this holds at every fixed positive density up to and including 40%. If the pair uniquely maximizes in the cut range, a small third part can stay far from every cut while keeping the asymptotic optimum.

## Does exact optimality require a large matrix?

For real rank at most two, positive diagonal, N ≥ 5 and k ≥ 2 preselected columns, a complete bipartite cut is optimal at every cut budget in the nonadaptive model. For positive loss with a maximizing split of size at least three, the padded graph is unique up to labels. At intermediate budgets the adjacent cuts bound the optimum within L/N + (L/N)², with L = 1 + log₂ N. Exact formulas for all intermediate budgets remain open.
