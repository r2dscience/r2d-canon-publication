---
r2d_id: "addendum-175"
title: "R²D Addendum 175 — Can a Count Have a Height?"
subtitle: "Geometry from Successive Enclosing Comparisons"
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
revision_date: "2026-12-17"
canon_revision: "2026-09-25"
approval_date: "2026-12-17"
promotion_basis: "explicit_author_authorization_2026-12-17"
---

**Josh E. Baker** · December 17, 2026  
**Status** Author-approved for canon publication

## Abstract

If the four rows of Addendum 170 are assigned positions in a plane, the fourth can be moved from the interior of a triangle to its exterior without changing a single permissible record. Can the enclosing arithmetic relationship itself determine where the fourth row belongs?

We construct a dimensionless geometry from successive comparisons of complete records. Under a specified rule of recurrence, the squared distance between two binary readings is the fraction of permissible alternatives on which they disagree. For finite abelian codes and their translates, the same construction recovers the Gaussian cut formula of OpenAI’s *Arithmetic tensor geometry*. We establish the conditions under which a change of resolution preserves that value.

The fourth row provides a direct test. Allow it to copy any of the first three rows. The four readings require three dimensions when each copy is recorded separately. Replacing the fourth reading by its mean over the three possible copies places it at the centroid of the original triangle.

**The squared height lost in this change of resolution equals the mean of the variances within the groups of copies, expressed in the same unit.**

## 175.1 The enclosing relationship before the geometric representation

Consider the construction in [Addendum 170, §§170.3–170.5](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html). The four rows A, B, C and D each have five marks, light or dark. The horizontal record gives four answers about changes between neighbors. To preserve the relationship of each pair of rows from left to right, every row must have the same parity of changes. Changing the last answer reverses the parity. Of the sixteen records per row, eight have even parity and eight have odd parity.

Choosing the common parity once gives $2\cdot 8^4=8{,}192$ joint horizontal records. Every division of the rows into two nonempty groups requires one common binary answer about parity. Internally each group has already agreed. Its continuation on the other side must have the same parity.

The horizontal answers leave the starting marks unreadable. An enclosing comparison can distinguish their relationships. Fix the first mark of A as 0. A simultaneous reversal of every mark preserves the comparison, so this choice only gives us names for the marks. Take all four relative beginnings of A, B and C once each. Consider two rules, each assigning one permitted beginning of D to each arrangement of A, B and C.

| A | B | C | D follows the majority | D reports an odd number of ones |
|:------:|:------:|:------:|:-----------------------------:|:-------------------------------------------:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |

The second rule is binary addition modulo two. Both rules reverse D when all three input marks reverse. This test of the **starting marks** is distinct from the parity of changes **along** the rows.

Section 170.5 shows how the next enclosing comparison can supply this information. If every row preserves its first mark, the relative beginnings can be read at the right ends. If every row reverses its first mark, the same relative beginnings can still be read there. Neither reading requires an absolute assignment of light and dark.

Both enclosures admit the same 8,192 horizontal records. Each has four native starting arrangements per record and 32,768 complete realizations. For each permissible three-row arrangement, either rule admits eight horizontal continuations in D. What differs is **which continuation goes with which arrangement**. These two rules are additional enclosing comparisons introduced for this experiment. Addendum 170 itself leaves D free.

## 175.2 Length from successive comparisons

Let an enclosing relationship supply a finite list $\Omega$ of $N$ complete alternatives, counted with their native multiplicities. Let $f_i(\omega)$ be an integer answer about row $i$ in alternative $\omega$. A column in the table specifies the answers to one question across the complete alternatives. For rational readings, clear a common denominator in both the reports and the reference. For the row experiment we choose the four relative beginnings themselves as the comparison domain. Each one admits the same number of horizontal extensions. Expanding them into separately oriented copies would change the finite history list, while preserving the limiting distance ratios.

We specify the recurrence as follows.

1. Include every alternative once in a round.
2. At each alternative permit both orientations of the comparison, plus and minus. Apply the **same** orientation to every answer on that record.
3. Allow every combination of these choices, within and across rounds. Retain all the answers on each record together while adding their signed contributions.
4. Count how many integer levels separate two accumulated answers. Sum this count over all the permitted histories. Divide by the analogous sum for a reference comparison.

This is a construction of permissible histories. It makes no assertion about the frequency with which a physical system realizes them. Independent orientation choices are a stated compatibility condition. Reciprocity by itself would be insufficient, as [Addendum 161, §161.2](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-161-thermal-fluctuations-before-physical-scaling.html) emphasizes.

