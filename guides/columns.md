# Two ways to select columns

[Research overview](../README.md) · [Attention](attention.md) · [Certification](matrices.md) · [Orbit records](orbits.md) · [Graphs](graphs.md)

## Shared notation

A positive semidefinite matrix $A$ is a Gram matrix. Its entries can be written as inner products $A_{ij}=x_i^*x_j$. A summary based on selected columns $S$ projects the vectors onto the span of the selected vectors. The residual is positive semidefinite.

$$
R_S=A-A_{:S}A_{SS}^{\dagger} A_{S:},\qquad
\operatorname{tr} R_S=\sum_i\|(I-P_S)x_i\|_2^2 .
$$

Here $P_S$ projects onto that span and the dagger is the Moore–Penrose inverse. The trace is also the nuclear norm of this residual. For a general issued matrix $B$, the error $A-B$ need not be positive semidefinite, so its trace alone cannot be used in the certification test.

| Symbol here | Meaning | Where the interpretation changes |
|---|---|---|
| $r$ | Target rank | It is a benchmark. The number of pivots or the answer rank can exceed it. |
| $\tau_r(A)$ | Sum of eigenvalues after the largest $r$ | The denominator in a relative trace ratio requires positive tail. On rank at most $r$, the relative-error test demands equality. |
| $k$ | Number of columns available | The graph paper uses $k$ for projection rank. The query paper uses $d$ to count real coordinates. |
| $\varepsilon$ | Relative tolerance for the matrix benchmark | Attention error uses the original value range per coordinate. It is a different unit. |
| $\delta$ | Probability of failure in one run | In the [circle problem](orbits.md#rows-and-risk) $\delta$ instead bounds the shortfall in arc mass. The response probability $\rho$ specifies how often one must answer or answer correctly. |
| $n,M$ | Matrix order and $M=\binom n2$ possible off-diagonal pairs | The recovery paper uses $N$ for order. The orbit paper uses $N$ for a number of distributions, equal to $M$ in the matrix application. |
| $\ell,e$ | Maximum rank returned and extra entry budget | In a circle calculation a modular inverse is also denoted by $\ell$. |
| $\rho$ | Required probability of a response, or a correct response | The original risk charges issuance **and** error together. It is not conditional on an answer. |

## Three rows

Consider

$$
A=\begin{pmatrix}1&2/3&0\\2/3&1&0\\0&0&1\end{pmatrix}.
$$

Its eigenvalues are $5/3,1,1/3$. The target at rank two and relative tolerance one is $2\tau_2=2/3$. If the first pivot is in the correlated pair, the remaining diagonal masses are $5/9$ and $1$. The chance of then choosing the other member is $5/14$. The chance of starting in the pair is $2/3$. Thus both members are chosen with probability $5/21$.

The third coordinate is entirely missed in that event, leaving trace one. All other outcomes leave trace $5/9$. Consequently the best trace is $5/9$, the expected trace is $125/189$ and the failure probability at this target is $5/21$. **The mean meets the target even though almost a quarter of individual runs miss it.** The [exact checker](../checks/examples.py) evaluates the recursion on all pivot paths.

## Sequential pivots

[Release v1.0.0](https://github.com/Hatsuwr/rpcholesky-pivot-counts/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/rpcholesky-pivot-counts/blob/v1.0.0/VERIFICATION_STATUS.md)

The rule chooses index $i$ with probability $R_{ii}/\operatorname{tr}R$ on a nonzero residual and stays at zero once reached. For complex Hermitian positive semidefinite inputs in exact arithmetic, Theorem 1 gives

$$
\mathbb E\,\operatorname{tr} R_{\lfloor111r/25\rfloor}\le 2\tau_r(A).
$$

For $0<\varepsilon\le1$, a sufficient count for mean trace at most $(1+\varepsilon)\tau_r$ is the smaller of $\lceil4.44r/\varepsilon\rceil$ and

$$
\lfloor4.44r\rfloor+\left\lceil r(1/\varepsilon-1+\log(1/\varepsilon))\right\rceil .
$$

Cap counts at the dimension. Theorem 2 treats one run with a specified failure probability. At rank 100 and tolerance 0.1 the paper gives 1,575 pivots for the expectation and 2,114 for failure probability 0.001, before capping. These are sufficient counts. See [how a one-run bound gives a certification procedure](matrices.md#conditioning-a-pivot-rule).

## Best columns

[Release v1.0.0](https://github.com/Hatsuwr/column-selection-trace-bounds/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/column-selection-trace-bounds/blob/v1.0.0/VERIFICATION_STATUS.md)

Suppose the selector sees all $n=r+s+t$ rows and columns, keeps $r+s$ and omits $t$. For $r,t\ge1$ and $s\ge0$, the worst complex ratio of best residual trace to positive tail is at most

$$
U(r,s,t)=\frac{t(r+s+1)}{(s+t)(s+1)} .
$$

The paper shows this bound is asymptotically sharp in relative error as $s$ grows, uniformly over $r,t$. A separate two-spike analysis studies how the eigenvectors affect the result when the spectrum is prescribed. A traceless projection construction there also appears in a different role in [complex recovery](matrices.md#two-complex-dimensions).

The guarantee concerns the best subset. Finding it, or proving from a few observations that a particular answer is safe, incurs costs outside this comparison. For a direct use of both column bounds see [the cache calculation](attention.md#cache-certificates).

## One benchmark, three guarantees

For each fixed input and column budget $k$, denote the smallest feasible trace by $B_k$. The residual after any sequential pivot run uses at most $k$ actual columns. Adding columns can only enlarge the projection space, so early termination causes no difficulty. Thus

$$
 B_k\le \operatorname{tr}R_k\quad\text{on every run},\qquad B_k\le\mathbb E\,\operatorname{tr}R_k .
$$

At $r=100$ and $\varepsilon=0.1$ the target is $1.1\,\tau_{100}(A)$. Here are sufficient counts before taking the minimum with the matrix dimension.

| Access | What is promised | Columns |
|---|---|---:|
| Full matrix | There exists a suitable subset | 1,099 |
| Sequential random pivots | Mean trace meets the target | 1,575 |
| Sequential random pivots | One run meets the target with probability at least 0.999 | 2,114 |

For the first line take $s=999$. The volume bound is at most $1+r/(s+1)=1.1$. The last two lines apply the pivot theorems. A fully informed selector can use more information than a sequential procedure. Ratios of the counts give neither a runtime prediction nor an information lower bound for [recovery with arbitrary outputs](matrices.md#every-low-rank-input).

The [exact recovery link](orbits.md#exact-recovery-on-low-rank-inputs) uses the same residual update after an observation disagrees with the diagonal. Its purpose there is to certify zero residual within the rank budget.
