---
r2d_id: "addendum-170"
title: "Addendum 170 — What a Readability Horizon Conceals"
subtitle: "Multiplicity and the Compatibility That Defines It"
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
revision_date: "2026-12-13"
canon_revision: "2026-09-25"
approval_date: "2026-12-13"
promotion_basis: "explicit_author_authorization_2026-12-13"
---

# R²D Addendum 170 — What a Readability Horizon Conceals

*Multiplicity and the Compatibility That Defines It*

**Josh E. Baker** · December 13, 2026  
**Status** Author-approved for canon publication

## 170.1 What can we know about a distinction we cannot read?

“Did the two marks agree at the beginning?”

I cannot tell you.

“Did they agree at the end?”

I cannot tell you that either. Yet I can show you that their relationship was preserved.

Consider two rows of five marks. Each mark can be light or dark. The enclosing rule is simple. If the two marks on the left agree, the two on the right must agree. If the two on the left differ, the two on the right must differ. The six interior marks are unrestricted.

The observer can compare neighbors **along** each row. A zero records agreement and a one records a difference. The observer cannot compare the two rows at either end.

Here are two arrangements. In the first two columns we use 0 for light and 1 for dark. The last two columns give the comparisons available to the observer.

| Upper marks | Lower marks | Upper read | Lower read |
|:---:|:---:|:---:|:---:|
| $\underset{\mathtt{0}}{\circ}\underset{\mathtt{1}}{\bullet}\underset{\mathtt{1}}{\bullet}\underset{\mathtt{0}}{\circ}\underset{\mathtt{0}}{\circ}$ | $\underset{\mathtt{0}}{\circ}\underset{\mathtt{0}}{\circ}\underset{\mathtt{1}}{\bullet}\underset{\mathtt{0}}{\circ}\underset{\mathtt{0}}{\circ}$ | `1010` | `0110` |
| $\underset{\mathtt{0}}{\circ}\underset{\mathtt{1}}{\bullet}\underset{\mathtt{1}}{\bullet}\underset{\mathtt{0}}{\circ}\underset{\mathtt{0}}{\circ}$ | $\underset{\mathtt{1}}{\bullet}\underset{\mathtt{1}}{\bullet}\underset{\mathtt{0}}{\circ}\underset{\mathtt{1}}{\bullet}\underset{\mathtt{1}}{\bullet}$ | `1010` | `0110` |

In the first arrangement the two rows agree at both ends. In the second they differ at both ends. The observer receives exactly the same answers.

Each row changes color twice as we read from left to right. The observer can therefore establish that the relationship between the rows was preserved, even without being told the admission rule. A single such record establishes preservation in that realization. It would take additional evidence to establish that every realization must preserve it.

**We can read the preservation of a distinction after we have lost the ability to read the distinction itself.**

## 170.2 The eighth answer

In R²D a readability horizon is relative to a specified boundary and a specified comparison. Here the boundary permits a comparison along a row and withholds a comparison across the rows. We can locate precisely where the enclosing compatibility is still readable.

Write $d_{ij}$ for answer $j$ in row $i$, and let $\oplus$ denote addition modulo two. The net change along a row is

$$
b_i=d_{i1}\oplus d_{i2}\oplus d_{i3}\oplus d_{i4}.
\qquad\text{(170.1)}
$$

Compare the two ends of each row. If both rows change color between their ends, or if neither does, their relationship is preserved. If just one changes color, their relationship reverses. Our enclosing rule is therefore equivalent to $b_1=b_2$.

Any seven of the eight answers can be specified freely. Once those seven are specified, the eighth is determined. This holds whichever answer we choose to leave until last.

Now change the enclosing rule. Admit every arrangement in which the two rows **reverse** their relationship. The rule becomes $b_1\ne b_2$. Again any seven answers can be specified freely.

| What is retained | Preserve the relationship | Reverse the relationship |
|:---|:---:|:---:|
| Possible records on any seven specified comparisons | 128 | 128 |
| Possible records on all eight comparisons | 128 | 128 |
| Eighth answer after seven agreements | Agreement | Difference |
| Eighth answer after six agreements and one difference | Difference | Agreement |

