# How far can a phase distribution move?

[Research overview](../README.md) · [Matrix queries](matrices.md#near-optimal-phase-laws) · [Worked examples](../checks/README.md) · [Research record](../RESEARCH.md)

[Orbit records and transport under a lower bound on arc mass](https://github.com/Hatsuwr/orbit-records-and-transport/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/orbit-records-and-transport/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/orbit-records-and-transport/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/orbit-records-and-transport/blob/v1.0.0/VERIFICATION_STATUS.md)

Choose a starting point on a circle at random. A fixed target is covered if it lies on the next $\gamma$ turns, where $0<\gamma<1/2$. Both endpoints count. A uniform start covers every target with probability $\gamma$. Suppose each target can lose at most $\delta$ in coverage. How far from an exactly balanced distribution can the starts be?

When $\delta=0$, the starting law is invariant under rotation by $\gamma$. If $\gamma$ is irrational the law must be uniform. For a reduced fraction $a/h$ one may also use a regular $h$-gon or a mixture of its rotations. The paper measures the cost of moving a law to the nearest invariant law by the average distance traveled under an optimal transport plan. Distances use the shorter arc, in turns.

## From a missed pair to a circle

In the [diagonal certification problem](matrices.md#the-diagonal-reference), let the diagonal be uniform, read $n-2$ columns of a complex positive semidefinite matrix of order $n\ge3$ and take no extra entries. Measure error against the eigenvalue tail after rank $n-2$. On a transcript matching the diagonal, two unread columns leave one complex correlation unknown. Its phase moves around a circle. An answer succeeds on at most an arc of unit phases, and a suitable guess realizes the whole arc and its radii.

The distinction between benchmark rank and output rank matters. With both ranks $n-2$, the positive arc fractions are below $1/6$. Allowing output rank $n-1$ gives the rest of the range through

$$
\gamma=\frac{1}{\pi}\arcsin\frac{1+\varepsilon}{2},\qquad 0\le\varepsilon<1.
$$

For example, take $n=3$, a rank-one benchmark and a rank-two output. At zero tolerance the arc is one sixth of a turn. If a correct answer at the diagonal is required with probability $\rho$, the minimum probability of a wrong answer in the worst case is $\rho(1-1/6)/3=5\rho/18$. This is a risk calculation. The transport question asks how much freedom the phase laws have as the risk cap rises.

## Rows and risk

There are $M=\binom n2$ choices of missed pair. Here a **row** is one possible choice in a probability allocation. It does not mean a row of the input matrix. Use $N$ for the number of rows in the transport problem. In this application $N=M$. In the circle theory $N$ can be any positive integer.

Write $e(\mu)$ for $\gamma$ minus the least mass of an arc of length $\gamma$ under a starting law $\mu$, using an infimum. Condition on a correct answer at the reference. The original game can meet its response requirement by using these actions with probability $\rho$ and otherwise abstaining on agreement. Thus a risk cap $V$ in the normalized game gives a cap $\rho V$ in the original game. For $0\le\delta\le\gamma$, set $V=(1-\gamma+\delta)/N$. For a row of probability $s_j$ with law $\mu_j$ the constraint is

$$
s_j\bigl(1-\gamma+e(\mu_j)\bigr)\le V,\qquad \sum_j s_j=1.
$$

Write $S_N(\delta)$ for the largest probability-weighted mean distance to invariance. The one-law answer is $\varphi=S_1$. Its least concave majorant $H$ is the limiting answer, with

$$
\varphi(\delta)\le S_N(\delta)\le H(\delta),\qquad
H(\delta)-S_N(\delta)\le\frac1{4N}.
$$

The number of rows and the number of [available actions](matrices.md#finite-budgets-of-actions) constrain different choices. A single row can use a continuous distribution of guesses. The bounds describe distributions of arc starts. They impose no norm bound on a nearly optimal output matrix.

## The stability scale

Section 9 of the orbit paper studies how $S_N$ grows as the deficit increases. It uses the **nearest-integer distance** $t_q=\operatorname{dist}(q\gamma,\mathbb Z)$. The orbit records below instead use the **fractional part** $r_q=\{q\gamma\}$. At $7/15$ and $q=2$, these numbers are $1/15$ and $14/15$, respectively. For $\delta\ge\gamma$ the arc constraint allows point masses and the curve has saturated.

For general arc fractions and $0<\delta\le1$, Theorem 17 places $S_N$ between $D/8$ and $D/2$, where

$$
 D=\sup_{q\ge1,\ t_q>0}\min\{1/q,\delta/t_q\}.
$$

Both constants are best possible, even at irrational arc fractions in the matrix model. The competition is between a fine phase grid and a small error in approximating the arc by grid steps. For rational fractions Proposition 18 gives an exact finite family of linear programs using consecutive mass constraints and medians. For irrational fractions two successive counts of grid positions on the same circle give upper and lower bounds whose gap tends to zero. These estimates concern phase laws. They place no bound on the distance of individual output matrices to optimal ones.

For a reduced rational fraction $\gamma=a/h$, write $\ell$ for the inverse of $a$ modulo $h$ between 1 and $h-1$. Set $K=\lfloor h^2/4\rfloor$ and $S=S_N(\delta)$. Corollary 19 gives two bounds and the exact ranges of equality.

| Bound | Equality holds exactly for |
|---|---|
| $S\le K\delta/h$ | $\delta\le1/(\ell h)$ |
| $S\le K/h^2$ | $\delta\ge a/h$ |

When $a=1$ the two ranges meet, so $S=(K/h^2)\min\{h\delta,1\}$. For $\gamma=1/7$ the slope is $12/7$ up to $\delta=1/7$, and the maximum stays at $12/49$ thereafter. At $\delta=1/49$ this gives $12/343$ of a turn. One attaining law mixes the uniform law with a point mass of weight $1/7$.

The proof uses a finite grid. Equality in the linear bound forces at most one positive slack among the consecutive block constraints for each missed pair. Nonnegative masses then impose the first cutoff. Saturation requires each positive row to be a point mass. Both equality conditions are written arguments. When $a>1$ the bounds are strict between the cutoffs and the grid optimization still applies.

Corollary 20 treats a family with two positive records. At reduced fractions a/h with h = qa−1, a ≥ 2 and q ≥ 3, the envelope is explicit and an integer count decides equality on its middle segment. Equal ranks require an arc fraction below 1/6. One additional output rank allows the rest of the range below 1/2.

At arc fraction 2/13 and normalized excess 1/13, the largest mean phase distance is 287/2197 of a turn for a three-by-three matrix and 294/2197 for a four-by-four matrix. The six possible missed pairs in the second problem can split evenly between the two extremal laws. The three pairs in the first problem cannot.

The lower factor $1/8$ is sharp for each fixed row count. Sharpness of the upper factor $1/2$ is uniform in that count and is witnessed along a growing sequence of triangular numbers.

## The record hull

Start at zero and keep rotating by $\gamma$. Save the length $q$ each time the fractional part $r_q=\{q\gamma\}$ sets a strict new minimum. For a rational angle stop when it reaches zero. The candidate law puts equal mass on the first $q$ positions, from $0$ through $(q-1)\gamma$ modulo one. Its deficit is $r_q/q$.

Plot the candidate distance against its deficit and include the origin. Theorem 1 says the upper boundary of their convex hull is $H$. A record can lie strictly below this boundary. At $\gamma=6/37$ the first three lengths are 1, 7 and 13, and the point for 7 is below the chord from 1 to 13. Theorem 7 gives families with arbitrarily long runs of consecutive skipped records. Section 5 gives a stopping test at a fixed positive deficit for irrational rotations, assuming exact comparisons.

The skipped record already matters for a matrix of order nine. At deficit $5/259$ each of its 36 possible pairs has a risk cap of $1/42$. Put the one-point law on three pairs of probability $1/42$ each, and the thirteen-point law on the other 33 pairs of probability $13/462$ each. Every cap is tight. In units of $1/(7\cdot37^2)$ turns this gives mean distance 447, compared with 438 from using the seven-point record on every pair. Ruling out that record requires only the strict improvement, regardless of which chord is optimal.

A contact law is one whose deficit and transport distance lie on a supporting line of the envelope. For irrational angles, interior contacts come from translates of record orbits. For rational angles the grid and the original circle must be distinguished. Theorems 14 and 15 describe all contact laws on the circle, including the possible extra circuits of the last positive record on the first segment.

## Three pairs at seven fifteenths

The [stability example](#the-stability-scale) illustrates two isolated contacts at $2/13$. At $7/15$ an entire interval of deficits works. This angle already occurs in the three-by-three example with one extra output rank, at tolerance $2\sin(7\pi/15)-1$.

To attain the envelope on a supporting line of positive slope and intercept, Theorem 4 requires every row to be a contact with tight cap. If a row has contact deficit $x$, its mass is $V/(1-\gamma+x)$. At $7/15$ the exceptional line allows $x$ in $[1/15,2/15]$ or the isolated value $7/15$. Thus each reciprocal mass factor $1/(1-\gamma+x)$ is in $[3/2,5/3]$ or equals one. The sums of three such factors fill exactly

$$
\{3\}\ \cup\ [7/2,11/3]\ \cup\ [4,13/3]\ \cup\ [9/2,5].
$$

| Allowed deficit $\delta$ | Required sum $1/V$ | Three-row answer $S_3$ | Envelope $H$ |
|---|---|---|---|
| $1/10$ | $90/19$ lies in the last interval | $23/225$ | $23/225$ |
| $1/7$ | $315/71$ falls in a gap | $62/525$ | $188/1575$ |

The first row of the table needs the interval of contacts. Using only its endpoints and the isolated point gives sums in multiples of $1/6$. The second leaves a shortfall of $2/1575$ of a turn. The gap test alone proves strictness. Section 10 computes the size by finite optimization.

![Intervals attaining the envelope for one, three and six rows at seven fifteenths](../assets/phase-gaps.svg)

The horizontal coordinate is $y=1/(1-\gamma+\delta)-1$. At $7/15$ the attainable intervals are $[i/(2N),2i/(3N)]$ for $i=0,\ldots,N$, where $i$ counts rows using the interval of contacts. Increasing $N$ shrinks the widest gap. The first gap survives at every finite $N$. For the full exceptional family $h=2a+1=k(k+2)$ with odd $k\ge3$, Corollary 16 counts exactly $\min\{N,(h-3)/4\}$ open gaps on that face.

## Exact recovery on low-rank inputs

The same observation policy can also serve the [low-rank recovery problem](matrices.md#one-column-two-answers). Take the complex uniform diagonal, $n\ge3$, benchmark rank and column budget $r=k=n-2$, no extra entries and output cap at least $r$. On agreement with the reference, keep the realizing phase law. The queried columns are then isolated and the remaining block has positive trace. Every agreeing input has rank at least $n-1$, above the recovery promise.

Read all planned columns on an agreeing transcript before deciding whether to issue the phase guess. On the first disagreement, Theorem 7 of the recovery paper uses the observed columns and the remaining budget for residual pivots. It issues an exact reconstruction when the residual diagonal vanishes. Thus one can recover every input of rank at most $r$ almost surely while retaining the same reference behavior and risk guarantee. This argument uses the response policy and exact observations. The transport theorem itself concerns arbitrary probability laws.

This recovery range is sharp. Along the identity transcript, some particular pair is missed with positive probability. Two matrices with unit diagonal and just that correlation set to $+1$ or $-1$ both have rank $n-1$. Their answers to the queries are identical on that event. Any rule must fail to recover at least one of them with positive probability.

The [column selection guide](columns.md#sequential-pivots) explains the residual update used here. Its randomized pivot counts address a different question about a trace approximation after a prescribed number of draws.

## What has been verified

The orbit paper uses written proofs and finite Python checks. A Lean 4.37.1 supplement verifies selected steps for Theorem 17, including Dirichlet approximation, centered sums and a preliminary 7/12 bound under stated hypotheses. The sharp constants, contact classification and gap computation use written arguments and the reported finite checks. The [proof guide](../RESEARCH.md#formal-proof-guide) records the separate matrix and recovery results. The [examples](../checks/README.md) reproduce the contact arithmetic. The exact optimization below the envelope is in the paper’s own checks.
