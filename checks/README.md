# Exact examples

[Research overview](../README.md) · [Source](examples.py)

Run the following from the repository root with Python 3.10 or newer. There are no package, data, GPU or network requirements.

```sh
python -I -B -S checks/examples.py
```

The script uses rational arithmetic and fails on an unsuccessful assertion.

| Example | Result to look for |
|---|---|
| [Sequential pivots](../guides/columns.md#three-rows) | Enumerating the pivot paths gives mean trace 125/189 at two draws. The best subset gives 5/9. |
| [One-column recovery](../guides/matrices.md#one-column-two-answers) | For all eight signed rank-one Gram examples of order three, each of the three columns determines the input. The diagonal-reference risk 1/6 comes from the separate minimax proof. |
| [Query dimension](../guides/attention.md#one-fewer-measurement) | An exact exponential-series lower bound gives 77/508 as a strict lower estimate. The scale cancellation is checked on 1,728 small inputs, including nonpositive denominators. |
| [Observed zeros](../guides/graphs.md#the-twelve-coordinate-example) | All 1,024 old and 4,096 enlarged vertex subsets are checked. The largest bipartite size is seven in both cases. The twelve vectors give all 37 required zero entries and a certified failure gap of at least 14579528467/1231261937625. |

The graph calculation uses unnormalized rational coordinates and divides by squared norms in the projected lengths. This avoids floating-point tests of orthogonality. The projection is explicit, so its captured mass is a lower bound on optimal capture. The resulting tail bound is in the opposite direction.

## Further checks

- [Reading a signed moment code](../guides/attention.md#recovering-signed-moments) compares support and linear-program counts for 64 axes.
- [Rotation by one seventh](../guides/orbits.md#the-stability-scale) checks the cost of spreading the point mass over the orbit.
- [Cycle probabilities](../guides/graphs.md#the-even-cycle-bound) locate the four-cycle excess strictly between 0.20710 and 0.20711 by squaring.
- [Rounding between cuts](../guides/matrices.md#one-real-design-for-every-budget) evaluates both triple counts and the pair count. The two recovery probabilities differ by 1,701/423,980. A separate calculation scans limiting tests through size 40 and checks the split changes and the tie at 40%.
- [Rounding to a bit](../guides/attention.md#one-scalar-and-two-choices) enumerates the four choices for two half-valued rows with equal or distinct keys.

## Arithmetic and finite enumeration

- [Scaled interpolation](../guides/attention.md#recovering-signed-moments) checks the coefficient cap for each triple of nodes on an eight-point grid.
- [Fixed input alphabets](../guides/attention.md#rounding-on-a-fixed-alphabet) enumerates all four-bit words and checks the two zero-cost blocks for original value 3/4.
- [Phase stability](../guides/orbits.md#the-stability-scale) checks where the two bounds for rotation by one seventh coincide.
- [Unequal cycle penalties](../guides/graphs.md#unequal-penalties-on-a-path) checks the two reciprocal sums and brackets the positive four-cycle excess by squaring.
- [Exact cuts](../guides/matrices.md#one-real-design-for-every-budget) evaluates the width bound at order 32,768.
- [Orbit records](../guides/orbits.md#the-record-hull) calculates the three median costs in the 6/37 example and checks the risk and distance arithmetic for all 36 pairs of a matrix of order nine.
- [Three possible pairs](../guides/orbits.md#three-pairs-at-seven-fifteenths) checks the reciprocal intervals at 7/15, counts gaps for 1 to 25 rows and confirms the arithmetic of the 2/1575 shortfall. The orbit paper computes the finite optimum independently by enumeration.

The script also evaluates the small examples for rank caps, two signed-key collisions, critical pairs, calibration, allowed lists, one-pair risks, real trees, complex coverage, two-line mixtures, dense real patterns and binary balance. It checks substitutions, inequalities and small enumerations. The supporting statements and the limits of the reductions are in the papers.

## The same inputs under different rules

- [Visibility](../guides/attention.md#which-rows-are-visible). Enumerate the sixteen four-bit assignments, comparing the full set, four prefixes and fifteen nonempty subsets. The optimal errors are 0, 1/8 and 1/4.
- [Unread pairs](../guides/matrices.md#the-price-of-an-unread-pair). Enumerate the 75 plans consisting of one column and two new pairs on five vertices. Each pair is missed with probability 2/5. The check also inverts the risk formula at this target. The analytic lower bound and strict endpoint are proved in the certification paper.