Write $S_n(f)$ for the accumulated reading. At finite $n$, $\mathbb E$ denotes the arithmetic mean over the $2^{nN}$ equally counted sign histories. The signs record the orientation of a comparison. They do not introduce additional native starting arrangements.

$$
S_n(f)=\sum_{\omega\in\Omega}\sum_{t=1}^n
\epsilon_{\omega t} f(\omega),\qquad \epsilon_{\omega t}\in\{-1,1\}.
$$

Use an answer that differs by one at every alternative as the unit contrast $\mathbf{1}$. The length from successive counts is

$$
d(f,g)=\lim_{n\to\infty}
\frac{\mathbb E|S_n(f)-S_n(g)|}{\mathbb E|S_n(\mathbf{1})|}.
$$

Here the vertical bars on the values of $S_n$ count integer steps. There is no initial distance between rows.

### Exact limit

For a fixed difference $u=f-g$, the contribution of one round has mean zero. In its square the cross terms cancel in pairs under reversal of one complete comparison. The remaining terms sum to $\sum_\omega u(\omega)^2$. Across rounds the permitted list is a Cartesian product. The ordinary central limit theorem applies to that counting measure. Dividing by $\sqrt n$ gives a centered Gaussian in the limit with this variance. The second moments stay bounded, so the first absolute moments converge. The same calculation for the reference has variance $N$. The common Gaussian factor cancels.

$$
\boxed{d(f,g)^2=\frac1N\sum_\omega(f(\omega)-g(\omega))^2.}
\qquad\text{(175.1)}
$$

For binary answers the square of the distance is the fraction of complete alternatives on which they disagree. The square root was absent from the finite counting procedure. It enters when we read the limiting separation.

This supplies a Euclidean geometry. After the calculation we may represent a report by its list of entries divided by $\sqrt N$. Taking any one report as a reference, the rank of the Gram matrix of differences from that reference gives the affine dimension the reports require. Translation and orientation of a drawing remain free. The procedure takes the jointly specified answers as input. It cannot select the answers from a total count.

## 175.3 The position of the fourth row

A, B and C disagree in pairs on two of the four beginnings. Their three lengths agree. The matrix of squared distances is therefore that of an equilateral triangle. In the row experiments we take AB as the unit of length. Since $d(A,B)^2=1/2$, the squared distance in this unit is $d(f,g)^2/d(A,B)^2=2d(f,g)^2$. We retain the original normalization of (175.1) in the general theorems.

D disagrees with each earlier row once under majority and twice under odd parity. These counts determine both its distance from each row and its height above the plane of the three earlier readings.

| Rule for D | Squared distance to each of A, B, C | Squared height above their plane | Height |
|:----------------------|:-----------------------------:|:----------------------------:|:--------------:|
| Majority | $1/2$ | $1/6$ | $0.408248$ |
| Odd parity | $1$ | $2/3$ | $0.816497$ |

The centroid $G=(A+B+C)/3$ is at squared distance $1/3$ from each of the three original answers. D is equally distant from all three, so its projection onto their plane is G. Subtract $1/3$ to obtain the squared height. Equivalently, take the mean square of $D-G$ directly in the table and divide by the mean square of $A-B$. Either side of the plane gives the same distances.

**Changing which continuation is admitted doubles the height while preserving the horizontal records and their native multiplicities.**

### Classification of the binary continuations

Require D to be binary, to be equally far from A, B and C, to respect a common color reversal and to agree with unanimous inputs. Write its column as $(z_0,z_1,z_2,z_3)$ in table order. Equal distances to A and B give $z_2+z_3=1$. Equal distances to A and C give $z_1+z_3=1$. Unanimity gives $z_0=0$. The only possibilities are $0001$ and $0110$, exactly the two rules in the table.

### The restriction on an interior reading

A distinct binary row cannot lie in the convex hull of the first three. Suppose its answer were a convex average of the other binary answers with fixed weights. At any record where the average is zero, all positively weighted answers must be zero. At any record where it is one, all must be one. Thus every positively weighted answer must be that same row on every record.

An interior position therefore requires a further specification of what is being read.

## 175.4 The height of an unreadable choice

Allow D to copy A, B or C. Preserve the choice $J$ even when two of the marks agree. This enlarged comparison has twelve labeled alternatives. Each of the original four beginnings now has three extensions. The identity of the choice is part of this experiment’s complete record.

| A B C | D copies A | D copies B | D copies C | Retained average |
|:------------:|:----------------:|:----------------:|:----------------:|:------------------------:|
| 000 | 0 | 0 | 0 | 0 |
| 001 | 0 | 0 | 1 | $1/3$ |
| 010 | 0 | 1 | 0 | $1/3$ |
| 011 | 0 | 1 | 1 | $2/3$ |

