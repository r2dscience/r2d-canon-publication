---
r2d_id: "addendum-175"
title: "R²D Addendum 175 — The Geometry of Distinguishable Records"
subtitle: "Distance and Height from Enclosing Comparisons"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 175
text_status: "authoritative"
review_status: "author_approved"
publication_status: "approved_pending_deployment"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-17"
revision_date: "2026-12-19"
canon_revision: "2026-09-25"
approval_date: "2026-12-19"
promotion_basis: "explicit_author_authorization_2026-12-19"
---

**Josh E. Baker** · Revised December 19, 2026  
**Status** Author-approved for canon publication

<a id="abstract"></a>

**The fraction of paired observations on which two binary readings differ gives their squared distance under the comparison developed here.** The enclosing relationship determines which observations belong together.

I observe two myosin motors at the same three instants. I record 1 for a motor bound to actin and 0 for an unbound motor. Each motor is bound in one of the three observations. If their records are $001$ and $001$, they were bound together. If their records are $001$ and $010$, they were bound at different times. The two records agree throughout the first measurement and differ in two of the three observations in the second.

Averaging each record separately gives the same result in both measurements. Averaging the squared differences gives zero in the first and $2/3$ in the second. The distinction survives only if I preserve the pairing long enough to compare the two motors.

<a id="the-enclosing-relationship-before-the-geometric-representation"></a>

## 175.1 The records admitted by the enclosure

In [Addendum 170, §§170.3–5](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html) each row of five light or dark marks gives four comparisons between neighbors. An even number of changes leaves the last mark the same as the first. An odd number reverses it. For the relationships among four rows to survive from one end to the other, all four rows must have the same parity of changes.

Each row admits eight records of either parity. Choosing the common parity once gives $2\cdot8^4=8{,}192$ horizontal records. The starting marks remain undetermined. Their relationships can be read at either end because the rows all preserve their starting marks or all reverse them.

Call the first mark of A zero. This fixes a reference for all four rows. We can now specify two different relationships between D and the first three rows. In one, D takes the majority value. In the other, D is one whenever an odd number of the first three marks are ones.

| A | B | C | D by majority | D by odd parity |
|:---:|:---:|:---:|:-----------------:|:------------------:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |

Either rule reverses D when all three inputs reverse. The parity in the last column concerns the starting marks across rows. The common parity concerns changes along rows.

Both rules admit the same 8,192 horizontal records and four beginnings for each, giving 32,768 complete realizations apiece. For each admissible arrangement of the first three rows there are eight continuations in D. **The rules change which beginning of D goes with each arrangement while preserving every one of these counts.**

<a id="length-from-successive-comparisons"></a>

## 175.2 Distance from repeated comparison

A reading of A is the entire column of A values. To compare A and B we keep the two entries on each line together. Each line counts once because every beginning has the same number of horizontal extensions.

The comparison has a specified recurrence. In each round we include every line once. We add or subtract its entries, using the same sign for all entries on that line. We allow every combination of signs across lines and rounds. We count the integer steps separating the accumulated readings in each history and average this count over all histories. We divide by the corresponding average for two readings that differ by one on every line.

With this recurrence, the limiting distance $d$ between two readings $f$ and $g$ on $N$ complete alternatives is given by

$$
d(f,g)^2=\frac1N\sum_{\omega}\big(f(\omega)-g(\omega)\big)^2.
\qquad\text{(175.1)}
$$

For binary readings the squared distance is the fraction of alternatives on which they disagree. The square root enters when we express the count as a length. Appendix A derives the result and identifies the role of the independently permitted signs. The rounds describe a count of possible histories. Physical frequencies would require a separate determination.

<a id="the-position-of-the-fourth-row"></a>

## 175.3 The height of the fourth reading

A and B differ on two of the four lines. So do A and C, and B and C. The three readings form an equilateral triangle. We use AB as our unit of length. Since $d(A,B)^2=1/2$, all squared lengths in this unit are twice those in (175.1).

The majority reading differs from each of the first three readings once. The odd parity reading differs from each twice. In both cases D is equally distant from A, B and C. Its perpendicular projection onto their plane is the center $G=(A+B+C)/3$ of the triangle.

