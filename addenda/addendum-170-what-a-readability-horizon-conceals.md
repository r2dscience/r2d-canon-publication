---
r2d_id: "addendum-170"
title: "R²D Addendum 170 — Multiplicity at a Readability Horizon"
subtitle: "The Relationships Preserved in a Partial Record"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 170
text_status: "authoritative"
review_status: "author_approved"
publication_status: "approved_pending_deployment"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-13"
revision_date: "2026-12-19"
canon_revision: "2026-09-25"
approval_date: "2026-12-19"
promotion_basis: "explicit_author_authorization_2026-12-19"
---

**Josh E. Baker** · Revised December 19, 2026  
**Status** Author-approved for canon publication

<a id="r²d-addendum-170-what-a-readability-horizon-conceals"></a>

**A relationship can remain in effect after we lose the ability to measure its value.** In R²D the limit of a particular measurement is a readability horizon. The enclosing relationship continues to determine which realizations we can count together.

<a id="what-can-we-know-about-a-distinction-we-cannot-read"></a>

## 170.1 Measuring a change without measuring the initial value

I measure the displacement of two points along a straight muscle fiber. If both move the same distance in the same direction, the segment between them has its original length. I can establish that result without knowing the length of the segment.

One measurement of the final length would now give me the initial length as well. The two displacement records tell me exactly how to use that additional measurement.

A finite count gives the same result. Each of two rows contains five marks. A mark can be light or dark, represented by 0 or 1. A comparison along a row records 0 when neighboring marks agree and 1 when they differ. The instrument makes four comparisons per row. It cannot compare one row with the other.

| Upper row | Lower row | Upper record | Lower record | Relation at both ends |
|:-----------:|:-----------:|:--------------:|:--------------:|:----------------------:|
| `01100` | `00100` | `1010` | `0110` | Agree |
| `01100` | `11011` | `1010` | `0110` | Differ |

Each row changes color twice. The records establish that the relationship between the rows was preserved from left to right. Either agreement or disagreement could have been preserved. We would need one comparison across the rows to distinguish them.

<a id="the-eighth-answer"></a>

## 170.2 The enclosing condition

The example establishes preservation in two particular realizations. We now make preservation a condition of the count. We admit every arrangement that preserves the relationship between the rows and exclude every arrangement that reverses it.

A row ends in its original color after an even number of changes and in the opposite color after an odd number. The two rows must therefore have the same parity. If $d_{ij}$ is comparison $j$ in row $i$ and $\oplus$ denotes addition modulo two, the net change is

$$
b_i=d_{i1}\oplus d_{i2}\oplus d_{i3}\oplus d_{i4}.
\qquad\text{(170.1)}
$$

Preservation requires $b_1=b_2$. Any seven of the eight comparisons can vary freely. Their values determine the eighth. If we require reversal instead, every group of seven values requires the opposite eighth value.

Under equal weighting the two rules give identical distributions for every selection of seven or fewer comparisons. They have no complete record in common.

<a id="how-two-errors-give-the-right-number"></a>

## 170.3 Two counts of 256

At the enclosing boundary we distinguish every relationship among the ten marks. Reversing all ten colors together preserves those relationships. We count the two colorings as one realization. Reversing one row changes its relationship to the other and gives a different realization.

Use the upper left mark as the reference. There are two choices for the lower left mark, two for each of the six interior marks and two for the upper right mark. Preservation fixes the lower right mark. The multiplicity is

$$
2\cdot 2^6\cdot 2=256.
\qquad\text{(170.2)}
$$

Treating the eight horizontal comparisons as independent gives the same total, $2^8=256$. Half of those records are impossible. Each of the 128 possible records represents two realizations, distinguished by the relationship at the left end.

**The independent count gives us a choice in the eighth comparison and takes away the choice between the two rows. The errors cancel in the total.**

The cancellation can be measured. Let $\mathfrak M_B$ be the realizations admitted at boundary $B$, $Y$ their distinct records under the measurement $\pi$, and $C$ the candidates obtained by freely combining the separate readings. For any nonempty finite count,

$$
\frac{|\mathfrak M_B|}{|C|}=
\left(\frac{1}{|Y|}\sum_{y\in Y}|\pi^{-1}(y)|\right)
\frac{|Y|}{|C|}.
\qquad\text{(170.3)}
$$

The first factor counts the average number of realizations per record. The second gives the fraction of candidate records that can occur. Here the factors are 2 and $1/2$. In logarithmic units their contributions are $\ln 2$ and $-\ln 2$.

<a id="the-error-can-survive-every-enlargement"></a>

## 170.4 The same error at every scale

Require every pair of rows to preserve its relationship. The first row establishes a common parity. Each additional row admits eight horizontal records of that parity. Its first mark can agree or disagree with the first mark in the reference row.

| Rows | Independent combinations | Admitted records | Realizations per record |
|-----:|-------------------------:|-----------------:|-------------------------:|
| 1 | 16 | 16 | 1 |
| 2 | 256 | 128 | 2 |
| 3 | 4,096 | 1,024 | 4 |
| 4 | 65,536 | 8,192 | 8 |

The number of realizations increases sixteenfold with each row. The independent count predicts this growth exactly. By the eleventh row only one in 1,024 combinations it counts can occur. Each of those combinations has 1,024 realizations.

<a id="what-the-next-enclosing-comparison-supplies"></a>

## 170.5 The distinction needed for continuation

To add another row we need only the common parity. All eight records with that parity are possible regardless of how the rows began.