D differs from A in four of the twelve alternatives. A differs from B in six. Hence $AD^2=4/6=2/3$. The same holds for B and C. D has squared height $2/3-1/3=1/3$ above the triangle.

Now group the twelve alternatives by the retained reading $q=(A,B,C)$. Within each group retain the total number of ones in D and the number of copies. Replace the individual D readings by their common mean. This gives $\bar D=(A+B+C)/3=G$. The enclosing average lies exactly at the centroid. The original D was binary in every realization. Its average can be fractional.

In the first beginning D never varies. In each of the remaining three its variance is $2/9$. The mean over all four beginnings is $1/6$. In the fixed AB unit this gives

$$
\boxed{\frac{(0+2/9+2/9+2/9)/4}{1/2}=\frac13=DG^2.}
\qquad\text{(175.2)}
$$

The first three readings span an affine plane. The positive height in (175.2) raises the affine dimension to three. Replacing D by its mean reduces the dimension to two. The twelve alternatives have remained the same throughout.

The distinction between losing the label and averaging the mark is essential. For the beginning `001`, a copy of A and a copy of B both give 0. A copy of C gives 1. If we erase $J$ while keeping the recorded marks and their multiplicities, the three readings of D remain $0,0,1$ and the height is unchanged. The height disappears when the retained reading assigns $1/3$ to all three alternatives in this group and performs the corresponding replacement in every other group.

### The change in squared distance under averaging

Let $q$ be a retained reading on the native alternatives. Let $P_q f$ be the mean of $f$ among the alternatives with that same reading, repeated on each of them. Use the same labeling convention within each class. Keep each class weighted by its native multiplicity. Return to the reference of (175.1). For $u=f-g$, the residual $u-P_q u$ sums to zero in every class. The cross term therefore vanishes on expanding the square.

$$
\boxed{d(f,g)^2=d(P_qf,P_qg)^2+
\frac1N\sum_\omega\big(u(\omega)-P_q u(\omega)\big)^2.}
\qquad\text{(175.3)}
$$

Equality of the two distances is equivalent to

$$
q(\omega)=q(\eta)\quad\Longrightarrow\quad
f(\omega)-g(\omega)=f(\eta)-g(\eta).
\qquad\text{(175.4)}
$$

This is the readability test of [Addendum 174, §174.7.1](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html) applied to a **difference**. The two answers can change together without changing that difference. For successive refinements, (175.3) telescopes. Each further reading restores precisely the mean square of the additional difference it resolves, without counting any earlier restoration twice.

In AB units every term in (175.3) is multiplied by two. Recalibrating after each projection could conceal a loss of distinguishability.

## 175.5 Arithmetic tensor geometry from the same comparison

A distance compares two reports. In *Arithmetic tensor geometry*, the geometric spectral value applies to a whole tensor. For the following class we can obtain that value directly by counting the histories of §175.2.

The enclosing description supplies two kinds of information.

- $Y$ gives the jointly permitted records on a finite list of labels $I$. It specifies the tensor. In our example these are the horizontal records of the four rows.
- $f_i$ gives the comparison made about label $i$ across the intact alternatives. In our example these are the relative starting marks. They specify how the labels become distinguishable.

Neither list alone supplies the other. The two rules of §175.1 keep $Y$ fixed.

Assume $Y$ is a subgroup of a finite product of abelian groups, or a translate of such a subgroup. Each record specifies one permissible combination of symbols. With $e_{a}$ the basis vector for symbol $a$ at the corresponding label, the indicator tensor is

$$
T_Y=\sum_{y\in Y}\bigotimes_{i\in I}e_{y_i}.
$$

For any subset $S$ of labels let $S^c$ be its complement. Let $\pi_S Y$ be the set of permitted readings on that part. Define

$$
\lambda(S)=\log_2\frac{|\pi_S Y|\,|\pi_{S^c}Y|}{|Y|}.
$$

Write the readings on $S$ as the rows of a matrix and the readings on $S^c$ as its columns. Put a 1 wherever the two readings occur together in $Y$ and a 0 elsewhere. The ratio inside the logarithm is the reciprocal of the compatibility fraction in (170.3) for this division of the labels.

For these families the ratio is also the rank of the matrix. Translation merely relabels the rows and columns. In the subgroup case let $K$ be the set of right readings that can accompany zero on the left. If $b$ can accompany $a$, the complete set of continuations of $a$ is $b+K$. Distinct continuation sets are disjoint and have the same size. Their indicator rows are linearly independent over any field. There are $|\pi_{S^c}Y|/|K|$ such sets, and $|Y|=|\pi_S Y|\,|K|$. This gives the stated ratio. We use $\lambda$ locally for the logarithm of this rank.

