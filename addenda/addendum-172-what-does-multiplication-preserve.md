---
r2d_id: "addendum-172"
title: "R²D Addendum 172 — Multiplication Across Count Boundaries"
subtitle: "The Common Unit That Preserves Addition"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 172
text_status: "authoritative"
review_status: "author_approved"
publication_status: "published"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-14"
revision_date: "2026-12-21"
canon_revision: "2026-09-25"
approval_date: "2026-12-21"
promotion_basis: "explicit_author_authorization_2026-12-21"
---

**Josh E. Baker** · Revised December 21, 2026  
**Status** Author-approved for canon publication

**Multiplication preserves addition across count boundaries when the same conversion applies to each whole occurrence.** On a bicycle with a 48-tooth chainring driving a 16-tooth sprocket, each complete turn of the crank turns the sprocket three times. While I pedal in that gear, I can count either set of turns and recover the other at each completed turn of the crank.

If I make two turns of the crank on one stretch of road and three on the next, the sprocket makes six turns and then nine. I know how to divide the fifteen turns between the two stretches because I know the gear I used throughout the ride. If all I know is that five turns produced fifteen, I have a mean of three. I cannot tell from that mean whether I changed gears.

<a id="how-many-changes-had-we-made"></a>

## 172.1 A common total and two different counts at the cut

The five marks of Addendum 171 allow us to vary the number of elementary changes that realize each net reversal while keeping the same enclosing count.

Begin with A, B, C, D and E light. Each letter records one reversal of the named mark. Two colorings give the same agreement pattern when the same pairs of marks agree. Reversing all five colors preserves the pattern.

Each mark changes three times. Every agreement pattern visited before the fifteenth change must be distinct. In each column below only the named mark ends the group reversed relative to the start of that group. We count one net reversal per group.

| Passage | C | D | E | A | B |
|:---------|:------:|:------:|:-----------------:|:------:|:------:|
| I | ACA | BDB | CEC | DAD | EBE |
| II | C | D | CAEADBDECEB | A | B |

At the cut after D, C and D are dark and the other marks are light. The two passages agree on the color of every mark at the end of every corresponding group. In each the complete agreement pattern first returns at the fifteenth change.

At the enclosing boundary we count $2+3=5$ net reversals in both passages. Counting the elementary changes on the two sides of the same cut gives $6+9=15$ in passage I and $2+13=15$ in passage II.

The distributive law gives

$$
3(2+3)=3\cdot2+3\cdot3.
\qquad\text{(172.1)}
$$

Both passages supply the total on the left. Only passage I supplies the two counts on the right.

<a id="what-belongs-to-one-occurrence"></a>

## 172.2 The completions belonging to an occurrence

An occurrence is one realization of a possibility defined by its boundary. In the first column, ACA and C are two ways to realize one net reversal of C. In ACA, A completes a local return. In C, A never changes.

**Recursive replacement gives the two paths the same identity in the count of net reversals.** The count of elementary changes still distinguishes three from one. Knowing which mark reversed leaves open how many changes belong to that occurrence.

Consider one realization. The enclosing relationship assigns each counted subordinate completion to one enclosing occurrence. Write $\pi$ for that assignment. For any collection $U$ of occurrences, $\pi^{-1}(U)$ contains all the subordinate completions that belong to them.

Divide the record into disjoint parts $U$ and $V$, keeping the assignment fixed. With $\sqcup$ denoting disjoint union,

$$
\pi^{-1}(U\sqcup V)=\pi^{-1}(U)\sqcup\pi^{-1}(V).
\qquad\text{(172.2)}
$$

Every completion on the left is present once on the right and belongs to the same occurrence. Both passages in §172.1 satisfy this equality. We can establish it before counting the changes.

If a completion is shared or still in progress at the cut, the enclosing comparison must specify how to carry it across the cut. That choice enters the count.

<a id="distributivity-as-the-arithmetic-expression-of-enclosing-compatibility"></a>

## 172.3 Distributivity and a common unit

In a fixed realization let $U$ contain $b$ occurrences and $V$ contain $c$. Suppose every part containing $k$ whole occurrences carries the same number $F(k)$ of subordinate completions. Counting the two sides of (172.2) gives

$$
F(b+c)=F(b)+F(c).
\qquad\text{(172.3)}
$$

When each occurrence can be counted separately, let $a=F(1)$. The empty part contributes zero. Adding one occurrence contributes $a$ each time. By induction $F(k)=ak$ for every available count. Substitution gives