Under equal weighting of admitted arrangements, every distribution on seven or fewer answers is identical in the two constructions. Each seven-answer record has one completion under each rule. Those completions always disagree.

The two sets of complete records have nothing in common. Yet we could report every seven-answer distribution, with unlimited precision, and still be unable to say which rule we had measured.

We can make any one of the eight comparisons appear to supply the decisive answer by reading the other seven first. The order of observation determines which answer we learn last. The enclosure determines which answers can belong together.

## 170.3 How two errors give the right number

Return to the preserving enclosure. Let the complete boundary distinguish all relationships among the marks, with no preferred name for either color. Reversing every color together then presents the same native realization. Reversing one row alone changes its relationship to the other row and gives a different native realization.

We can count directly. Choose the upper left mark as the color reference. The lower left mark can agree or differ. The six interior marks are free. Either color can occupy the upper right position. The lower right mark is then fixed. The native multiplicity is

$$
2\cdot 2^6\cdot 2=256.
\qquad\text{(170.2)}
$$

An observer who takes the eight separate yes-or-no comparisons to be independent also obtains $2^8=256$.

The agreement is exact. What has that observer counted?

Of the 256 proposed answer records, 128 violate the enclosing rule. Each of the 128 admitted records has two native realizations, distinguished by the relationship at the left end. The observer has allowed a second answer where only one was possible and counted one realization where there were two.

**The two errors cancel in the total. They assign the choice to the wrong distinction.**

The two effects can be counted separately on any nonempty finite domain. In the notation of Addendum 167, let $\mathfrak M_B$ be the native realizations admitted at boundary $B$. Let $Y$ be the set of distinct joint records actually obtained by the specified read $\pi$. Let $C$ be the candidate records made by recombining the separately readable parts, with $Y\subseteq C$. Then

$$
\frac{|\mathfrak M_B|}{|C|} =
\left(\frac{1}{|Y|}\sum_{y\in Y}|\pi^{-1}(y)|\right)
\cdot \frac{|Y|}{|C|}.
\qquad\text{(170.3)}
$$

The first factor is the average number of realizations behind an admitted record. The second is the fraction of proposed combinations the enclosure permits. In logarithmic units the two contributions enter with opposite signs whenever both effects are present. In this example they are $\ln 2$ and $-\ln 2$.

Projection alone creates no new possibility. The inadmissible records enter when we reconstruct the whole by freely combining its separate readings. That reconstruction silently removes a condition of the original count.

## 170.4 The error can survive every enlargement

Let the same comparison include $r$ labeled rows, with $r\ge 1$. Require every pair of rows to retain its mutual relationship from left to right. All the rows must therefore have the same net change $b$. Either value of $b$ is admitted. We continue to identify only a simultaneous reversal of the whole arrangement.

The first row supplies sixteen possible answer records and determines $b$. Each additional row has eight possible answer records with that same $b$. For each new row there is also a choice the horizontal readings cannot resolve. Its left mark may agree with the first row or differ from it.

| Number of rows | Freely combined records | Admitted joint records | Native realizations per admitted record |
|---:|---:|---:|---:|
| 1 | 16 | 16 | 1 |
| 2 | 256 | 128 | 2 |
| 3 | 4,096 | 1,024 | 4 |
| 4 | 65,536 | 8,192 | 8 |

The complete counts at every finite enlargement are

$$
|C_r|=16^r,\qquad |Y_r|=16\cdot8^{r-1},\qquad
|\pi_r^{-1}(y)|=2^{r-1}\quad(y\in Y_r).
\qquad\text{(170.4)}
$$

Consequently,

$$
\boxed{\frac{|Y_r|}{|C_r|}\ |\pi_r^{-1}(y)|
       =2^{1-r}\ 2^{r-1}=1.}
\qquad\text{(170.5)}
$$

At eleven rows, only one in 1,024 proposed combinations is admissible. Each admissible combination has 1,024 native realizations. The observer who ignores both facts still predicts the exact native total. Even the factor by which the total grows at the next enlargement is correct.