For example, a division of the four rows into two pairs admits $128$ records on each side. The rank is $128^2/8{,}192=2$. Its logarithm is one bit, the common parity. The starting alternatives have yet to enter this calculation.

Now take all accumulated readings $y_i=S_n(f_i)$ from **one common history**. For each integer threshold $k$ compare the labels above it with those at or below it. Sum $\lambda$ over the thresholds. For arbitrary real readings use the same formula with interval lengths.

$$
L_Y(y)=\int_{\mathbb R}\lambda(\{i:y_i>t\})\,dt.
$$

There are only finitely many nonzero intervals. For the common parity of the rows, every nontrivial cut has value one, so this is just the largest reading minus the smallest.

### Theorem 175.1. Successive comparisons recover the geometric value for code tensors

With the reference of §175.2, define the ratio

$$
H_n=\frac{\mathbb E\,L_Y((S_n(f_i))_{i\in I})}
{\mathbb E|S_n(\mathbf{1})|}.
$$

The limit of $H_n$ is precisely the geometric spectral value of the code tensor in the Gaussian cut formula of *Arithmetic tensor geometry*, for the labeled distances derived in (175.1).

**Proof.** In each alternative, divide the sum of its $n$ orientation choices by $\sqrt n$. The resulting list converges jointly to independent standard Gaussians $g_\omega$. The same list acts on all reports. Put

$$
Z_i=\frac1{\sqrt N}\sum_\omega g_\omega f_i(\omega).
$$

Dividing the numerator and denominator by $\sqrt{nN}$, the denominator tends to $\sqrt{2/\pi}$. The numerator tends to $\mathbb E L_Y(Z)$. Indeed, $L_Y$ is continuous and positively homogeneous. It is bounded by the largest cut value times the range of its inputs, whose normalized second moments are bounded. Thus convergence of expectations follows from uniform integrability. We obtain

$$
\lim_n H_n=\sqrt{\pi/2}\,\mathbb E L_Y(Z).
\qquad\text{(175.5)}
$$

The $Z_i$ are exactly the Gaussian projections of the derived lists $f_i/\sqrt N$. Formula (175.5) is the [preprint’s Gaussian cut formula](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6482-L6534), including its normalization. The Gaussian arose here from counting the permitted histories. No Gaussian weight was fitted. $\square$

The finite ratios are measurements of finite histories. They need not themselves satisfy every spectral axiom.

### Theorem 175.2. Preservation of the complete geometric value

Keep $Y$, the comparison unit and the weights fixed. Apply one common $P_q$ to the reports. Write $H_Y(f)$ for (175.5). Then

$$
H_Y(P_q f)\le H_Y(f).
$$

For a single shared binary answer, equality holds **exactly when every pairwise difference passes (175.4)**. For a finite abelian code or its translate, equality holds if and only if (175.4) holds for all pairs within each block of the finest decomposition of $Y$ into independent coordinate groups.

**Proof.** A zero cut has $\lambda(S)=0$. Across it all pairings are admitted. The function $h(S)=\log_2|\pi_S Y|$ is submodular. To see this, the projection of a uniform codeword is uniform on each image, since all nonempty fibers have equal size. The projections on $A$ and $B$ may be paired only over the same record on $A\cap B$. Counting those pairs gives

$$
|\pi_{A\cup B}Y|\,|\pi_{A\cap B}Y|\le |\pi_A Y|\,|\pi_B Y|.
$$

Consequently $\lambda(S)=h(S)+h(S^c)-h(I)$ is nonnegative, symmetric and submodular. The zero cuts are closed under union, intersection and complement. Their smallest nonempty members partition the labels. Call them blocks. Every zero cut is a union of blocks. Successive exact splits at zero cuts show that the corresponding groups of coordinates are independent, and none splits further.

Next, $L_Y$ is a seminorm. Sort the readings in decreasing order. For a permutation $i_1,\ldots,i_m$ write $S_j=\{i_1,\ldots,i_j\}$, with $S_0$ empty. Telescoping the gaps between sorted readings gives

$$
L_Y(y)=\max_{\text{orders}}\sum_{j=1}^m y_{i_j}
\big(\lambda(S_j)-\lambda(S_{j-1})\big).
$$

