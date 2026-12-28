# Three questions about softmax attention

[Research overview](../README.md) · [Column selection](columns.md) · [Evidence and credit](../RESEARCH.md)

A stored bank holds keys and values for earlier tokens. A query describes what the current token is looking for. It is possible to reduce the memory devoted to the bank while still needing every direction of the query. It is also possible to send very few real coordinates by doing most of the work before transmission.

Follow a fixed bank through three decisions. [Measure the query](#query-dimension), [check a supplied cache](#cache-certificates), or [choose the stored values](#choosing-decoded-values). The last two questions share a pair test but can have different answers when only some rows are visible.

## Query dimension

[Release v1.0.0](https://github.com/Hatsuwr/softmax-query-dimension/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/softmax-query-dimension/blob/v1.0.0/VERIFICATION_STATUS.md)

*Sharp dimension bounds for continuous and linear softmax attention sketches* fixes the bank and asks how many real measurements of a query a decoder needs. The decoder knows the bank and allowed mask. In the basic model it has no other information about the query. A single continuous code means one map continuous on the query sphere, with an arbitrary fixed readout.

The signed axis family has $m$ active axes and $b$ other axes. The paper determines the minimax error at every positive scale when one removes one coordinate from $m$, including the odd case. In the large-scale limit the ratio of optimal linear to continuous errors at $m-1$ measurements tends to $m/2$. At intermediate dimensions the exact minimum is generally open. The paper gives a finite algorithm for an upper bound. A real-valued sketch can be ill-conditioned or as expensive to compute as the original attention output.

## One fewer measurement

Assume the same $p\ge1$ pivot keys are fixed before seeing the query. Write $h_i$ for those keys. Suppose the result depends on the query only through the $p$ positive numbers $\exp(\beta q^\top h_i)$ and is unchanged when all are multiplied by the same positive factor. Dividing by the first one leaves only the $p-1$ linear measurements $\beta q^\top(h_i-h_1)$ for $i>1$.

A projected numerator and denominator that are fixed linear combinations of these exponentials obey this rule. Their ratio and the denominator sign survive rescaling. Clipping and a fixed default on a nonpositive denominator preserve the property. A separate query-norm guard, recovery path or live segment can supply extra information.

Let $\mathcal L_j$ be the optimal uniform error for $j$ linear query measurements of the original bank. Using the fixed projections, centering and notation in [Cache certificates](#cache-certificates), this fixed pivot-span readout satisfies

$$
\mathcal L_{p-1}\le Z \le \left(\frac1n\sum_b L_b^2 T_b\right)^{1/2}.
$$

The left inequality can rule out a small dictionary before any choice of pivot rule. On the seven-active-axis example with five additional axes and scale 8.7, the six-measurement linear lower bound exceeds $77/508>0.15$. Such a readout needs at least eight pivots to achieve uniform error at most 0.15. This necessary count supplies no assertion of sufficiency at eight.

## Keeping original keys

The general eight-pivot lower bound above uses only a dimension count. With the same bank of 24 signed keys, the exact minimum depends on what is passed to the decoder and what it may do. Fix the subset before the query, use scale 8.7, seven active axes and five other axes, and require uniform error at most 0.15.

| Available information | Readout | Keys needed |
|---|---|---:|
| Raw exponentials | Unrestricted | 12 |
| Weights normalized on the selected subset | Unrestricted | 13 |
| Raw exponentials | Clipped fixed ratio, zero fallback | 24 |

Compare the first two rows to isolate normalization and the first and third to isolate the readout. In the raw model one sign per axis determines every logit by taking logarithms. If an axis is entirely absent, the following collisions apply even to the raw observations.

An absent active axis hides a reversal. An absent inactive axis hides a denominator change. For the latter, start with logit 5 in the first active direction and add logit 7 in the missing direction. Both points are in the ball of radius 8.7. For normalized weights the remaining possibility with twelve keys keeps one sign per axis. Reflect signs to make all the kept keys positive. Subtracting 2.5 from every coordinate of the first point leaves the observed probabilities unchanged and stays inside the ball. Each collision costs more than 0.15. One opposite key and one key per axis determine all logits by subtraction and inversion.

There is a wider separation. With $n$ signed pairs, at least two inactive axes and fixed tolerance $0<\tau<1/4$, the last sufficient scale with $n-1$ keys is asymptotic to $\sqrt{2}\log n$. With $n$ keys it is asymptotic to $\sqrt n\,\operatorname{arctanh}(4\tau)$. Theorem 16 gives correction terms for both transitions. If $c=\operatorname{arctanh}(4\tau)$, the leading correction for the second is $4(\log n)^2/(c\sqrt n)$. It comes from two exceptional coordinates with opposite signs. These thresholds concern normalized observations, and the sufficient counts allow a general decoder.

**Why the readout matters.** The same 24 keys give a different answer for a fixed ratio of retained exponentials, including clipped pivot projections. At tolerance 0.15, all 24 are necessary. If a sign on one axis is missing, hold another active logit at 5 and vary the first through −7, 0 and 7. The true output peaks in the middle. A clipped ratio is monotone along that line if the denominator stays positive. A nonpositive endpoint denominator gives zero and fails there. The query paper proves the three-query obstruction in Section 5.5. The cache paper applies it to a fixed pivot span in Section 2.1. The proof fixes the readout before the query and permits no separate recovery path.

The 13 selected weights use a six-bit grid for their negative logarithms. The 78-bit message guarantees error at most tanh(1/7) with a known bank and exact computation before rounding. This bound excludes storage and computation and makes no claim of bit optimality.

## What if the sketch is linear in the response?

A linear map of the softmax response gives a bound at every scale. Its best large-scale error is half the Gelfand width of the ℓ₁ ball in ℓ∞. This sharp limit assumes that the measurements are linear in the response. The unrestricted intermediate-dimension problem remains open.

## Finite powers for intermediate dimensions

In the query paper, the code for $d=2r-1$, $r\ge2$ and $2r\le m$ first removes small response magnitudes, then raises the excesses to a power and takes a linear sketch. A large enough finite exponent already gives the bound $t_{r+1}/2$ at sufficiently small and large key scales. The proof after Theorem 18 gives two explicit tests. For example $\cosh(a/\sqrt r)<r$ suffices. The exponent can depend on the sketch matrix. A different construction below gives a finite readout with a quantitative accuracy guarantee.

## Sharpness for one encoder

Fix a qualifying power $p$ above and the target error $t_{r+1}/2$. There is a readout on all of code space with modulus $C h^{1/p}$ for a change $h$ in the code. A McShane envelope supplies the extension once the admissible output intervals satisfy a pairwise bound. The content of the estimate is that this extension works at the original tolerance.

On the sphere, increase one active response above threshold, lower the others to keep the energy fixed and reverse the distinguished sign. An excess of order $h$ forces order $h$ separation of the answers even after accounting for their allowed error. The two codes are only order $h^p$ apart. No larger exponent works locally at zero for this encoder. A different encoder could have a different modulus.

## A Lipschitz alternative

In the stated odd intermediate regimes, a different encoder and its readout can both be Lipschitz at the same dimension and tolerance. The reciprocal-power obstruction belongs to the power encoder.

The power rule flattens a small excess u to its pth power. The alternative keeps the largest excess as the norm of the transmitted code. It remaps the relative magnitudes and then normalizes the image under the same linear map. The noise bound is linear and its constant can depend strongly on the bank. The readout can still be costly to evaluate.

## A finite readout over supports

In the stated odd intermediate regimes, the second encoder admits a Lipschitz readout computed by a finite maximum over supports. It achieves the same dimension and tolerance. The number of candidates is polynomial for fixed sparsity, and the noise constant can increase.

One support containing the true coefficients recovers them exactly at a true code. Other supports can give the same code. A statistic of the remaining coordinates limits the answers proposed by those competing supports. For m axes and sparsity r this costs one candidate for each of the m choose r supports.

## Recovering signed moments

What if we try one possible support member at a time? The signed nature of the coefficients matters. Positive and negative weights can cancel even in the zeroth moment.

Put the nodes at the integers $1,\ldots,m$. The code carries the moments $z_\ell=\sum_i i^\ell w_i$ through degree $2r-2$ of a vector with at most $r$ nonzeros. For a guess $j$, form $z_{\ell+1}-jz_\ell$. This removes the weight at $j$. A correct guess leaves at most $r-1$ unknown nonzero weights and enough moments to recover them.

Lemma 19 computes each of the remaining coordinates by two linear programs. Their difference also defines a Lipschitz map for moment data coming from a wrong guess. Divide out the factors $i-j$ and use the zeroth moment to fill the missing slot. Soft thresholding keeps every candidate sparse. A wrong guess can give a plausible candidate, so the readout charges a penalty for mismatch with the received code.

With $m=64$ and $r=8$ the two lists have very different sizes. The support method gives $4{,}426{,}165{,}368$ possibilities. The moment method gives 64 candidates using $2m(m-1)=8{,}064$ small linear programs. These counts compare different operations. The constants in the Lipschitz estimates can grow rapidly.

For $n$ signed pairs, scale $a>0$ and $2\le r\le m/2$, write

$$
 B_r=\frac12\max_{\substack{u\ge v\ge0\\ ru^2+v^2=a^2}}
 \frac{\sinh u+\sinh v}{n-r-1+r\cosh u+\cosh v}.
$$

Theorem 20 achieves error at most $B_r/2+2^{-P}$ at **every** scale with $2r-1$ dyadic coordinates of $O(P+r\log(m/r))$ bits each. The scale and query in the unit ball are rational, and $P\ge1$ is an integer. Running time is polynomial in $P$ and the explicit input length. The underlying real maps are Lipschitz before rounding. The theorem does not assert that rounding is continuous or that $B_r/2$ is the minimax error.

The bit bound uses the scaled nodes $i/m$. For $s$ ordered nodes the interpolation polynomial that picks out the $j$th node has coefficient sum in absolute value at most

$$
\frac{(2m)^{s-1}}{(j-1)!(s-j)!}\le\frac{(4m)^{s-1}}{(s-1)!}.
$$

The first neighbor on either side is at least $1/m$ away, the second at least $2/m$, and so on. The factorials matter when $r$ grows with $m$. At $m=2r$ the bound becomes $O(P+r)$ bits per coordinate. The decoder pays for the smaller separation by multiplying the residual penalty by $m$ when using the new coefficient cap. This step and the bit estimate are written proofs. The Lean inverse uses nodes separated by at least one.

## Cache certificates

[Release v1.0.0](https://github.com/Hatsuwr/attention-cache-certificates/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/attention-cache-certificates/blob/v1.0.0/VERIFICATION_STATUS.md)

*Error certificates for kernel summaries and quantized attention caches* fixes an approximation to the stored bank. It asks how accurately the output is recovered over a declared set of queries and masks. For a coordinate with source range $\Delta>0$ the error unit is absolute error divided by $\Delta$. Constant coordinates must be exact.

For a globally centered, unbiased bank of $n$ rows, fixed blocks, zero query anchors and no live segment, let $T_b$ be the residual trace of the exponential feature Gram matrix $G_b$ on block $b$. Let $L_b$ bound the query feature norm there. The clipped output satisfies

$$
Z^2\le \frac1n\sum_b L_b^2 T_b ,
$$

where $Z$ is the largest normalized coordinate error over the specified query ball, with the projections fixed. This connects the two column papers to attention.

- [Sequential pivots](columns.md#sequential-pivots) give an expectation bound by taking expectations on the right. For simultaneous high probability one can sum the block failure probabilities.
- [Best columns](columns.md#best-columns) give a deterministic existence guarantee on each block, by substituting $U(r,s,t)\tau_r(G_b)$ for $T_b$ with that block's parameters. The extra cost of finding the best subset is outside the bound.

The supremum is taken before expectation. The inequality alone gives no estimate of final token agreement or decoding speed.

### What a two-row test can certify

Proposition 5 tests both signs of the error for each pair and also tests single rows. Fix a ball of queries and allow every nonempty mask and arbitrary finite biases that depend on the row but agree between the two computations. In this model the test is necessary and sufficient. With unbounded shared biases, a full mask has the same supremum as all masks together. Suppress omitted rows in both means by sending their biases to minus infinity, keeping the same error units.

Fixed biases can change this conclusion. Take equal keys, no biases and values zero and one. Swapping the values preserves the full mean but incurs error one on either singleton. A certificate required to cover all masks must reject that assignment at any tolerance below one.

## Can different row budgets be mixed?

In the relaxed error model, a per-row budget of 8/9 of the target suffices even when rows split their budgets differently between keys and values. This fraction is best possible uniformly over targets in (0,1]. Proposition 6 uses a common interval for the source and decoded values. The factor 9/8 is approached as the budget decreases to zero.

## Shared inputs and separate evidence

The shared replay checks all 672 exposed pairs and both the full-mask and prefix dimension certificates for 18 records. It reconstructs witnesses from compact recipes. The separate device study uses the displacement guard from Theorem 4. The signed pair optimization and kernel projection were outside that device test.

The first panel of 18 fixed attention records is shared. The query paper uses it to find witnesses that rule out dimensions. The cache paper measures formats, error checks and recovery. The two sets of observations share those inputs and therefore do not count as independent replications. The storage comparison used 144 calls per policy in each panel across all books. At the 1/4 and 3/4 starts, low-precision tokens used 35.78% and 35.54% fewer bytes than an exact-key baseline, respectively. The separate Gram screen retained every block at the 1/2 and 3/4 starts.

The separate device study uses 48 model and passage combinations from two small language models. The packed frozen representation used about 18.7% fewer bytes than plain FP16 before counting the FP32 recovery copy. With that copy it used about 2.81 times as many frozen bytes. Complete greedy agreement with FP32 occurred on 45 of 48 continuations, compared with 48 for plain FP16. Two continuations on the larger model diverged despite every packed local read passing the guard. The device results give no speedup claim.

## Choosing decoded values

[Release v1.0.0](https://github.com/Hatsuwr/softmax-value-selection/releases/tag/v1.0.0) · [PDF](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/paper/v1/main.pdf) · [Source](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/paper/v1/main.tex) · [Proof and limits](https://github.com/Hatsuwr/softmax-value-selection/blob/v1.0.0/VERIFICATION_STATUS.md)

*Choosing decoded values for softmax attention* holds the keys and their errors fixed. Allow the row biases to vary independently, applying each bias in both evaluations. For two original values 0 and 1 with worst relative odds factor 9, keeping the original values gives worst error 1/2. Moving them to 8/25 and 17/25 lowers it to 2/5. At decoded mass one half the two extreme true masses are 1/10 and 9/10, so no choice can do better. The proposed line matches the slope of the upper response there. For many rows the pair constraints give a second-order cone program. The measured formats did not use this calibration.

For several rows, orient every pair attaining the worst unchanged error from its lower value to its higher one. Theorem 3 of the value-selection paper shows that a **positive** worst error can be reduced exactly when no row is both the head and the tail of such an edge. Otherwise the same value would have to go up and down.

At values $0,1/2,1$, give the middle row scalar key error $\log 9$ and the others zero, on the unit query ball. Each adjacent pair alone can reach $1/5$. Both pairs are critical. Together they cannot beat the unchanged error $1/4$. The result allows real decoded values and every mask, with arbitrary row biases shared by the evaluations. Quantizing a calibrated solution requires a new test.

## Which rows are visible?

Hold all keys equal and unchanged. Set the biases to zero. Round each original scalar from the fixed interval $[0,1]$ to either zero or one, once for the entire bank. The same four numbers $0,1/4,3/4,1$ give three different minimax errors.

| Visible rows | Smallest worst error | Why |
|---|---:|---|
| All four at once | 0 | The two errors cancel. |
| Every nonempty prefix | 1/8 | The first two stored values sum to an integer, while their true sum is 1/4. |
| Every nonempty subset | 1/4 | The second row may be visible by itself. |

The assignment $0,0,1,1$ attains all three bounds. In general let $S_j$ be the original sum through row $j$. Successive differences of the rounded prefix sums $\lfloor S_j+1/2\rfloor$ always give bits and attain the best error on every prefix simultaneously. This argument uses equal weights. With general keys a full-mask average can encode a hard balancing problem.

## When decoded values come from a list

Suppose a row can take one of several specified decoded values. The mask may be any nonempty subset and the two evaluations share arbitrary finite row biases. Error is the largest absolute error in a normalized value coordinate. Theorem 4 uses rational pair odds as input.

For a scalar list, increasing either decoded value can only decrease the signed error from subtracting the decoded mean from the true mean. The opposite sign goes the other way. Sorting the lists lets us describe the forbidden pairs with clauses on index thresholds. Two arbitrary vector words per row are also easy to handle. Make each row a yes-or-no choice and forbid incompatible pairs of choices by 2-SAT.

Three allowed vector words per row suffice for NP-completeness. The row lists are subsets of a fixed thirteen-word pool with six value coordinates. In the rational-odds reduction the key dimension may grow. A separate restricted problem needs only six key coordinates. For a gap of $1/2$, increasing both decoded values by $0.11$ at odds factor nine can produce error

$$
\frac12\frac{3-1}{3+1}+0.11=0.36.
$$

The target is $0.35$. With only one shift the signed inequalities pass. At odds factor eight even both shifts pass. The proof realizes all these conflicts in a single bank. The zero-bias construction below still uses different lists on different rows.

## Six coordinates and no biases

Keep all rows visible. The reduction uses two rational key banks in six dimensions and lists of at most three decoded values per row. For each potential conflict, a query direction ties the two midpoint keys and puts every other row well below them. The mass outside the pair is smaller than the excess over the error tolerance. This makes the conflict visible even at zero biases.

The easy direction certifies every mask, while a failed choice is exposed on the full mask. The result therefore also applies to requiring accuracy on every prefix including the full sequence. The query radius is a fixed logarithmic constant. Key sizes may grow, and the rational conditions on the input ensure that the restricted decision problem has a finite verification test. These conditions are separate from the cache measurements.

## Bounded keys and fixed mask size

If every subset of a fixed size $h\ge2$ must work, a second reduction permits key norms at most one and biases zero. With $h=2$ a conflict is visible on the pair itself. For larger $h$, repeat each base row enough times that one word occurs on at least $\lceil h/2\rceil$ copies. An even mask splits equally across two rows. An odd mask has one extra copy on one side. A rational adjustment to the keys compensates for this difference, keeping the conflict visible. The construction uses different allowed lists on different rows. For a single full mask with uniformly bounded keys, a different obstruction applies below.

## Two choices on every row

In Theorem 5 the true and decoded keys are identical and every token is visible. Every row can choose between the same two vectors, $(1,0)$ and $(0,1)$. At query zero the true mean in each coordinate is $3/20$. An error limit of $7/20$ forces both decoded means to be $1/2$, because they sum to one. Both upper constraints are tight. Even an infinitesimal change of query in either direction must respect them, which forces their first derivatives to agree with those of the true mean.

The paper constructs rows so that this derivative condition is precisely a signed balance of the item keys. A convexity estimate proves the converse for every real query. In one dimension items in proportions $1,2,3$ balance by putting $3$ on one side and $1,2$ on the other. Items in proportions $1,2,4$ cannot balance. Encode either list by dividing each integer by twice their sum.

This is an exact-feasibility result. When key dimension grows, a separate Boolean construction gives an explicit inverse-polynomial separation. The promise test below explains the role of dimension. The earlier two-choice procedure uses the ability to test isolated pairs through masks or biases. Here every choice enters the same average.

## How much imbalance costs

For the common two-word bank the excess error is quadratic at small imbalance for a fixed positive query radius.

At fixed key dimension a table of rounded signed sums keeps one signing per state. Testing a minimizer on the original matrix avoids exponential evaluations. A passing signing gives a single assignment whose error is at most 7/20 plus half the gap throughout the ball. The guarantee depends on the promise, so this leaves exact one-coordinate hardness intact.

## The sharp gap scale for a common binary list

For a common binary list, unchanged bounded keys and the full mask, the hard gap above 7/20 has sharp order min(1, Q/√d) in the constructed family. It shrinks as 1/√d at a fixed positive query radius Q and can stay constant when Q grows as √d. At fixed dimension the rounded sum test handles inverse-polynomial gaps.

The key dimension counts four-element constraints. A split that fails on a fixed fraction of them forces a large Euclidean discrepancy. It costs at least a constant times min(1, Q/√d) in excess error, matching the upper scale in this family. The bounded-occurrence source promise is prior work. The two measured model workloads have a separate role.

## One scalar and two choices

Keep the original keys and every row, remove the biases and take a positive query radius. Original values are scalars in $[0,1]$. Each must become zero or one. Can the resulting bank agree everywhere with the original?

Group rows with identical keys. Each group must have an integer sum of original values. This is also sufficient. Use exactly that many ones in each group. For example, two rows of value $1/2$ can be exact if they share a key. Giving them different keys makes this impossible even though the overall sum stays one. Distinct exponentials are linearly independent on a line through the query ball chosen to separate the keys.

For a quantitative problem, Proposition 6 builds a bank with fixed pairs of anchor keys, small item keys $\lambda x_i$ and zero keys. The item matrix is nonnegative with row and column sums at most $1/2$. A signing $\xi$ chooses the rounded item values. On optimizing all the other choices the leading error is $\lambda$ times a weighted discrepancy of $X^\top\xi$. The remainder is at most $5\lambda^2\min(1,R/\sqrt d)/16$ uniformly for $0<\lambda\le1/2$ at radius $R>0$.

Theorem 7 uses the estimate to prove hardness of approximation within any polynomial factor of the key dimension when the input precision can grow. This persists with distinct keys and original values that have the same unique nearest choice. The explicit instances can use increasing precision and the additive separation can be tiny. Neither a constant additive gap at hardware precision nor a performance claim for a particular model follows.

## Rounding on a fixed alphabet

What if the available numbers stay fixed as the bank grows? Keep all $N$ rows with unchanged keys of norm at most $1/2$, unit query radius, inverse temperature one and no bias. Use the declared interval $[0,1]$ and the common list $\{0,1\}$. The key coordinates and original values each come from a fixed finite rational alphabet.

Count the groups of equal keys whose original values have **nonintegral sum**. Call this count $b$. Zero means exact recovery is possible. For $b>0$, Theorem 8 gives the following worst-case factors, up to constants depending on the alphabets.

| Output | Polynomial-time guarantee | Smaller order would imply $\mathrm P=\mathrm{NP}$ |
|---|---|---|
| A choice of bit on each row | $O(\sqrt b)$ | $o(\sqrt b)$ |
| A two-sided estimate of the best error | $O(b^{1/4})$ | $o(b^{1/4})$ |

The algorithm rounds each group total up or down. It chooses the smaller increase in a squared norm using the rational kernel $1/(1-k\cdot k')$. This gives error at most $2\sqrt{eb/3}/N$. The norm cap bounds the number of nonzero coordinates because every nonzero letter has absolute value bounded away from zero. Interpolating along those coordinates isolates a nonzero rounding residual, giving a lower bound $c_0/N$ with $c_0>0$. The simple estimate $\lceil b^{1/4}\rceil/N$ lies within the second factor in either direction.

The hard examples have distinct keys. For a common original of $3/4$, one is the nearest choice on every row. Each four-row block encodes a sign. To cancel its two private coordinates, the bits must add to three and the last two must match. Only 0111 and 1011 work. A separate construction using differences along paths gives the same orders for **each** fixed rational original strictly between zero and one. The three possible key entries are $-h,0,h$ for a dyadic $h>0$ chosen once for that original. The dimension can grow.

The proof uses the bounded-occurrence splitting problem in [Manurangsi and Suksompong, Lemma 5.5](https://arxiv.org/pdf/2105.01609#page=16). The Lean checks address the discrete block and gradient arguments. The approximation orders concern real softmax evaluated on fixed input alphabets. They give no guarantee on the internal arithmetic of a device.

The sharp approximation orders extend to every fixed positive query radius and key norm bound. The constants can depend on both bounds and on the alphabets.