| Rule for D | Squared distance to A | Squared height | Height in AB units |
|:----------------|:---------------------:|:---------------:|:-------------------:|
| Majority | $1/2$ | $1/6$ | $0.408248$ |
| Odd parity | $1$ | $2/3$ | $0.816497$ |

The squared distance from A to G is $1/3$. Subtracting it from the squared distance to D gives the squared height. The two possible sides of the plane give the same answer.

**Changing which starting marks belong together doubles the height of D.** The total number of realizations cannot tell us which height to assign.

<a id="the-height-of-an-unreadable-choice"></a>

## 175.4 The dimension lost in an average

A third relationship allows D to copy A, B or C. We count each choice once, including cases in which two choices give the same value. The four beginnings now have twelve extensions in all.

| Beginning ABC | D copies A | D copies B | D copies C | Mean of D |
|:---------------:|:-----------:|:-----------:|:-----------:|:----------:|
| 000 | 0 | 0 | 0 | 0 |
| 001 | 0 | 0 | 1 | $1/3$ |
| 010 | 0 | 1 | 0 | $1/3$ |
| 011 | 0 | 1 | 1 | $2/3$ |

D differs from A on four of the twelve alternatives. A differs from B on six. In AB units the squared distance from D to A is $4/6=2/3$. The same holds for B and C. The squared height is therefore $2/3-1/3=1/3$.

The final column is the average of A, B and C on each line. It places the averaged reading of D at G. We can account for the entire loss of height by measuring the variation within each line. The variance of the three copies is zero on the first line and $2/9$ on each remaining line. In AB units,

$$
DG^2=\frac{(0+2/9+2/9+2/9)/4}{1/2}=\frac13.
\qquad\text{(175.2)}
$$

The four original readings require three dimensions. Their averages require two. The twelve alternatives and their weights are unchanged.

On the second line I can discard the names of the rows copied and still retain $0,0,1$. The height is preserved. I lose the height when I replace those three readings by $1/3,1/3,1/3$ and do the corresponding averaging on the other lines.

**Averaging preserves the distance between two readings exactly when their difference is constant within each group being averaged.** Both readings may vary within the group. Equations (175.3) and (175.4) give the general result.

<a id="arithmetic-tensor-geometry-from-the-same-comparison"></a>

## 175.5 A measure of the relationship among all four rows

The horizontal records and the starting marks contribute different parts of the calculation. Dividing the rows into two pairs gives $2\cdot8^2=128$ horizontal records on each side. Only half the $128^2$ proposed combinations have matching parity. One bit of agreement joins the two sides. Every other division into two nonempty groups requires that same bit.

The starting marks determine how far apart the rows can be in each accumulated record. At each integer level between the smallest and largest readings, the rows above that level must agree in parity with the rows below or at it. Summing one bit at each level gives the difference between the largest and smallest readings. This range measures all four readings together.

Theorems 175.1 and 175.2 in Appendix B extend the calculation to finite abelian codes and their translates. The mean range, or its weighted counterpart for a general code, gives the geometric value in *Arithmetic tensor geometry* after normalization and passage to the limit. Averaging can reduce this value. In the four-row example it is preserved exactly when every pairwise difference survives.

<a id="an-independent-derivation-of-the-quadratic-form"></a>

## 175.6 A second derivation of the distance

The first derivation counts histories with fresh choices of sign. A second derivation repeats the same reading and measures the limiting separation per repetition. Theorem 175.3 specifies the symmetries and the conditions on the measuring system under which this procedure also gives (175.1). Equal treatment of the alternatives, freedom to reverse a comparison on each alternative and persistence of a positive unit all enter the result.

<a id="scope-of-the-construction-in-the-full-arithmetic-theory"></a>

## 175.7 The scope of the geometric measurement

A distance between A and B leaves many possible positions for a third reading. Its position becomes determined relative to A and B when the enclosure supplies the additional comparisons. Likewise, measuring the geometry of every pair of readings does not by itself give a rule for measuring every tensor formed from those readings.

For the code tensors the calculation is exact. For a sum of two tensors a direct application of the same calculation can give $\log_2 9$ where the required value is $\log_2 8$. Appendix D derives this discrepancy and states the conditions for extending the measurement.