Indeed, swapping an adjacent inverted pair to put the larger reading first changes the expression by the positive gap between the readings times a nonnegative submodularity difference. A maximum of linear forms is convex. Symmetry of the cuts gives $L_Y(-y)=L_Y(y)$. From the positive gaps in the threshold formula, $L_Y(y)=0$ exactly when every strict upper level set is a zero cut. Equivalently, $y$ is constant within each block.

In (175.5) decompose $Z=X+W$ using the averaged reports and their residuals. Every averaged report is orthogonal to every residual, by summation in the common classes. Thus the Gaussian lists $X$ and $W$ are independent. For fixed $x$, symmetry of $W$ and convexity give

$$
\mathbb E L_Y(x+W)\ge L_Y(x).
$$

If $W$ is almost surely constant within each block, its addition changes nothing. Otherwise the inequality is strict at $x=0$. It stays strict in a neighborhood by continuity. A centered Gaussian $X$, even a degenerate one, has positive probability there. The averaged inequality is then strict.

Finally $W_i-W_j$ has variance equal to the final term of (175.3). It vanishes exactly when $f_i-f_j$ passes (175.4). This proves both directions. $\square$

For one shared bit every nontrivial cut is positive and there is a single block. For a completely independent product every block is a singleton and the value is zero. This last case explains why the condition must refer to the relationship the tensor actually shares.

A useful consequence follows. With a fixed code and fixed reports, successive refinements of a common retained reading give nondecreasing geometric values. If the domain is finite they stabilize, and Theorem 175.2 identifies what may still be unreadable at equality. The squared distance increments in (175.3) add. The whole tensor value in (175.5) need not have that additive decomposition.

## 175.6 An independent derivation of the quadratic form

The recurrence in §175.2 gives a quadratic measure. We can also ask which features of that measure follow from the spectral requirements in the arithmetic preprint, independently of the sign histories and the central limit theorem.

In the preprint a spectral point assigns values to tensors. The values multiply under tensor products, add under direct sums and cannot increase under linear maps applied separately at each site. A geometric measurement is a positive multiple of the base-two logarithm of such a value. A binary *wire* shares one two-valued index between two labels. Its scaled logarithmic value measures their separation. A modular spectral evaluation respects the arithmetic comparison allowing both a small error in ordinary norm and an integral error divisible by a prescribed power of two.

Take every integer-valued comparison on $\Omega$. Allow pointwise addition of reports. Suppose a common system of the paper’s modular spectral evaluations is available on these labels. Write $D(a,b)$ for the value of sharing a single binary index between two labels. Take the same scaled evaluation on each finite enlargement, with old values preserved. Require the following symmetries and calibration.

1. Adding the same report to both sides preserves $D$.
2. A group of permutations acts transitively on the $N$ equally counted alternatives and preserves the wire values. Reversing the signs of both reports on any single alternative also preserves them.
3. Repeating the unit contrast coherently has a positive limiting value per repetition.

The signs and permutations concern comparisons applied jointly to all reports. They need not be symmetries of every underlying physical state. A coherent repetition $mf$ repeats exactly the same report. The histories used for the averages in §175.2 allow fresh orientation choices. These are different operations.

### Theorem 175.3. The normalized stable distance is forced under these conditions

Let $p(a)=\lim_{m\to\infty}D(0,ma)/m$. Then

$$
\boxed{\frac{p(f-g)^2}{p(\mathbf{1})^2}
=\frac1N\sum_\omega(f(\omega)-g(\omega))^2.}
$$

**Proof.** Contracting wires gives the triangle inequality. Translation invariance makes the sequence $D(0,ma)$ subadditive in $m$. Its normalized limit exists and $p(ka)=|k|p(a)$ for integer $k$. For the limit claim, divide $m$ by any fixed positive block length. The remainder costs a bounded amount, so the limit superior is at most the cost per copy of every block, and hence equals the infimum.

The arithmetic paper’s extension and squared midpoint results imply the quadrilateral inequality. The sum of squared diagonals is at most the sum of squared sides. Indeed, use the midpoint of one diagonal in the squared midpoint inequality for each of the other two vertices, and bound the other diagonal by the path through that midpoint. The four original labels retain all their wire values in the extension.

Apply this to $0,ma,m(a+b),mb$ in that cyclic order, divide by $m^2$ and pass to the limit. Put $Q=p^2$. We obtain

$$
Q(a+b)+Q(a-b)\le 2Q(a)+2Q(b).
$$

Now apply the same inequality to $a+b$ and $a-b$. Since $Q(2a)=4Q(a)$, it gives the reverse inequality. This proves the parallelogram identity.

