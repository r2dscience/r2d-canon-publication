---
r2d_id: "addendum-177"
title: "R²D Addendum 177 — Boltzmann’s Table and the Meaning of Multiplicity"
subtitle: "The Relationship Preserved in a Count"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 177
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

**Before we can count the ways of realizing one state, we have to establish which changes leave it the same state.** Boltzmann recorded that relationship in the middle column of his table. He recorded the number of ways of satisfying it in the last column.

<a id="what-the-middle-column-contains"></a>

## 177.1 Two distributions with the same multiplicity

In Section I of his [1877 paper](https://doi.org/10.3390/e17041971), Boltzmann distributed seven units of kinetic energy among seven molecules. Each digit in the middle column gives the energy of one molecule. Sorting the digits puts all assignments with the same distribution of energies in one row.

| Row | Distribution | Labeled arrangements |
|----:|:------------:|---------------------:|
| 9 | 0001114 | 140 |
| 11 | 0001222 | 140 |

In row 9, three molecules have zero energy, three have one unit each and one has four units. There are seven choices for the molecule with four units. Of the remaining six we can choose the three with one unit in twenty ways. In row 11 we choose the molecule with one unit and then the three with two units. Both calculations give $7\cdot20=140$.

Boltzmann called an assignment of energies to individual molecules a *complexion*. I will call it a labeled arrangement. A distribution specifies the number $w_j$ of molecules at each energy level $j$. For $n$ molecules and $E$ units of energy,

$$
\sum_{j\ge0}w_j=n,\qquad \sum_{j\ge0}j w_j=E.
\qquad\text{(177.1)}
$$

Permuting the labels of molecules at the same level leaves an arrangement unchanged. The number of arrangements of a distribution $x$ is its multiplicity,

$$
m(x)=\frac{n!}{\prod_{j\ge0}w_j!}.
\qquad\text{(177.2)}
$$

Interchanging the energies of two molecules at different levels changes the labeled arrangement and preserves the distribution. Replacing row 9 with row 11 changes the distribution and preserves its multiplicity. **The number 140 is exact. It leaves the identity of the distribution unresolved.**

<a id="one-further-unit"></a><a id="four-histories-of-one-arrangement"></a>

## 177.2 Adding one unit to one molecule

We can measure the difference between the two distributions by adding one unit of energy to one molecule and leaving every other energy unchanged. This comparison between successive tables is an extension of Boltzmann’s example. His table uses levels zero through seven. Here the energies can be any nonnegative integers consistent with the new total. The rule specifies which changes are allowed. It assigns no rates or probabilities.

Each row gives $140\cdot7=980$ ways to select a starting arrangement and a recipient. Several of these choices can yield the same final arrangement.

For example, in row 9 there are $140\cdot3=420$ ways to give the unit to a molecule at zero. The result has two zeros, four ones and a four. Each of the four molecules now at one could have received the unit. The 420 choices therefore give $420/4=105$ distinct final arrangements.

<a id="where-the-two-counts-of-665-differ"></a>

## 177.3 The distribution of the final arrangements

Each occupied level $j$ gives one successor distribution $y_j$ when a molecule at that level receives the unit. All changes giving the same successor form one branch. Each starting arrangement offers $w_j$ choices of recipient. Each final arrangement has $w_{j+1}+1$ possible recipients whose energy we can lower to recover a starting arrangement. Counting the same changes in both directions gives

$$
m(x)w_j=m(y_j)(w_{j+1}+1).
\qquad\text{(177.3)}
$$

| Row | Change | Result | Choices | Per endpoint | Endpoints |
|----:|:------:|:------:|--------:|-------------:|----------:|
| 9 | $0\to1$ | 0011114 | 420 | 4 | 105 |
| 9 | $1\to2$ | 0001124 | 420 | 1 | 420 |
| 9 | $4\to5$ | 0001115 | 140 | 1 | 140 |
| 11 | $0\to1$ | 0011222 | 420 | 2 | 210 |
| 11 | $1\to2$ | 0002222 | 140 | 4 | 35 |
| 11 | $2\to3$ | 0001223 | 420 | 1 | 420 |

An endpoint is a distinct final arrangement. The two rows give the same total,

$$
105+420+140=210+35+420=665.
\qquad\text{(177.4)}
$$

The 315 extra choices in row 9 all come from endpoints reached four ways. In row 11, 210 come from endpoints reached twice and 105 from endpoints reached four ways. A single distinction suffices to identify the starting row. Only row 11 permits exactly two ways of reaching the same endpoint.

<a id="recovering-boltzmanns-table"></a>

## 177.4 Recovery of the fifteen distributions

The fifteen distributions in Boltzmann’s table have seven distinct numerical multiplicities. Counting the total number of endpoints after one addition gives fourteen distinct totals. Rows 9 and 11 are the only pair that still agree.

Keeping the endpoints grouped by their final distribution distinguishes all fifteen rows. Even after the energy labels are removed, the group sizes for row 9 are 105, 140 and 420. For row 11 they are 35, 210 and 420. Appendix A gives the complete table.

This comparison identifies a row in a known table. Every one of its original labeled arrangements remains possible.

<a id="when-the-next-table-is-insufficient"></a><a id="what-survives-in-the-record"></a>

## 177.5 The record of successive additions

At eight units, the same seven molecules have 21 possible distributions. Their lists of endpoint counts take nineteen distinct values. Two pairs of distributions require a second addition.

| Starting distributions | Endpoint counts after one addition |
|:-----------------------|:----------------------------------|
| 0000026 and 0000035 | 42, 42, 210 |
| 0000125 and 0000134 | 105, 210, 210, 420 |

In the first pair, two additions to the three in 0000035 give 0000055. The two fives can be assigned to seven molecules in 21 ways. The two and the six in 0000026 are too far apart to meet in two additions. No distribution reached from that row in two steps has multiplicity 21.

In the second pair, each row has one branch with 105 endpoints. Continuing that branch gives groups of 105, 210 and 420 in the first case and 105, 210 and 210 in the second. The relationship of each group to its parent distinguishes the rows.

Let the depth $d$ count successive additions. At depth zero the record gives the original multiplicity. Each further comparison retains the record of every successor $y$ with the distribution $x$ from which it arose.

$$
R_0(x)=m(x),\qquad
R_{d+1}(x)=\big(m(x),\,\{\!\{R_d(y):x\to y\}\!\}\big).
\qquad\text{(177.5)}
$$

The double braces denote an unordered list with repetitions. Two successors with identical records contribute two entries. The record contains no energy labels or molecular names.

<a id="the-branch-that-cannot-reach-the-first-equality"></a>

## 177.6 Equality as a reference for recovery

**Theorem 177.1.** For fixed $n\ge2$ and $E\ge0$, the record (177.5) determines the original distribution by the first depth $D$ at which any branch has multiplicity one. A depth of $(n-1)E$ always suffices.

A distribution has a single labeled arrangement when all the energies are equal. Since we can only add energy, the first equality occurs when every molecule has reached the original maximum $M$. The energy required to bring them all to that level gives

$$
D=nM-E,\qquad M=\frac{E+D}{n}.
\qquad\text{(177.6)}
$$

The first equality supplies a common reference for every branch. At each earlier step along a path to that equality, adding a unit to a molecule already at $M$ puts equality out of reach at depth $D$. All such additions give a single successor distribution. Every other successor still permits equality on time.

If $k$ molecules are already at $M$, each starting arrangement offers $k$ ways to put one molecule at $M+1$. Only that molecule could have received the unit. Equation (177.3) now gives

$$
k=\frac{m(\text{successor that misses earliest equality})}
        {m(\text{parent})}.
\qquad\text{(177.7)}
$$

<a id="reading-the-original-energies-back"></a><a id="what-supplies-the-reference"></a>

## 177.7 The energies recovered from the record

Row 11 first reaches equality after seven additions. Its maximum is $(7+7)/7=2$. Of its three successors, only the one with 420 arrangements cannot reach equality at depth seven. The ratio $420/140=3$ gives the number of molecules already at two. Row 9 first reaches equality after 21 additions. Its maximum is four and its corresponding ratio is $140/140=1$.

Write the original energies in decreasing order, $x_1\ge\cdots\ge x_n$. Among paths to earliest equality, let $t_j$ be the first depth at which at least $j$ molecules have reached $M$. Set $t_0=0$. Raising the $j$ largest energies to $M$ requires the fewest additions. Each successive difference in depth therefore measures one original energy deficit.

$$
t_j=\sum_{i=1}^{j}(M-x_i),\qquad x_j=M-(t_j-t_{j-1}).
\qquad\text{(177.8)}
$$

| Row | First depths $t_j$ | Increments | Recovered energies |
|----:|:---------------------|:-------------------|:-------------------|
| 9 | 0, 3, 6, 9, 13, 17, 21 | 0, 3, 3, 3, 4, 4, 4 | 4, 1, 1, 1, 0, 0, 0 |
| 11 | 0, 0, 0, 1, 3, 5, 7 | 0, 0, 0, 1, 2, 2, 2 | 2, 2, 2, 1, 0, 0, 0 |

With $n$ known, the record alone gives the differences from the maximum. Adding the same integer to every energy preserves every comparison whenever the shifted energies remain permissible. The total $E$ fixes this common shift. A physical measurement also requires calibration of the energy unit.

<a id="how-far-away-can-a-distinction-be"></a>

## 177.8 The delay before a difference becomes readable

**Theorem 177.2.** For every integer $d\ge1$ there are two distributions of the same total among seven molecules whose records agree through depth $d$ and first differ at depth $d+1$.

A gap between occupied levels can delay a distinction. For example, the two highest energies in 0000035 can meet after two additions. In 0000026 they require four. Increasing the separation lets the records agree for arbitrarily many steps. Appendix B proves both theorems.

Every specified finite distribution can be recovered. The required number of additions can grow without bound as the total increases. This delay differs from the undecidability discussed in Addendum 174, where a statement can remain undecided in a given formal theory.

<a id="what-is-primitive-in-a-multiplicity"></a>

## 177.9 Multiplicity and the relationship that defines it

In R²D a macrostate is a distinction readable at an enclosing boundary. Each complete assignment compatible with it is a formal microstate. Multiplicity is primitive in the sense that it includes the many ways of being **One** together with the relationship that makes them equivalent.

Let $\pi$ assign each labeled arrangement to its distribution $x$. The class of arrangements, its size and the dimensionless logarithmic count of Part I are

$$
\pi^{-1}(x),\qquad m(x)=\left|\pi^{-1}(x)\right|,\qquad S(x)=\ln m(x).
\qquad\text{(177.9)}
$$

The logarithm is reversible. The distinction between rows 9 and 11 was already lost when we replaced each class by its size. We recovered it because the rule for adding energy preserved a relationship between successive classes.

The same two tables give a different result if all eight units can be redistributed freely after the addition. Every starting row then leads to all 3,003 labeled arrangements at eight units. Every row gives the same list of successor multiplicities. **The condition that six molecular energies remain unchanged made the original distribution readable.**

<a id="the-direction-of-mathematical-explanation"></a><a id="what-did-boltzmann-count"></a>

## 177.10 The direction of explanation

When I count myosin molecules in muscle, I count a molecule before and after a change in its conformation as the same molecule. When I measure the distribution of conformations, that same change moves the molecule from one class to another. The relationship being counted determines which changes my measurement must preserve. R²D extends Boltzmann’s treatment of multiplicity to the identity of the unit I count.

The three numbers 140, 980 and 665 fit both rows. An AI given those numbers has no basis for selecting one row over the other. The sizes of the groups of final arrangements settle the distinction in a single comparison.

This is *area before radius*. **Boltzmann’s middle column specifies the relationship that gives the number in the last column its meaning.**

<a id="verification-and-sources"></a>

## Mathematical appendix

### A. The complete comparison at seven units

For each distribution $x$, $L(x)$ lists the multiplicities of its successors in increasing order. Its sum $U(x)$ counts distinct labeled endpoints because different distributions have disjoint sets of arrangements. The first three columns reproduce Boltzmann’s table by calculation.

| Row | Distribution | $m(x)$ | $U(x)$ | $L(x)$ |
|----:|:------------:|-------:|-------:|:-----------------------|
| 1 | 0000007 | 7 | 49 | 7, 42 |
| 2 | 0000016 | 42 | 189 | 42, 42, 105 |
| 3 | 0000025 | 42 | 294 | 42, 42, 210 |
| 4 | 0000034 | 42 | 273 | 21, 42, 210 |
| 5 | 0000115 | 105 | 455 | 105, 140, 210 |
| 6 | 0000124 | 210 | 945 | 105, 210, 210, 420 |
| 7 | 0000133 | 105 | 525 | 105, 210, 210 |
| 8 | 0000223 | 105 | 630 | 105, 105, 420 |
| 9 | 0001114 | 140 | 665 | 105, 140, 420 |
| 10 | 0001123 | 420 | 1,470 | 210, 420, 420, 420 |
| 11 | 0001222 | 140 | 665 | 35, 210, 420 |
| 12 | 0011113 | 105 | 567 | 42, 105, 420 |
| 13 | 0011122 | 210 | 735 | 105, 210, 420 |
| 14 | 0111112 | 42 | 154 | 7, 42, 105 |
| 15 | 1111111 | 1 | 7 | 7 |

<a id="what-was-checked"></a>

**Finite verification.** Counting all labeled arrangements and all recipients gives the same results as computing the occupancies and applying (177.3) to each occupied level. The last three columns give the numbers of distinct values of $m$, $U$ and $L$.

| Units | Distributions | Arrangements | Choices | $m$ | $U$ | $L$ |
|------:|--------------:|-------------:|--------:|----:|----:|----:|
| 7 | 15 | 1,716 | 12,012 | 7 | 14 | 15 |
| 8 | 21 | 3,003 | 21,021 | 8 | 18 | 19 |

At eight units, two successive comparisons separate all 21 distributions. Both small tests succeed even if the original multiplicity is omitted. For 0000026 the top two entries remain distinct after two additions. They have at least $7\cdot6=42$ assignments unless a lower entry rises to meet the two. That case gives 0000226 with 105 arrangements. Neither possibility gives 21.

### B. Proofs of recovery and delay

**Proof of Theorem 177.1.** The record determines the paths reaching multiplicity one at the earliest depth $D$. Mark these paths by tracing back from every such endpoint. If $D=0$ the distribution is uniform. Otherwise the maximum at every marked position is $M$. Increasing it would force the final total above $nM$. Each increase below $M$ reduces the total deficit by one, leaving exactly enough additions to reach equality. Thus every marked parent has exactly one unmarked successor.

The record supplies both multiplicities in (177.7), so it determines $k$ at every marked parent. At the marked endpoints $k=n$. The first depth at which any marked position has $k\ge j$ is therefore observable from the record. To reach that many molecules at $M$ requires at least the sum of the $j$ smallest deficits. Filling these deficits first attains the bound on a marked path. Equation (177.8) recovers all entries. Since $M\le E$, (177.6) gives $D\le(n-1)E$. $\square$

**Proof of Theorem 177.2.** Give five molecules zero energy in each distribution. Assign the remaining two the energies $(d+2,2d+5)$ in A and $(d+3,2d+4)$ in B. Both totals are $3d+7$.

During the first $d$ additions the five lower entries remain below the two upper entries, which remain distinct. Pair each change among the lower five with the same change in the other distribution. Pair changes to the smaller upper entry with one another and do likewise for the larger. This pairs the successors in both directions at every step. Corresponding occupancies have the same multiplicities by (177.2), giving identical records through depth $d$.

At depth $d+1$, B can have two equal upper entries by assigning all additions to the smaller one. This gives $7!/(5!\,2!)=21$ arrangements. In A the upper entries are still distinct and above the other five. Assigning them alone gives 42 choices, so every multiplicity in A is at least 42. The records first differ at this depth. $\square$

**Reconstruction check.** With only $n$, $E$ and (177.5) through the first multiplicity of one, the calculation recovered all 309 distributions for $2\le n\le7$ and $0\le E\le8$. The largest stopping depth was 48. The paired records in Theorem 177.2 were checked for $1\le d\le12$.

<a id="historical-source-and-canonical-connections"></a>

## Sources and canonical connections

1. Ludwig Boltzmann, 1877, [*On the Relationship between the Second Fundamental Theorem of the Mechanical Theory of Heat and Probability Calculations Regarding the Conditions for Thermal Equilibrium*](https://doi.org/10.3390/e17041971). English translation by Kim Sharp and Franz Matschinsky, *Entropy* 17 (2015), 1971–2009. See Section I, especially the table on p. 1978 and equations (1)–(3). The one-unit comparisons and recovery theorems are developed in this addendum.
2. Josh E. Baker, R²D, [Part I, §§3.1–3.2](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md) and [We’ve been counting backward](https://r2dscience.github.io/r2d-canon-publication/introduction/). The count boundary and the distinction between One and one.
3. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md) and [167, §§167.2 and 167.10](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md). Enclosing priority, common assignments and the distinction between a count and its representation.
4. Addenda [170](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html), [171](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-171-what-counts-as-one-replacement.html), [172](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-172-what-does-multiplication-preserve.html), [173](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-173-what-is-a-prime-number.html) and [174](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html). Readability, recurrence, multiplication, primes and logical resolution.
5. [Addendum 175](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-175-can-a-count-have-a-height.html), §§175.4 and 175.9, and [Addendum 176](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-176-what-must-agree-across-all-primes.html), §§176.4 and 176.10. The height lost in averaging over copies and the requirement of one change of basis across all primes.