<a id="finite-verification-and-analytic-limits"></a>

## 175.8 Finite counts and their limits

The two rules for D give different mean ranges from the first round. The table gives the range divided by the mean separation of A and B at the same number of rounds. Appendix E gives the finite count and evaluates both limits.

| Rounds | Majority | Odd parity |
|-------:|---------:|-----------:|
| 1 | 1.750000 | 2.000000 |
| 2 | 1.541667 | 1.833333 |
| 3 | 1.637500 | 1.850000 |
| 16 | 1.569512 | 1.826783 |
| 128 | 1.573609 | 1.824812 |
| 2,048 | 1.574163 | 1.824539 |
| Limit | **1.574200** | **1.824520** |

Adding rounds can move the ratio in either direction. Resolving more distinctions in a fixed record is a different operation. Theorem 175.2 shows that this refinement can only preserve or increase the limiting value.

## 175.9 Area before radius

In the first comparison the two rules assigned different beginnings to D. In the second, the rule for copying remained fixed and we changed the resolution of the reading. The first change doubled a height. The second removed a dimension.

I can report a fractional occupancy of $1/3$ for each myosin motor and lose every indication of whether the motors were bound together. To measure their agreement I have to know which observations of one motor belong with which observations of the other. The common instant of measurement supplies that relationship.

**The enclosure establishes which differences can be counted together. Under the specified recurrence their mean square gives a squared distance. Its square root gives a length in the chosen unit.** This is the order of explanation in *area before radius*. A physical ruler, a clock and the dimension of physical space require further conditions.

## Mathematical appendix

<a id="exact-limit"></a>

### A. Distance and changes of resolution

**The limit in (175.1).** Let $\Omega$ list $N$ alternatives with their native multiplicities. Each reading $f$ is integer valued. For rational readings clear a common denominator in both readings and reference. At $n$ rounds, $\mathbb E$ averages over the $2^{nN}$ allowed sign histories. With $\mathbf1$ denoting unit contrast on every alternative,

$$
S_n(f)=\sum_{\omega\in\Omega}\sum_{t=1}^n\epsilon_{\omega t}f(\omega),
\qquad
d(f,g)=\lim_{n\to\infty}
\frac{\mathbb E|S_n(f-g)|}{\mathbb E|S_n(\mathbf1)|}.
$$

For $u=f-g$, a round has mean zero and variance $\sum_\omega u(\omega)^2$. In the square, reversing a single sign cancels every cross term involving that alternative. The product of the round counts permits the central limit theorem. The limit of $S_n(u)/\sqrt n$ in distribution is a centered normal with that variance. Bounded second moments give convergence of first absolute moments. The reference variance is $N$. The factor $\sqrt{2/\pi}$ cancels, giving (175.1).

The vectors $f/\sqrt N$ therefore represent the readings in Euclidean space. The rank of the Gram matrix of differences from any one reading gives their affine dimension. Repeating every alternative equally preserves this geometry. Giving each copy its own signs changes the finite histories.

<a id="classification-of-the-binary-continuations"></a>

**Allowed binary continuations.** Write the column for D in §175.1 as $(z_0,z_1,z_2,z_3)$. Agreement with unanimous inputs gives $z_0=0$. Equal distances to A, B and C require $z_2+z_3=z_1+z_3=1$. This leaves $0001$ and $0110$. Common color reversal fixes their values for beginnings with A equal to one.

<a id="the-restriction-on-an-interior-reading"></a>

A distinct binary reading cannot be a convex combination of the other three. Where the combination equals zero, every positively weighted term must be zero. Where it equals one, all must be one. Each such term would therefore be identical to the proposed reading.

<a id="the-change-in-squared-distance-under-averaging"></a>

**Averaging.** Group the alternatives by their retained reading $q$. Write $P_qf$ for the mean on each group, repeated on all its members. Keep the weights and unit fixed. The residual $u-P_qu$ sums to zero in each group, so its product with the group mean also sums to zero. Expanding the square gives

$$
d(f,g)^2=d(P_qf,P_qg)^2+
\frac1N\sum_\omega\big(u(\omega)-(P_qu)(\omega)\big)^2.
\qquad\text{(175.3)}
$$