For reports with disjoint support, reversing one support gives $Q(a+b)=Q(a-b)$, hence $Q(a+b)=Q(a)+Q(b)$. Split a report into its separate entries. Transitivity gives the same coefficient to each entry, and integer scaling squares each amplitude. Dividing by $Q(\mathbf{1})>0$ gives the formula. $\square$

The paper’s [existence theorem for modular flats and its Hilbert-space corollary](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1182-L1204) provide a simultaneous realization of these assumptions on the resulting geometry. This is a consistency witness for the entire arithmetic comparison, including its two kinds of approximation error. The proof of Theorem 175.3 did not choose a Euclidean distance in advance.

If exact repetition already has additive wire cost, the original distance equals the stable one up to calibration. In general the theorem identifies what survives repetition. It does not require every finite measurement to be linear.

### Dependence on the hypotheses

- **Sign reversal.** With only one global reversal the additional term $\beta(\sum f)^2$ can be added to $\sum f^2$ for $\beta>0$. It still gives a Hilbert geometry, with different relative lengths. The off-diagonal terms have retained a common direction.
- **Common weight.** If alternatives are inequivalent, different positive weights on their squared differences are possible. Unequal extension multiplicity can supply those weights.
- **Persistence.** If every pair of distinct reports has length one, the reports can be represented as mutually equidistant points in a Hilbert space. Yet every limiting cost per coherent repetition is zero. Finite distinguishability alone supplies no stable unit.
- **Compatibility across successions.** If the same orientation vector must repeat in every round, the limiting normalized measurement can be $\mathbb E|\sum_\omega\epsilon_\omega f(\omega)|/\mathbb E|\sum_\omega\epsilon_\omega|$. On two alternatives the report $(1,0)$ then has length one, versus $1/\sqrt2$ from independent rounds. The locked orientations do not meet all the spectral requirements above.

## 175.7 Scope of the construction in the full arithmetic theory

### Extension of the original comparisons

OpenAI’s *Arithmetic tensor geometry* begins its abstract construction with comparisons on parties. The value of sharing a bit supplies a distance. Two parties with the matrix rank evaluation give a unit segment. The preprint’s [insertion lemma](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1056-L1062) permits any specified division $\rho,1-\rho$ of that segment while preserving **all** earlier evaluations. Repeated midpoint insertion and completion produce geodesics. The paper proves existence in every finite Euclidean dimension by a further argument.

There is a direct limit on uniqueness here. A third label one half of the way across, and a third label one third of the way across, can both extend the same two-party evaluations. The older comparisons do not choose between them. The construction here uses an added enclosing comparison to make the choice.

### Passing from stable wire lengths to a complete space

The stable metric in Theorem 175.3 supports the same code value as Theorem 175.1 for any modular system satisfying §175.6. The following argument makes the limiting step explicit.

Take a finite list of rational reports $x_i$. For a rational tensor $T$, evaluate it at the integer reports $m x_i$ for $m=j!$ large enough to clear denominators. Divide its scaled logarithmic value by $m p(\mathbf{1})$. The wire values converge by Theorem 175.3. On any fixed list the value of the common binary label lies between the diameter and any spanning tree length. Every nonzero rational tensor has a finite decomposition into simple tensors, so its value lies between zero and the common label value times the binary logarithm of the number of terms.

There are countably many finite rational lists and rational tensors. Boundedness gives a single subsequence on which all these values converge. When the limiting diameter is positive, division by the limiting common label value and exponentiation to base two recover a spectral point. The spectral identities and modular monotonicity inequalities are closed under this limit. When the diameter vanishes all nonzero prices vanish. Compatibility between finite lists persists. The [wire transport inequality](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L593-L630) extends the values continuously to the metric completion of the rational reports.

By Theorem 175.3 that completion is a full Euclidean space. The Gaussian cut formula therefore fixes every code value there. All convergent subsequences agree on those values, so the scaled code values converge along the factorial sequence without a choice of subsequence. This is a mathematical existence and uniqueness result for the indicated code values. The extraction gives no general algorithm for evaluating an arbitrary tensor.

### Averaging and the values of arbitrary rational tensors

Fix any one of the distance-invariant, jointly convex modular systems furnished by the [Hilbert-space corollary](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1197-L1203). For every nonzero rational tensor $T$ the value cannot increase when all its reports are averaged on the same classes with the same weights.

To prove this, write $P=P_q$. In the geometry of (175.1) it is the orthogonal projection to the class-constant reports, since every residual sums to zero on every class. The simultaneous reflection $R=2P-I$ preserves all labeled distances. By joint convexity and invariance,

$$
H(T;Pf)=H\big(T;(f+Rf)/2\big)
\le \tfrac12 H(T;f)+\tfrac12 H(T;Rf)=H(T;f).
$$