To recover the initial relationships among the rows, we need a different measurement. Compare each row with the first row at the right end. Since every pair preserved its relationship, these comparisons recover all the relationships at the left end. The same partial record that suffices to count the next row leaves the initial arrangement unresolved.

Two realizations can each permit one continuation and require opposite continuations. Counting one in both cases loses the distinction we need to proceed. The appendix gives the exact test for recovering all permissible continuations.

<a id="forgetting-a-condition-and-releasing-it"></a>

## 170.6 The effect of losing the pairing

Keeping the readings paired preserves evidence of the constraint. The upper record `0000` and the lower record `0001` each occur in the two-row experiment. They must come from different realizations because their parities differ.

If half the intact pairs have odd parity, independently drawing an upper and a lower record from the two lists produces a mismatch half the time. Each separate distribution is unchanged. The original experiment still admits 256 realizations.

Releasing the requirement of common parity changes the experiment. All 256 horizontal records can now occur. Each still has two realizations. The multiplicity has doubled to 512. Attributing that increase to the original experiment because we lost the pairing is the observational inversion described in Addendum 105.

<a id="what-survives-a-readability-horizon"></a>

## 170.7 Joint measurements at a readability horizon

In R²D the quantum horizon leaves occupancy readable while the individual returns remain unresolved. Multiplying two occupancy counts assumes that all the counted combinations can occur together. At the gravitational horizon a retained distinction remains readable while the encompassing directed recurrence is unresolved. Combining two such distinctions likewise requires a common realization.

A physical comparison can begin by measuring the joint distribution with the original pairings intact. Exchanging partners within the same background conditions preserves the separate distributions. A change in the joint distribution measures the dependence carried by the pairing. A physical theory must specify the pairings and predict the change. The numerical result above applies to the two rows.

<a id="the-consequence-for-area-before-radius"></a>

## 170.8 Area before radius

The enclosing relationship defines both the multiplicity of a reading and the other readings with which it can occur. The two enter the count separately. Agreement of the totals at every scale can conceal an error in both.

**A readability horizon can conceal both the number of ways a reading can arise and the conditions under which two readings can arise together.**

## Mathematical appendix

### A. The total for any number of rows

For $r\ge1$ labeled rows, the first row admits sixteen records. Fixing its parity leaves eight for each additional row. Each new row has two possible orientations relative to the first, independently of the other orientations. Thus

$$
|C_r|=16^r,\quad |Y_r|=16\cdot8^{r-1},\quad
|\pi_r^{-1}(y)|=2^{r-1}\quad(y\in Y_r).
\qquad\text{(170.4)}
$$

All records have the same number of realizations. Substitution in (170.3) gives

$$
\frac{|Y_r|}{|C_r|}\,|\pi_r^{-1}(y)|=2^{1-r}\,2^{r-1}=1.
\qquad\text{(170.5)}
$$

An external reference that distinguishes the two global colorings doubles the native count without altering the horizontal records. Doubling the area assigned to every realization doubles the absolute measure while preserving all ratios of counts.

### B. Recovery and compatibility

Let $g_i$ and $h_i$ record disagreement between rows $i$ and 1 at their left and right ends respectively. Each net change reverses the relationship once. Hence

$$
h_i=g_i\oplus b_i\oplus b_1.
\qquad\text{(170.6)}
$$

With common parity $h_i=g_i$. The $r-1$ additional binary comparisons recover every mark relative to a common reference. Fewer cannot distinguish the $2^{r-1}$ possible originals in the worst case.

Let $\mathcal E(x)$ denote the set of permissible continuations of realization $x$ at the specified boundary. A reading recovers that entire set exactly when

$$
\pi(x)=\pi(x')\quad\Longrightarrow\quad\mathcal E(x)=\mathcal E(x').
\qquad\text{(170.7)}
$$

The same reading must give the same decision for every continuation. Conversely, assigning the common set to that reading recovers every permission. Recovering the number of ways to realize each continuation also requires equality of the corresponding multiplicities.

Even pairwise compatibility can be insufficient. Take three constant rows. The claims that rows 1 and 2 agree, 2 and 3 agree, and 1 and 3 differ can hold in any pair. The first two together force the third to be false. All three comparisons must refer to the same three rows.

### C. The effect of exchanging partners

Let $p$ be the fraction of intact pairs with odd parity. Independent draws with replacement from the upper and lower lists give unequal parities with probability

$$
p(1-p)+(1-p)p=2p(1-p).
\qquad\text{(170.8)}
$$

For $p=0$ or $p=1$ this test cannot detect the condition. Every draw reproduces the one parity present in the sample.

<a id="references-and-canonical-connections"></a>

## Sources and canonical connections

1. Josh E. Baker, [R²D, Part I](https://r2dscience.github.io/r2d-canon-publication/) and [Addendum 105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md). Native identity and observational inversion.
2. Addenda [122, §§122.4–7](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), [132](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-132-the-invariant-that-survives-two-horizons.md) and [162](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-162-the-relationship-that-survives-the-horizons.md). Recovery of a comparison and the two horizons.
3. Addenda [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md), [156](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-156-boundary-owned-generator-scale-replacement.md) and [163, §163.4](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-163-the-ruler-and-the-clock-across-the-horizons.md). Pairing, independent multiplication and calibration of units.
4. [Addendum 167, §§167.1 and 167.9–10](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md). The arithmetic motivation is the requirement of a common assignment. The finite example makes no claim about the Birch and Swinnerton-Dyer conjecture.