Distance is preserved exactly when

$$
q(\omega)=q(\eta)\quad\Longrightarrow\quad
f(\omega)-g(\omega)=f(\eta)-g(\eta).
\qquad\text{(175.4)}
$$

This applies the test in [Addendum 174, §174.7.1](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html) to a difference. Successive refinements restore the corresponding mean squares additively. In AB units every term in (175.3) doubles.

### B. The geometric value of a code

Let $Y$ be a subgroup of a finite product of abelian groups indexed by $I$, or a translate. Its records define a tensor $T_Y$ with one basis vector $e_{y_i}$ per symbol at each label $i$. A cut divides the labels into $S$ and $S^c$. Write $\pi_S Y$ for the set of readings on $S$. In this appendix $\lambda$ is the logarithm of the reciprocal compatibility fraction of (170.3).

$$
T_Y=\sum_{y\in Y}\bigotimes_{i\in I} e_{y_i},
\qquad
\lambda(S)=\log_2\frac{|\pi_S Y|\,|\pi_{S^c}Y|}{|Y|}.
$$

The ratio inside the logarithm is the rank of the matrix indicating permitted pairs across the cut. Translation only relabels the matrix. In the subgroup case let $K$ be the right readings compatible with zero on the left. Whenever $a$ admits $b$, its possible continuations form the coset $b+K$. Distinct cosets give disjoint, linearly independent rows over any field. Their number is $|\pi_{S^c}Y|/|K|$, with $|Y|=|\pi_S Y|\,|K|$.

For readings $y_i$ define the sum over thresholds by integrating the cut value. For integer readings the integral counts one contribution for each unit interval.

$$
L_Y(y)=\int_{\mathbb R}\lambda(\{i:y_i>t\})\,dt,
\qquad H_n=\frac{\mathbb E L_Y((S_n(f_i))_{i\in I})}{\mathbb E|S_n(\mathbf1)|}.
$$

<a id="theorem-175.1.-successive-comparisons-recover-the-geometric-value-for-code-tensors"></a>

**Theorem 175.1.** On these code tensors the limit of $H_n$ is the geometric spectral value for the distances in (175.1). For independent standard normals $g_\omega$,

$$
Z_i=\frac1{\sqrt N}\sum_\omega g_\omega f_i(\omega),
\qquad H_Y(f)=\lim_n H_n=\sqrt{\pi/2}\,\mathbb E L_Y(Z).
\qquad\text{(175.5)}
$$

**Proof.** The sign sum on each alternative divided by $\sqrt n$ converges jointly with the others to the independent $g_\omega$. All readings use this same list. Scaling both parts of $H_n$ by $1/\sqrt{nN}$ gives denominator limit $\sqrt{2/\pi}$. The continuous, positively homogeneous function $L_Y$ is bounded by the greatest cut value times the range. Bounded second moments therefore give convergence of its expectations to $\mathbb E L_Y(Z)$. The resulting projections and normalization give the [Gaussian cut formula](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6482-L6534). This identification applies to the limit. $\square$

<a id="theorem-175.2.-preservation-of-the-complete-geometric-value"></a>

**Theorem 175.2.** For a common averaging $P_q$ with fixed code, weights and calibration, $H_Y(P_q f)\le H_Y(f)$. Equality holds exactly when every pair of readings in each independent block of the finest product decomposition of $Y$ passes (175.4).

**Proof.** A cut has value zero exactly when every pairing across it is allowed. For two sets of labels $A,B$, all nonempty fibers of each projection have the same size. Counting pairs with identical readings on the intersection gives

$$
|\pi_{A\cup B}Y|\,|\pi_{A\cap B}Y|\le |\pi_A Y|\,|\pi_B Y|.
$$

Thus $h(S)=\log_2|\pi_S Y|$ is submodular, as is $\lambda(S)=h(S)+h(S^c)-h(I)$. Since $\lambda$ is also nonnegative and symmetric, zero cuts are closed under union, intersection and complement. Their smallest nonempty members partition the labels. Splitting successively at zero cuts gives independent blocks with no further independent split.