$$
a(b+c)=ab+ac.
\qquad\text{(172.4)}
$$

Conversely, if one multiplier measures every whole part, it measures each occurrence taken separately. Each must then carry exactly $a$ subordinate completions.

**We can add the occurrences and then change units, or change units and then add. The two readings agree wherever the enclosing relationship supplies the same conversion for every occurrence.**

<a id="where-does-the-three-come-from"></a>

## 172.4 The mean across complete passages

For a particular passage we may need to keep all five separate counts. In the notation of Part III, if $d_j$ subordinate completions belong to occurrence $j$, the total for $E$ occurrences is

$$
L=\sum_{j=1}^{E}d_j.
\qquad\text{(172.5)}
$$

In passage II the five counts are 1, 1, 11, 1 and 1. Their mean is three. No group in this passage contains three changes.

We can make the comparison across all permissible passages. Retain the starting cut and the order C, D, E, A, B. Allow groups of unequal lengths as in §171.5. The 192 passages with this reading give 71 different lists of lengths. The table counts how many passages realize a specified net reversal in each of the possible numbers of changes.

| Changes in the group | 1 | 3 | 5 | 7 | 9 | 11 |
|:-------------------------------------|-----:|----:|----:|----:|----:|----:|
| Passages at any one position | 122 | 24 | 8 | 16 | 6 | 16 |

In 122 passages the net reversal of C takes one change. In 24 it takes three. The same row describes each of the other four positions.

To see why, begin again after the first group and reset the starting colors to light. Rename D, E, A, B, C as C, D, E, A, B respectively. This operation rearranges the complete family reversibly. Each position takes its turn as the first.

Count every passage once, keeping each elementary change identified with its passage and its position among the five groups. The 2,880 changes divide equally among the five positions. Each carries 576. At the cut after D the count is

$$
576(2+3)=1{,}152+1{,}728=2{,}880.
\qquad\text{(172.6)}
$$

Dividing by 192 recovers (172.1) exactly. The same conversion holds at every cut in this comparison of the complete family. No frequency of occurrence has entered the calculation.

Of the 192 passages, 22 have six changes before the cut after D and nine after it. Only two have three changes in every group.

**Three measures the mean at each position across the entire family. In two passages it also measures the length of every group.**

<a id="whose-nine-changes-belong-with-whose-six"></a>

## 172.5 The correspondence between the two parts

We can preserve both counts at the cut and still lose the passage. Exactly three passages in the family have group lengths 5, 1, 7, 1 and 1.

| Passage | C | D | E | A | B |
|:---------|:-----------:|:----:|:---------------:|:----:|:----:|
| P | ACEAE | D | BDECBDC | A | B |
| Q | AECEA | D | CEDBCBD | A | B |
| R | EACAE | D | CEBDCDB | A | B |

Within each column the number of changes of each mark is the same in all three rows. All three reach the same coloring at the cut after D. Each has six changes behind it and nine ahead.

Combining the first six changes of P with the last nine of Q gives

$$
\mathrm{ACEAE}\quad\mathrm{D}\quad\mathrm{CEDBCBD}\quad\mathrm{A}\quad\mathrm{B}.
$$

After four changes C and E are dark and the other marks are light. After twelve changes exactly those same marks are dark. An agreement pattern has returned too soon.

Each of the six exchanges between different rows produces an early return. The appendix identifies a repeated pattern in each case. Of the nine candidate pairings only the three original ones are permissible.

Counting changes across the three passages gives

$$
3(6+9)=3\cdot6+3\cdot9=45.
\qquad\text{(172.7)}
$$

Here the factor three counts passages. Move each ending up one row, giving the last row the ending of the first. We still count eighteen changes before the cut and twenty-seven after it. We have lost every permissible passage.

The same three realizations supplied both terms on the right of (172.7). The numerical equality survives a change in the correspondence between the terms. The relationship that gave those terms their meaning can be lost in that change.

<a id="what-does-the-clock-carry"></a>
<a id="the-unfinished-part-of-a-replacement"></a>

<a id="1726-the-unfinished-part-of-a-replacement"></a>

## 172.6 The unfinished part of a group

Suppose one enclosing occurrence requires three successive ticks of a subordinate clock. Specifying that the ticks are successive matters. Three peers completing their cycles together could also supply a count of three.

After two ticks we have no complete group. Count the remaining tick from a new beginning and we still have no complete group. Taken in succession the three ticks complete one.