There is an exact criterion for preserving **the entire table of values of all rational tensors on these labels**. It survives unchanged if and only if every pairwise difference passes (175.4). Sufficiency follows from equality of all labeled distances. Necessity follows by testing the binary wire on each pair, with trivial factors elsewhere, and applying (175.3).

This statement concerns the entire table in a fixed invariant system. A particular tensor might ignore some differences. Theorem 175.2 tells us exactly which ones it ignores in the code case.

### The direct-sum obstruction

There is an exact negative test in the paper. Use three successive integer reports $0,1,2$ on a single alternative. Let one tensor share a bit between the first two and another share a bit between the last two. Each has value 1, and the common-label value on all three parties is 2.

In their direct sum, taken in disjoint blocks at all three parties, each of the two nontrivial successive cuts has rank 3. The cut calculation gives $2\log_2 3=\log_2 9$. A spectral point must add on direct sums before taking the scaled logarithm. It requires

$$
2\log_2(2^{1/2}+2^{1/2})=3=\log_2 8.
$$

The answers differ. The summed cut formula alone cannot be a spectral evaluation on all tensors. This is the [preprint’s direct-sum obstruction](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L522-L541) with a binary label.

The full arithmetic comparison uses the family of all modular spectral points. Recovering one geometric system on the generated flat does not establish that it detects every comparison in that family. The construction establishes an explicit calculation for the code class, the forced stable wire metric under §175.6, and the existence of a compatible extension by the cited theory.

## 175.8 Finite verification and analytic limits

One further check keeps the joint values through every finite stage. For the table of §175.1 let $U,V,W$ be sums of $n$ independent signs on the second, third and fourth beginnings. In both deterministic rules the first beginning is all zeros. Its orientations remain counted, but cancel from the ratio.

| Rule | Accumulated A, B, C, D |
|:------------------------------|:-------------------------------------------------------------------:|
| Majority | $(0,V+W,U+W,W)$ |
| Odd parity | $(0,V+W,U+W,U+V)$ |

For the one shared bit the numerator is the expected range of these four readings. The reference AB gives $d_n=\mathbb E|V+W|=\mathbb E|U+V|$ by exchangeability. All expectations are exact averages over sign histories. The denominator is the same for the two rules.

| Complete rounds | Majority | Odd parity |
|-------------------------------------:|------------------------------:|------------------------------:|
| 1 | 1.750000 | 2.000000 |
| 2 | 1.541667 | 1.833333 |
| 3 | 1.637500 | 1.850000 |
| 16 | 1.569512 | 1.826783 |
| 128 | 1.573609 | 1.824812 |
| 2,048 | 1.574163 | 1.824539 |
| Analytic limit | **1.574200** | **1.824520** |

The majority sequence oscillates at the first resolutions. The proof of convergence is (175.5), independent of these numerical checks. Increasing the number of rounds is different from refining a retained reading in Theorem 175.2.

### Exact finite calculation

Let $a\ge b\ge c$ be the ordered magnitudes of $U,V,W$. The parity range is $a+b$, since all six pairwise separations are the absolute values of sums and differences of pairs. In the majority case subtract $W$ from all four answers. The resulting list is $(-W,V,U,0)$. Holding the magnitudes fixed and averaging the signs gives range $a+b$ half the time, $a+c$ one quarter and $a$ one quarter, counting tied outcomes with their combined weights. Conditional on the ordered magnitudes, the mean of $|U+V|$ is $(2a+b)/3$. For a selected pair the mean over its signs is the larger of its two magnitudes, and all three pairs are equally weighted. Thus

$$
H_{M,n}=\frac32+\frac{\mathbb E c}{4d_n},
\qquad
H_{P,n}=\frac{3\mathbb E|U|-\mathbb E c}{d_n}.
$$

The minimum $c$ reaches a positive integer $k$ precisely when all three magnitudes reach $k$. Independence therefore gives

$$
\mathbb E c=\sum_{k=1}^n \Pr(|U|\ge k)^3.
$$

The last expression uses just binomial tails. It makes the calculation feasible without enumerating all $2^{4n}$ histories.

### Closed limits

Let $\phi$ and $\Phi$ be the standard normal density and distribution function. In the limit the denominator after division by $\sqrt n$ is $2/\sqrt\pi$. The majority range becomes the range of three independent standard normal readings and zero. For parity the three nonzero readings have covariance 2 on the diagonal and 1 off it. They have the law of three independent standard normals each minus the same fourth independent standard normal. Restoring that common offset gives the range of four independent normals.

Symmetry gives twice the expected maximum in each case. After normalization the two integrals are