For an order $i_1,\ldots,i_m$ let $S_j$ consist of its first $j$ labels. Summing the gaps in decreasing order gives

$$
L_Y(y)=\max_{\text{orders}}\sum_{j=1}^m y_{i_j}
\big(\lambda(S_j)-\lambda(S_{j-1})\big).
$$

Swapping an inverted adjacent pair increases the expression by the gap times a nonnegative submodularity difference. This maximum of linear forms is convex and cut symmetry makes it even. The resulting seminorm vanishes exactly when all strict upper level sets are zero cuts, equivalently when $y$ is constant within each block.

Split $Z=X+W$ into projections of the means and residuals. Every residual is orthogonal to every group mean, so the Gaussian lists $X,W$ are independent. For fixed $x$, convexity gives $\mathbb E L_Y(x+W)\ge L_Y(x)$. If $W$ is constant within blocks almost surely, adding it preserves the seminorm. Otherwise the inequality is strict at zero and, by continuity, throughout a neighborhood of zero. Every centered Gaussian $X$ assigns that neighborhood positive probability. The variance of $W_i-W_j$ is the residual term in (175.3) for $f_i-f_j$, establishing the equality criterion. $\square$

A single shared bit gives one block. A fully independent product gives singleton blocks and value zero. On a finite domain, successive refinements eventually stabilize. The full value need not have the additive increments of a squared distance.

### C. Distance under coherent repetition

A spectral point assigns values that multiply on tensor products, add on direct sums and cannot increase under separate linear maps at the sites. The geometric measure is a positive multiple of the base-two logarithm of this value. A binary wire shares a two-valued index between two labels. Write $D(a,b)$ for its geometric measure. A modular spectral point respects the arithmetic comparison allowing a small ordinary norm error and an integral error divisible by a specified power of two.

Take all integer readings on $\Omega$ with pointwise addition. Assume one compatible system of scaled modular evaluations on their finite subsets, with values preserved on enlargement. Impose three conditions.

1. Adding the same reading to both labels preserves $D$.
2. Permutations preserving $D$ act transitively on the alternatives. Simultaneously reversing both readings at any single alternative also preserves $D$.
3. Repeating unit contrast coherently gives a positive limiting measure per repetition.

<a id="theorem-175.3.-the-normalized-stable-distance-is-forced-under-these-conditions"></a>

**Theorem 175.3.** With $p(a)=\lim_{m\to\infty} D(0,ma)/m$, the stable distance satisfies

$$
\frac{p(f-g)^2}{p(\mathbf1)^2}
=\frac1N\sum_\omega(f(\omega)-g(\omega))^2.
$$

**Proof.** Wire contraction gives the triangle inequality. Translation invariance then makes $D(0,ma)$ subadditive in $m$. Dividing into blocks of any fixed length leaves a bounded remainder. The limiting cost per repetition exists and equals the infimum over block lengths. In particular $p(ka)=|k|p(a)$ for integers $k$.

The extension and squared midpoint inequalities of *Arithmetic tensor geometry* bound the sum of the squared diagonals of a quadrilateral by the sum of its squared sides. Insert the midpoint of one diagonal, apply the squared midpoint bound to both remaining vertices, and bound their separation by the path through that midpoint.

Use the vertices $0,ma,m(a+b),mb$ in order. Divide by $m^2$ and pass to the limit. With $Q=p^2$ this gives

$$
Q(a+b)+Q(a-b)\le 2Q(a)+2Q(b).
$$

Substituting $a+b$ and $a-b$ gives the reverse inequality by integer scaling. For disjoint supports, reversal on one support gives $Q(a+b)=Q(a-b)$. Hence $Q$ adds on disjoint supports. Splitting into single entries and using transitivity gives one common coefficient multiplying the sum of squares. Calibration by $Q(\mathbf1)>0$ gives the result. $\square$

The [existence theorem for modular flats](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1182-L1204) realizes these conditions. Additive costs for coherent repetitions make the original distance agree with the stable distance after calibration.

<a id="dependence-on-the-hypotheses"></a>

**Dependence on the assumptions.** Global sign reversal alone permits adding $\beta(\sum_\omega f(\omega))^2$ to $\sum_\omega f(\omega)^2$ for $\beta>0$. Inequivalent alternatives admit unequal weights. Assigning unit separation to all distinct readings gives an equidistant Hilbert configuration with zero stable cost per repetition.

