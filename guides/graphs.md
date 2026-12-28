# What can observed zeros conceal?

[Research overview](../README.md) · [Matrix certification](matrices.md#the-diagonal-reference) · [Exact arithmetic](../checks/examples.py)

## Projection and coloring

[Release v1.0.0](https://github.com/Hatsuwr/orthogonal-graph-representations/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/orthogonal-graph-representations/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/orthogonal-graph-representations/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/orthogonal-graph-representations/blob/v1.0.0/VERIFICATION_STATUS.md)

*Orthogonal representations and colorable subgraphs of perfect graphs* studies a graph represented by unit vectors $u_i$ in dimension $d$. Adjacent vertices have orthogonal vectors. A rank-$k$ projection $P$ assigns each vertex a number $\|Pu_i\|^2$ between zero and one.

Can we draw a set of vertices so that these numbers are its inclusion probabilities, the selected set is $k$-colorable and its complement is $(d-k)$-colorable? The answer is yes for incomparability graphs. Perfect graphs can fail. The paper also explains how to approximate the marginal probabilities constructively and how to join compatible distributions across cliques.

A four-cycle shows why one might ask for more. Even if a random coloring can match each individual vertex probability, its joint probabilities on neighboring vertices must come from a single law. The [even-cycle obstruction](#the-even-cycle-bound) quantifies how far the prescribed edge data can fall outside that constraint.

Complete joins preserve the vertex result. Proposition 15 allows specified clique laws to be preserved within the factors and across certain separators. A separate question prescribes particular joint probabilities on edges. At dimension at least the vertex count the rank cases admit a classification. The four-cycle satisfies vertex rounding but can fail the stronger edge requirement. A structural characterization of the original vertex question remains open.

## Do all the clique bounds suffice?

On six vertices the simultaneous clique bounds allow marginals that no mixture of legal two-color choices and complements can realize. A single Chvátal–Gomory cut separates them. The example extends to any two color budgets of at least two. The projection marginals still admit the rounding of Theorem 1.

## Preserving a common clique

Join two graphs by putting all possible edges between them. Their representation spaces are orthogonal. Suppose each factor can meet both palette budgets while preserving the prescribed determinantal laws on a family of cliques. Fix one such clique $C$ on the first side. All the local laws can be preserved together with the laws on $C\cup D$ for every designated clique $D$ of the second side.

Occupy axes on the first side using a basis extending $C$. Conditioning on those axes gives a projection on the second side. On the first side the proof couples two distributions by matching both the occupied count and the actual pattern on $C$. This lets neighboring bags in the gluing argument agree on their separators. Allowing arbitrary crossing requirements would include every edge of a four-cycle, where the stronger statement can fail.

## The even-cycle bound

A binary label says whether a vertex is selected. If the labels at the ends of an odd-length path agree, somewhere on the path two neighbors agree. A joint law must therefore have closing-edge equality probability at most the sum of the equality probabilities on the path.

Take an even cycle of length $h\ge4$ represented by unit vectors with consecutive vectors orthogonal. For a positive contraction $P$ put $p_i=x_i^*P x_i$. The prescribed determinantal edge law gives equality probability

$$
 e_{ij}=1-p_i-p_j+2p_i p_j-2|x_i^*P x_j|^2.
$$

Theorem 17 determines exactly how far these local data can violate the path inequality. The largest excess over the reals or complex numbers is

$$
 \Delta_h=\frac{h\cos(\pi/h)-(h-2)}4.
$$

Two orthogonal planes in dimension four attain this bound. Equality forces the stated frame and the diagonal projection on its span, up to isometries and phases. For four vertices the value is $(\sqrt2-1)/2$. The [general quantum cycle result](https://arxiv.org/pdf/1206.3212#page=3) permits twice this excess in these probability units. The four-vertex correlator also appears in a [two-electron construction](https://arxiv.org/pdf/1511.04450#page=5).

If a cycle representation must be faithful, each nonedge must have nonzero inner product. With both color budgets at least two, the same supremum holds. At lengths six and above the equality frame creates forbidden additional zeros, so there is no maximizing faithful representation.

## Unequal penalties on a path

Suppose agreements cost more on some path edges than on others. Give the closing edge weight one and each path edge weight $w_i\ge1$. The quantity of interest is the closing equality probability minus $\sum_i w_i e_{i,i+1}$. A positive value still rules out any joint law. Equation (15) in Appendix B gives its sharp maximum

$$
 M(w)=\frac14\max_{\theta_i\ge0,\ T=\sum_i\theta_i\le\pi}
 \left[1-\cos T-\sum_i w_i(1-\cos\theta_i)\right].
$$

The test for a positive maximum is simply $\sum_i1/w_i>1$. If it holds, the unique positive solution of

$$
 T=\sum_i\arcsin(\sin T/w_i),\qquad 0<T<\pi
$$

gives the maximizing angles. Dimension four suffices, and the two-plane equality frame uses half the accumulated angles. The weighted statement has a written proof. The Lean cycle bound covers equal weights.

For example, with path weights $1,2,2$ on a four-cycle take $\cos T=-1/\sqrt5$ and $\sin T=2/\sqrt5$. The steps are $\pi-T,T-\pi/2,T-\pi/2$. The sharp excess is $(\sqrt5-2)/2$, about $0.118$. With weights $3,3,3$ the reciprocal sum is exactly one and the excess cannot be positive.

## When the dimension matters

Take the complement of a cycle on $2\ell+1$ vertices for $\ell\ge3$. Extra orthogonalities are allowed. The minimum representation dimension is $\ell+1$. For a projection of rank one or corank one, a failure first becomes possible at $2\ell-1$. For an interior rank the first failure of the prescribed edge and clique laws occurs at $\ell+2$.

For nine vertices, these three numbers are 5, 7 and 6. In six dimensions all ordinary vertex probabilities can still be matched. Two orthogonal planes already force an incompatible four-cycle of edge constraints. This separates the requirements even on a single graph. The classical rank-one violation on odd antiholes is prior work. The dimension comparison allows the representation to make additional pairs orthogonal.

## When vertex rounding survives

On complements of odd cycles, ordinary vertex probabilities can always be realized if both color budgets are at least two. The prescribed edge probabilities can still fail.

The two laws have different obstructions. With at least two colors on each side, the proof bounds both sums of vertex probabilities using the two largest eigenvalues. It then lays out a fractional cover by cycle edges on a circle and chooses equally spaced points. This controls individual inclusion probabilities. It need not preserve the prescribed probabilities for adjacent pairs.

## Faithful representations at minimum dimension

For the complement of an odd cycle of order $n\ge7$, forbidding all extra zeros raises the first possible representation dimension to $n-2$. The edge prescription can fail at every nontrivial rank already in this dimension. For ranks with both budgets at least two the obstruction attains the **full** four-cycle excess $(\sqrt2-1)/2$, even though all vertex marginals can be matched.

The four-cycle sits inside the complement of the odd cycle. This differs from imposing faithfulness on an even cycle of length six or more. The other vertices of the larger graph can be added while preserving the exact four-vertex witness.

## Observed zeros

Let $A$ have trace one and known positive diagonal $w_i$. Draw an edge for each observed off-diagonal zero. Any compatible positive semidefinite completion can be factored as $X^*X$ with columns $\sqrt{w_i}u_i$. The edges express exactly the required orthogonalities. Other zeros are allowed.

The two Gram products have the same positive eigenvalues. Maximizing the projected trace of $XX^*$ over rank-$r$ projections therefore gives the sum of the largest $r$ eigenvalues of $A$. Taking the best compatible representation in dimension $n$, the number of vertices, gives the identity

$$
\min_{A\text{ compatible}}\tau_r(A)
=1-\max_{u,P}\sum_i w_i\|Pu_i\|^2 .
$$

For incomparability graphs, the maximum on the right is the largest weight of any $r$-colorable induced subgraph. The weights are nonnegative and a set of size less than $r$ can be enlarged to size $r$, so the complementary palette is available. The next example shows the danger of using that substitution for every perfect graph.

**A necessary test for recovery.** Suppose the observed zero pattern admits a completion of rank at most k < n with positive diagonal. Flipping signs gives at least 2^(n−k) different real completions with the same history. Complex phases give arbitrarily many. A procedure that recovers every such input with certainty must therefore avoid this mask on the diagonal, even when it would abstain there. On an incomparability mask this requires chromatic number greater than k. [Proposition 9 of the recovery paper](matrices.md#zero-observations) gives the sharp probability bounds for partial service. The spectral calculation itself belongs to Section 11 of the graph paper.

## The twelve-coordinate example

Start with the ten-vertex graph from the projection paper. Its largest induced bipartite set has seven vertices. Add two adjacent vertices that are adjacent to every old vertex. The graph stays perfect and the largest induced bipartite set still has seven vertices. With one new vertex the remaining vertices must be independent. Seven independent old vertices would extend to eight bipartite ones. With both new vertices no old vertex can be included.

Give all twelve coordinates weight $1/12$. Read the two new columns and the 16 entries on old edges. All 37 distinct observed off-diagonal pairs are zero. Return the two diagonal atoms on the new coordinates. This answer has rank two and nuclear error $10/12$ on every match.

- **Coloring prediction.** Replacing the maximum by $7/12$ suggests a tail of $5/12$. Twice that tail is exactly the error, so the proposed test approves the answer.
- **Compatible completion.** The ten original vectors have total rank-two capture $7+\Delta$, where $\Delta=29159056934/410420645875$. Use two new orthogonal directions in the projection kernel for the new vertices. Then twice the true tail is at most $(10-2\Delta)/12$. The error exceeds the permitted threshold by at least $\Delta/6$.

The [checker](../checks/examples.py) enumerates all vertex subsets, verifies all specified orthogonalities and computes the excess exactly using rational coordinates before normalization. The example invalidates one proposed certificate. It does not lower-bound the risk of every procedure.

## What a rank cap changes

Take a path on four vertices with weights $3/8,1/8,1/8,3/8$ in order. The graph specifies zero entries. The two ends are an independent set of weight $3/4$, giving the smallest possible rank-one tail $1/4$ without a rank cap. In dimension two both the captured vertices and their complement need one color. The ends leave an edge between the middle vertices. Only the two sides of the bipartition work, each with weight $1/2$. The smallest tail rises to $1/2$.

On an incomparability graph this calculation generalizes to two budgets $k$ and $d-k$ for rank at most $d$. The second budget matters even though every weight is positive. Without the rank cap a maximum-weight union of chains suffices. This is the optimization in the [known-block test](matrices.md#returning-a-known-block).

The change can be much larger than on four vertices. Place $d^2$ vertices in a sequence and join those fewer than $d$ positions apart. Spread a fraction $\eta$ of the total weight uniformly, with $0<\eta<1$. Put the rest equally on the $d$ vertices at indices $j(d+1)$ for $0\le j<d$. At rank cap $d$ the lines repeat every $d$ vertices. For $1\le k<d$ the minimum tail after the largest $k$ eigenvalues is $1-k/d$.

At cap $d+1$ that same tail becomes exactly $\eta(1-k/d)$. In row $i$ of the square array, select $k$ consecutive positions starting at column $\min(i,d-k)$, indexing from zero. Each row contains its heavy vertex and the shift is at most one per row. Every $d$-vertex window therefore contains $k$ or $k-1$ selected vertices. Proposition 19 shows how the two color budgets convert this pattern into an optimal completion.

## Why this connects to the column papers

[Both column papers](columns.md) benchmark residual trace against a spectral tail of a fixed input. Here many matrices produce the same observed zeros, and the benchmark can vary across those matrices. The formula above identifies its smallest possible value on that transcript. In the [coverage problem](matrices.md#every-low-rank-input), an observed edge may instead record an actual relative phase. These graphs carry different data.