At the cut after the second tick, a record of the first two preserves our position within the group. It lets us recognize the next tick as the third.

The conversion from whole groups to ticks distributes over addition. To count whole groups in the other direction across an arbitrary cut, we have to carry the unfinished part. These are the two directions of the comparison in §171.9.

<a id="can-another-boundary-intervene"></a>

## 172.7 An intermediate count boundary

Let one enclosing occurrence carry $b$ intermediate occurrences, each carrying $a$ subordinate completions. Composing the conversions through the same intermediate occurrences gives

$$
F_a(F_b(k))=a(bk)=(ab)k.
\qquad\text{(172.8)}
$$

A prime multiplier admits no intervening uniform conversion with both whole-number factors greater than one. A composite multiplier admits a numerical factorization. The enclosing relationship determines whether the corresponding intermediate grouping is possible.

In §171.4 both families have fifteen elementary changes per passage. The factorization $15=5\cdot3$ holds for both. Only the first family admits five equal groups with one net reversal apiece.

Part I, Axiom 5, also uses multiplication to count possible combinations when every joint choice is permissible. The three beginnings and three endings of §172.5 give nine possible pairings when chosen independently. Requiring one common passage admits three. Counting the realizations of a relationship requires knowing which choices can be made together.

## 172.8 Area before radius

The gear on the bicycle gives a physical meaning to the factor three. It tells me how many turns of the sprocket belong to each turn of the crank. In the five marks the same number can measure the length of a group, the mean across a family or the number of passages being counted.

The enclosing area defines the occurrences and the subordinate completions that belong to each. When that assignment supplies a common unit, multiplication carries addition across the two count boundaries.

**We can distribute the count of a relationship over its parts. The same relationship still determines which parts can be realized together.**

<a id="finite-verification-and-canonical-connections"></a>

## Mathematical appendix

### A. Counting passages and divisions

Begin with the five marks light. Append one reversal at a time, using each name at most three times. Keep the agreement pattern at the start and after each of the first fourteen changes distinct. At the fifteenth change every mark has reversed. This gives 4,320 passages with names, direction and starting cut retained.

For each passage choose four interior cuts from the fourteen available. Keep the division if exactly one name occurs an odd number of times in each of the five groups. Each name must supply one of the net reversals because all five reverse over the complete passage.

This gives 23,040 divisions beginning at the marked origin. Renaming the marks gives equal counts for all 120 orders. For any one order the successive colorings are prescribed. An intermediate coloring cannot occur twice because its agreement pattern would repeat. The cuts are therefore unique whenever that order is realized. This gives $23{,}040/120=192$ distinct passages per order.

### B. Counts at each cut

The cumulative number of changes at each cut can be read from the 192 passages in the specified order. The final row counts the passages agreeing with the mean at that cut.

| After | Start | C | D | E | A | B |
|:---------------------------|------:|------:|------:|------:|------:|------:|
| Total changes | 0 | 576 | 1,152 | 1,728 | 2,304 | 2,880 |
| Mean changes | 0 | 3 | 6 | 9 | 12 | 15 |
| Passages at the mean | 192 | 24 | 22 | 22 | 24 | 192 |

### C. Exchanging the endings

Number each cut by the number of changes already made. In each off-diagonal entry the two cuts give the same agreement pattern. One such pair suffices to exclude that combination.

| Beginning | Ending P | Ending Q | Ending R |
|:-----------|:----------:|:----------:|:----------:|
| P | Admitted | 4, 12 | 1, 12 |
| Q | 2, 7 | Admitted | 1, 12 |
| R | 1, 11 | 1, 9 | Admitted |

The count of permissible combinations follows by checking the three passages and these six repetitions. The argument for distributivity in §§172.2–3 applies independently of the enumeration.

<a id="references-within-r²d"></a>

## Sources and canonical connections

1. Josh E. Baker, R²D, [Part I, Axioms 4–6](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md) and [Part III, §§2.2–2.4](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iii.md). Compatible multiplicity, recursive replacement and realized closure degeneracy.
2. [Addendum 105 on the observational inversion](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [Addendum 122 on common realization](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md) and [Addendum 153 on preserving the complete relationship](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md).
3. [Addendum 170, §§170.3–6 on joint permissibility](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md) and [Addendum 171, §§171.3–9 on dividing a recurrence](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md). The five marks and the comparison across count boundaries.