The recurrence of §175.2 also depends on its assumptions. Repeating the same sign assignment in every round gives $\mathbb E|\sum\epsilon_\omega f(\omega)|/\mathbb E|\sum\epsilon_\omega|$. For $(1,0)$ this is one, compared with $1/\sqrt2$ for fresh signs. The repeated assignment fails the full spectral conditions above. [Addendum 161, §161.2](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-161-thermal-fluctuations-before-physical-scaling.html) distinguishes reciprocity from independence.

### D. Extensions and their limits

<a id="extension-of-the-original-comparisons"></a>

**Additional labels.** Matrix rank gives a unit segment for two parties. The [insertion lemma](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1056-L1062) allows a third label dividing it in any prescribed proportion $\rho,1-\rho$ while preserving all previous evaluations. Iterated midpoint insertion and completion give geodesics. The existence of higher-dimensional Euclidean configurations uses a further result in the cited preprint.

<a id="passing-from-stable-wire-lengths-to-a-complete-space"></a>

**The limiting space.** For rational readings $x_i$ and a nonzero rational tensor $T$, evaluate at $mx_i$ for $m=j!$ large enough to clear denominators. Divide the scaled logarithm by $m p(\mathbf1)$. Theorem 175.3 gives convergence on wires. The value of a bit shared by all sites lies between the diameter and any spanning tree length. A decomposition of $T$ into $r$ simple tensors bounds its value between zero and $\log_2 r$ times that shared value.

The rational lists and tensors are countable. Boundedness gives a common convergent subsequence by diagonal extraction. For positive limiting diameter, normalizing by the limiting shared value and exponentiating to base two gives a spectral point. Its identities and modular inequalities persist under limits. At zero diameter all the logarithmic values vanish. The [wire transport inequality](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L593-L630) extends the compatible values continuously to the completion, which is Euclidean by Theorem 175.3. The Gaussian formula fixes the code values on this space. All convergent subsequences agree on those values, giving convergence along the factorial sequence. The argument leaves the evaluation of arbitrary tensors open.

<a id="averaging-and-the-values-of-arbitrary-rational-tensors"></a>

**Common averaging.** Fix a distance-invariant, jointly convex modular system supplied by the [Hilbert-space corollary](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1197-L1203). For $P=P_q$, the reflection $R=2P-I$ preserves distances because $P$ is an orthogonal projection. Every nonzero rational tensor satisfies

$$
H(T,Pf)=H\big(T,(f+Rf)/2\big)
\le \tfrac12 H(T,f)+\tfrac12 H(T,Rf)=H(T,f).
$$

All rational tensor values in this system survive precisely when every pair passes (175.4). Preserving the distances suffices by invariance. Testing one binary wire on each pair, with trivial factors elsewhere, proves necessity. Theorem 175.2 treats individual code tensors. A single invariant system need not detect every comparison in the full family of modular spectral points.

<a id="the-direct-sum-obstruction"></a>

**Direct sums.** At positions $0,1,2$ on a line, share one bit between the first two sites in one tensor and between the last two in another. Each tensor has value one and the bit common to all three sites has value two. Taking the direct sum in disjoint blocks gives rank three across each successive cut. Summing the cut values gives $2\log_2 3=\log_2 9$. Spectral additivity before taking the logarithm requires

$$
2\log_2(2^{1/2}+2^{1/2})=3=\log_2 8.
$$

This [direct-sum example](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L522-L541) rules out extending the cut calculation unchanged to all tensors.

<a id="exact-finite-calculation"></a>

### E. Finite counts and analytic limits

Let $U,V,W$ be independent sums of $n$ signs for the last three beginnings in §175.1. The first contributes zero. The accumulated readings are $(0,V+W,U+W,W)$ for majority and $(0,V+W,U+W,U+V)$ for odd parity. The AB reference is $d_n=\mathbb E|V+W|$.