We can follow that factor of sixteen through the replacement. The observer assigns all sixteen choices to the new row's four horizontal answers. The enclosure admits eight such records, each with two possible relationships to the previous rows. The extra binary choice belongs to the relationship between rows.

As the number of rows grows, the fraction of the proposed combinations that can occur together tends to zero. The equality of the two total counts holds throughout. The common origin of the two factors is explicit. Each added row has one net change already fixed by the whole and one relative orientation still free within it.

This compensation depends on the specified enclosing identity. If an external reference also distinguishes a global color reversal, the native total doubles while all the horizontal readings remain unchanged.

## 170.5 What the next enclosing comparison supplies

Suppose a larger comparison now permits us to compare the **right** end of every row with the right end of the first row. The original left ends remain inaccessible.

Let $g_i$ record the relationship between the left ends of rows $i$ and 1. Let $h_i$ record the corresponding relationship at the right. For every arrangement of the marks,

$$
h_i=g_i\oplus b_i\oplus b_1.
\qquad\text{(170.6)}
$$

Within the preserving enclosure, $h_i=g_i$. A comparison supplied at the right recovers the missing distinction at the left. Once the $r-1$ relationships to the first row are known, the horizontal readings recover every mark relative to one common reference.

Exactly $r-1$ additional binary answers are necessary in the worst case. Each admitted horizontal record has $2^{r-1}$ possible originals. Fewer binary answers cannot distinguish them all. The next enclosing comparison supplies precisely enough.

The significance of this result depends on what we intend to carry through replacement. Suppose all we ask is which horizontal records another row can contribute. For that purpose $b$ is sufficient. All $2^{r-1}$ originals admit the same eight next records. Suppose instead we ask which relationships at the right can continue those at the left. The same originals give $2^{r-1}$ different answers.

We can apply the recovery criterion of Addenda 122 and 132 to the continuation itself. For an original realization $x$, let $\mathcal E(x)$ denote the set of continuations distinguished by the specified enclosing comparison. A read $\pi(x)$ suffices to decide every such permission exactly when