$$
H_M=3\sqrt\pi\int_0^\infty x\phi(x)\Phi(x)^2\,dx,
\qquad
H_P=4\sqrt\pi\int_{-\infty}^\infty x\phi(x)\Phi(x)^3\,dx.
$$

Integrate by parts using $x\phi=-\phi'$. The density $2\sqrt\pi\phi^2$ is that of $B$ with mean zero and variance $1/2$. For mutually independent $B,X,Y$, with $X,Y$ standard normal, the remaining terms are $3\Pr(B>0,B-X>0)$ and $6\Pr(B-X>0,B-Y>0)$. Their correlations are $1/\sqrt3$ and $1/3$. For a centered nondegenerate Gaussian pair of correlation $r$, rotational symmetry of two independent normals gives positive-quadrant probability $1/4+\arcsin(r)/(2\pi)$ by the angle of the two half-planes. Including the lower-end term of the first integral gives

$$
H_M=\frac{3}{4\sqrt2}+\frac34+
\frac{3}{2\pi}\arcsin(1/\sqrt3),
\qquad
H_P=\frac32+\frac{3}{\pi}\arcsin(1/3).
$$

### Local verification

The finite verification uses exact integer and rational arithmetic. The values in the convergence table are rounded to six decimal places. For direct reproduction of the tail sums, $\Pr(U=n-2j)=2^{-n}\binom nj$ for $0\le j\le n$.

- The verification reconstructs all 32,768 native realizations for each of the two deterministic rules and tests all 14 ordered cuts of the four rows.
- It enumerates all sixteen binary D columns and checks the four examples with rational arithmetic. It also constructs the two disjoint tensor blocks of §175.7 and verifies the direct-sum rank obstruction over the rationals.
- It counts 69,904 orientation histories directly for the first four rounds. For the longer runs it independently checks the order-statistic formulas against one-sided binomial tail sums.
- It checks submodularity, the ordered formula and the zero set of $L_Y$ on the cut profiles of all 372 nonempty binary affine families of lengths one through four. There are 11,930 checks of the ordered formula and its kernel on integer lists with entries from $-2$ to $2$.

These finite checks support the derivations. They do not verify the preprint independently.

## 175.9 Area before radius

The construction begins with the alternatives admitted by the enclosure, the attribution of each answer to a complete alternative and the rule for repeating the comparison. A distance becomes available after these relationships have been specified. No prior position is needed.

For finite abelian codes and their translates, successive comparison recovers the entire Gaussian cut value. The arithmetic preprint supplies the existence of a compatible extension to general rational tensors. The direct-sum calculation in §175.7 establishes the limit of the cut formula itself.

The two deterministic rules in §175.1 preserve the count of continuations while changing the height. The copy experiment in §175.4 preserves the complete alternatives while changing the resolution at which they are read. In the first case the enclosing relationship changes. In the second, a distinction within the relationship becomes unreadable.

This gives a precise instance of *area before radius* in the sense of Addendum 167. The enclosing comparison supplies a quadratic measure of distinction. Its square root gives a length in a specified unit. A physical ruler, a clock and the dimension of physical space require further conditions.

**The squared height of the fourth reading is the mean square of the differences between the individual copies and their retained average, in the same calibration.** Equation (175.3) generalizes that identity to any pair of readings. Theorem 175.2 determines when the complete geometric value must register it.

## Sources and scope

- Josh E. Baker, R²D [Addendum 167, §167.10](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-167-multiplicity-before-geometry.html), [170, §§170.3–170.7](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html), [171, §§171.7–171.9](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-171-what-counts-as-one-replacement.html), [172, §§172.2–172.5](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-172-what-does-multiplication-preserve.html) and [174, §174.7.1](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html).
- OpenAI, [*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L10-L54), November 24, 2026 edition, Theorem 1.1.
- OpenAI, [*Arithmetic tensor geometry*](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), December 11, 2026 edition. See [wire prices and the squared midpoint inequality](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L593-L667), [modular comparison](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L967-L983), [geodesic extension and modular flats](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1140-L1204), and [the Gaussian cut formula](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6482-L6534).
- For the probabilistic limit used to evaluate finite counts, see Jon A. Wellner, [*Convergence in Distribution*, Chapter 11](https://sites.stat.washington.edu/jaw/COURSES/520s/522/HO.522.20/ch11c.pdf), §2, Theorem 2.4.

The Gaussian cut formula, spectral extension results and direct-sum example are drawn from the cited preprints. The recurrence in §175.2, the fourth-row experiments and the deductions in Theorems 175.1–175.3 form the comparison developed in this addendum.