Order the magnitudes as $a\ge b\ge c$. The parity range is $a+b$ because the six separations include every absolute pairwise sum and difference. Subtracting $W$ in the majority case leaves $(-W,V,U,0)$. Averaging over signs gives ranges $a+b,a+c,a$ with weights $1/2,1/4,1/4$, including coincident outcomes. The mean for the reference conditional on the ordered magnitudes is $(2a+b)/3$, since for each pair the sign average is the greater magnitude. Thus

$$
H_{M,n}=\frac32+\frac{\mathbb E c}{4d_n},
\qquad H_{P,n}=\frac{3\mathbb E|U|-\mathbb E c}{d_n}.
$$

Independence gives $\mathbb E c=\sum_{k=1}^n\Pr(|U|\ge k)^3$. The exact weights are $\Pr(U=n-2j)=2^{-n}\binom nj$ for $0\le j\le n$. These binomial sums reproduce §175.8 to the six places shown.

<a id="closed-limits"></a>

**Limits.** After division by $\sqrt n$ the reference tends to $2/\sqrt\pi$. The majority range becomes that of three independent standard normals and zero. The three nonzero parity readings have limiting variances two and pairwise covariance one. They can be represented by three independent standard normals minus a common fourth independent standard normal. Adding it back gives the range of four independent normals.

By symmetry the expected ranges equal twice the expected maxima. With $\phi,\Phi$ the standard normal density and distribution function,

$$
H_M=3\sqrt\pi\int_0^\infty x\phi(x)\Phi(x)^2\,dx,
\quad H_P=4\sqrt\pi\int_{-\infty}^\infty x\phi(x)\Phi(x)^3\,dx.
$$

Integrate by parts using $x\phi=-\phi'$. Let $B$ have density $2\sqrt\pi\phi^2$ and variance $1/2$, independent of standard normals $X,Y$ and with $X,Y$ independent. The integral terms become $3\Pr(B>0,B-X>0)$ and $6\Pr(B-X>0,B-Y>0)$. Their correlations are $1/\sqrt3$ and $1/3$. Rotational symmetry gives positive-quadrant probability $1/4+\arcsin(r)/(2\pi)$ at correlation $r$. Including the first lower boundary term yields

$$
H_M=\frac{3}{4\sqrt2}+\frac34+\frac{3}{2\pi}\arcsin(1/\sqrt3),
\quad H_P=\frac32+\frac3\pi\arcsin(1/3).
$$

<a id="local-verification"></a>

**Finite verification.** The original enumeration checked 32,768 realizations per deterministic rule, 14 ordered cuts, all sixteen binary columns for D, the four height calculations and the rational ranks in the direct sum. Direct counts covered 69,904 sign histories over rounds one through four. Longer runs compared the ordered magnitudes with one-sided binomial tails.

The original checks of submodularity and the seminorm covered the cut profiles of all 372 nonempty binary affine families of lengths one through four. There were 11,930 tests of the ordered expression and its zero set on integer lists with entries from $-2$ to $2$. These checks concern the finite constructions. The spectral extension results are those of the cited preprints.

<a id="sources-and-scope"></a>

## Sources and canonical connections

1. Josh E. Baker, R²D, [Addendum 167, §167.10](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-167-multiplicity-before-geometry.html), [170, §§170.3–7](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html), [171, §§171.7–9](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-171-what-counts-as-one-replacement.html), [172, §§172.2–5](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-172-what-does-multiplication-preserve.html) and [174, §174.7.1](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html). Multiplicity, compatibility and the distinctions preserved across comparisons.
2. OpenAI, [*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L10-L54), November 24, 2026 edition, Theorem 1.1.
3. OpenAI, [*Arithmetic tensor geometry*](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), December 11, 2026 edition. See [wire values and the midpoint inequality](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L593-L667), [modular comparison](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L967-L983), [geodesic extension and modular flats](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1140-L1204) and [the Gaussian cut formula](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6482-L6534).
4. Jon A. Wellner, [*Convergence in Distribution*, Chapter 11](https://sites.stat.washington.edu/jaw/COURSES/520s/522/HO.522.20/ch11c.pdf), §2, Theorem 2.4. Convergence of expectations in the limit of repeated counts.

The recurrence, the three rules for D and the deductions in Theorems 175.1–175.3 give the R²D comparison developed here.