$$
\pi(x)=\pi(x')\quad\Longrightarrow\quad
\mathcal E(x)=\mathcal E(x').
\qquad\text{(170.7)}
$$

Necessity follows because a decision made from one reading must give the same answer for every realization producing it. For sufficiency, assign the common continuation set to the reading. If the comparison asks how many ways each continuation can occur, the corresponding multiplicities must agree as well.

In particular, two originals may each admit just one answer at the right, yet require opposite answers. The number of continuations is then the same. Their identities decide whether the two originals can be treated as one. The next enclosure determines which question has to be answered.

## 170.6 Forgetting a condition and releasing it

Imagine keeping the horizontal records from many two-row comparisons but losing the information about which upper and lower rows belonged together. Each row still displays one of its sixteen possible records. If we pair the records again without regard to their common origin, the new pairings can violate the original condition.

For example, the upper record `0000` and the lower record `0001` can each occur. The first row ends as it began. The second ends in the opposite color. A misplaced record can put those answers on the same page. Only a change in the rule can put them in the same realization.

There is a direct test. In a collection of intact pairs let $p$ be the fraction with $b=1$. Under the preserving rule the fraction of pairs with unequal net changes is zero. Draw an upper row and a lower row independently from their respective lists, with replacement. The expected fraction of unequal net changes is now

$$
p(1-p)+(1-p)p=2p(1-p).
\qquad\text{(170.8)}
$$

At $p=1/2$ half the newly paired records violate the original rule. The sampling law preserves each individual row distribution. When $p=0$ or $1$ the test has no power. The enclosing relationship can be present even when the sample supplies no opportunity to distinguish it.

Now consider a different operation. Allow the right ends to agree or differ freely, independently of the left ends. All 256 horizontal records are then genuinely permissible. With the same native identification under global reversal, the complete multiplicity rises from 256 to 512.

Losing the pairing in our records changed what we could establish about the enclosure. Releasing the condition changed what the enclosure could realize. The same list of proposed horizontal records can result from either operation.

This is a form of the observational inversion of Addendum 105. We resolve the parts, remove the relationship in which they acquired their identities, and then take the freedom of our recombination to be a freedom the parts possessed within the original enclosure.

## 170.7 What survives a readability horizon?

Addenda 132 and 162 ask what relationship can remain readable through complementary losses of distinguishability. The two rows give a particularly simple answer. We can lose the value of the relationship at each end and retain an exact test of whether that relationship changed. If we also lose the pairing of the records, we lose that test for the original two rows.

The second loss matters for R²D. We have often asked how many ways an occurrence can be realized when its subordinate distinctions are no longer individually readable. There is a companion question. Which combinations of the remaining readable distinctions still require a common realization?

Take three rows whose horizontal records are all `0000`. We can choose a realization in which rows 1 and 2 agree, one in which rows 2 and 3 agree, and one in which rows 1 and 3 differ. Any two of these answers are possible together. No single realization permits all three. The moment we count them together, we require row 2 to be the same row in both comparisons, and likewise for rows 1 and 3.

At the quantum readability horizon, R²D considers an occupancy read in which individual subordinate returns are unresolved. A product of separately readable occupancy counts requires an independent justification that the background admits those combinations together. At the gravitational readability horizon, R²D considers a retained distinction for which the encompassing directed recurrence is unresolved. Loss of access to that recurrence leaves open which retained distinctions can share a common enclosing comparison.

For a physical test we would first have to identify the boundary that makes two readings comparable as parts of one occurrence. We could then retain the pairing of the readings in one analysis and exchange their partners within the same background conditions in a second analysis. The separate distributions would be identical by construction. A change in the joint read would tell us what the pairing carried. A particular physical explanation would have to predict which pairings fail and by how much. The numerical prediction in §170.6 belongs to the two-row model.

A further question is how to calibrate the count. We could double the area assigned to every realization in this example without changing a single permission or any ratio of counts. A common assignment of identities leaves the absolute unit open. Addendum 163 treats the additional conditions under which a common ruler and clock comparison can preserve a unit relationship.

## 170.8 The consequence for area before radius

This question arose in the arithmetic investigation outlined in §167.9. In comparing two readings of one mathematical relationship, we asked how many continuations disappear from view. We also had to establish which pairs of readings could arise from one common assignment. Allowing the same mark to change its identity from one comparison to the next could restore the total while changing what we were counting.

The two factors in (170.3) can be determined independently in the finite example because we have specified the enclosing relationship. In an arithmetic or physical application, determining that relationship is the substantive work. Agreement of the totals at every tested resolution cannot supply it. The example makes no claim about the Birch and Swinnerton-Dyer conjecture.

Area before radius places the enclosing count organization first. It defines the possible ways of realizing a distinction and the conditions under which that distinction can be realized together with others. Both enter the meaning of the count.

Return to the eighth answer. It can be the last thing the observer learns. Its compatibility with the other seven was a condition of the first count.

**A readability horizon can conceal how many ways a distinction can be realized. It can also conceal why two readable distinctions cannot be realized together. The limit of our ability to read a constraint need not be the limit of its effect.**

## References and canonical connections

1. R²D, Part I, *A Theory of Dimensionless Recursive Counting*. Native identity, compatible multiplicity and recursive replacement. [R²D canonical framework](https://r2dscience.github.io/r2d-canon-publication/)
2. Addendum 105, *The Observational Inversion*. Enclosing priority and the reconstruction of a whole from subordinate readings.
3. Addendum 122, *Enclosing Compatibility Before Categorical Composition*, especially §§122.4–122.7. The admission of a common realization and the recovery of a complete response.
4. Addenda 132 and 162, *The Invariant That Survives Two Horizons* and *The Relationship That Survives the Horizons*. The recovery of a common comparison under loss of readability.
5. Addenda 153 and 156, *Symplectic Pairing from Enclosing Closure* and *Boundary-Owned Generator-Scale Replacement*. Preservation under specified replacements and the conditions for independent multiplication.
6. Addendum 163, *The Ruler and the Clock Across the Horizons*, especially §163.4. The assumptions required for faithful comparison of units.
7. Addendum 167, *Multiplicity Before Geometry*, especially §§167.1 and 167.9–167.10. Native count domains, compatible joint realizations and mathematical applications.
