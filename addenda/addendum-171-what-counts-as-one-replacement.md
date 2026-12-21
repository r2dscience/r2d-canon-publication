---
r2d_id: "addendum-171"
title: "R²D Addendum 171 — One Replacement and the Relationship It Preserves"
subtitle: "Recurrence and the Compatibility of Successive Changes"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 171
text_status: "authoritative"
review_status: "author_approved"
publication_status: "published"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-13"
revision_date: "2026-12-21"
canon_revision: "2026-09-25"
approval_date: "2026-12-21"
promotion_basis: "explicit_author_authorization_2026-12-21"
---

**Josh E. Baker** · Revised December 21, 2026  
**Status** Author-approved for canon publication

**In R²D the enclosing relationship defines which local changes count together as one occurrence.** When I ride a bicycle, my right pedal returns to the top with each turn of the crank. The bicycle has advanced along the road. I can count the completed turn as one occurrence in the course of my ride.

Even the return of the pedal depends on the comparison I make. The pedal crosses the height of the crank axle twice per turn, once on the way up and once on the way down. A record of every crossing contains twice as many entries as a record of upward crossings alone.

<a id="has-a-returned"></a>

## 171.1 A local return and an enclosing change

Five marks give us a way to specify the relationship exactly. Each mark can be light or dark. I can follow the color of A alone or compare the colors of all five marks, recording which pairs agree. Each letter below signifies a reversal of the named mark.

| Changes made | A | B | C | D | E | Marks differing from E |
|:---------------|:-----:|:-----:|:-----:|:-----:|:-----:|:----------------------|
| None | $\circ$ | $\circ$ | $\circ$ | $\circ$ | $\circ$ | None |
| A | $\bullet$ | $\circ$ | $\circ$ | $\circ$ | $\circ$ | A |
| AC | $\bullet$ | $\circ$ | $\bullet$ | $\circ$ | $\circ$ | A, C |
| ACA | $\circ$ | $\circ$ | $\bullet$ | $\circ$ | $\circ$ | C |

A changes from light to dark and back to light. Both times A changes, it goes from agreeing with C to differing from C. In the interval C has changed to agree with A.

A has completed one local return. Between the beginning and end of ACA only C has reversed. The relationship among all five marks has yet to return.

Compare ACA with ECE. In one passage A returns and in the other E returns. If I count which marks end up reversed, both passages give me the same answer, C. At this boundary the two paths count together as ways of realizing one net reversal of C.

**The return of A closes a local cycle. Recursive replacement changes what counts across boundaries.** The identity of the intervening path has been replaced by its consequence for the enclosing count. As Part I explains, the enclosing relationship determines which paths are compatible with the whole passage.

<a id="must-every-mark-change-before-any-mark-changes-again"></a>

## 171.2 Complete reversal and the first return of agreement

Reversing all five colors preserves every agreement and every difference. We will require that every mark reverse over the complete passage and allow only one mark to change at a time.

For $N$ marks, each changes an odd number of times. If $n_i$ counts the changes of mark $i$ and $L$ counts all the changes, then for nonnegative integers $e_i$,

$$
n_i=1+2e_i,\qquad L=N+2\sum_i e_i.
\qquad\text{(171.1)}
$$

A passage of length $N$ reverses every mark exactly once. Requiring this of every consecutive group of $N$ changes fixes the order of repetition. When we move the beginning forward one place, the name entering the group must be the one that left. Equivalently, every other mark must change before any one changes again.

A first return of the complete relationship allows another possibility. In the following passage each mark changes three times.

$$
\mathrm{ACA}\quad\mathrm{BDB}\quad\mathrm{CEC}\quad\mathrm{DAD}\quad\mathrm{EBE}
\qquad\text{(171.2)}
$$

Give A, B, C and D the weights 1, 2, 4 and 8. Add the weights of the marks that differ from E. The sum identifies one of sixteen agreement patterns. Beginning with all five marks light, the successive readings are

$$
0,\ 1,\ 5,\ 4,\ 6,\ 14,\ 12,\ 8,\ 7,\ 3,\ 11,\ 10,\ 2,\ 13,\ 15,\ 0.
\qquad\text{(171.3)}
$$

A returns to light at the third change, before B, D or E has changed once. All fifteen readings preceding the final zero are different. The complete relationship first returns at the fifteenth change, with all five marks dark.

## 171.3 Two readings of one recurrence

We admit every passage in which each of the five marks changes three times and the first fifteen agreement patterns are distinct. A *cut* is the position just before a change. We identify the starting cut, retain the names of the marks and admit both directions of traversal. The appendix gives the count of 4,320 passages.

The first reading follows the agreement patterns in a single repeated passage. At every cut the pattern returns after fifteen changes. The individual colors return after thirty.

The second reading counts how many complete passages from the chosen origin visit a given pattern $q$. Write this multiplicity as $W(q)$. Each passage contributes once to the count of each pattern it visits. We have assigned no frequency of occurrence to any passage.

Each passage misses one pattern $z$. Begin again at a visited pattern $x$ and reset the five starting colors to light. Relative to this origin the missing pattern becomes $z\oplus x$, where $\oplus$ adds the four comparison bits modulo two. As the starting cut moves through the fifteen visited patterns, the missing pattern takes every value except zero once.

In any family of $M$ such passages preserved by a change of origin, each nonzero pattern is therefore missed $M$ times over the fifteen choices of origin. Each choice gives the same family. At a fixed origin $M/15$ passages miss that pattern. Thus

$$
W(0)=M,\qquad W(q)=14M/15\quad(q\ne 0).
\qquad\text{(171.4)}
$$

For the full family the count is 4,320 at the reference and 4,032 at each other pattern. Reading those counts successively along a repeated passage gives one maximum every fifteen changes.

The succession of distinguishable relationships gives us an order for a spatial comparison. The recurring maximum gives us a clock. Their least periods agree before we assign a distance or a duration to any change.

<a id="the-same-count-at-every-comparison"></a>
<a id="equal-multiplicities-and-different-replacements"></a>

<a id="1714-equal-multiplicities-and-different-replacements"></a>

## 171.4 Equal multiplicities and different divisions

Two families can agree on the count for every agreement pattern and differ in whether a passage divides into five groups of equal length with one net reversal apiece. The distinction lies in which changes can follow one another within a passage.

Number the cuts from 0 through 14. Read across the end of each record as we do when repeating it.

| Family | Generating record | Cuts beginning a triple $X,Y,X$ |
|:---------|:---------------------------|:--------------------------------|
| I | ACABDBCECDADEBE | 0, 3, 6, 9, 12 |
| II | ABACBDBCEDCAEDE | 0, 4, 12 |

Keep A fixed, permute B through E, allow all fifteen origins and read in either direction. The successive gaps between appearances of A are 2, 8, 5 in the first record and 2, 9, 4 in the second. The three unequal gaps in each record distinguish its rotations and reflections. Each family contains $24\cdot15\cdot2=720$ passages.

In such a division each group of three changes must leave exactly one mark reversed. Two consecutive changes of the same mark would restore an earlier pattern. The only possible triple is therefore $X,Y,X$, with $X$ returning while $Y$ reverses.

The first record admits the division in (171.2). The second has only three possible starts for such triples. Five are needed. The existence of a division somewhere on the circular record is preserved by every renaming, rotation and reversal.

| Comparison | Family I | Family II |
|:------------------------------------------------|-----------:|-----------:|
| Complete passages | 720 | 720 |
| Passages through the reference | 720 | 720 |
| Passages through each other pattern | 672 | 672 |
| Least period of the count | 15 | 15 |
| Passages admitting five equal groups | 720 | 0 |

<a id="can-we-begin-anywhere"></a>

## 171.5 The continuation from a cut

Allow groups of different lengths. Each group must still reverse exactly one mark between its endpoints. For this comparison we keep the actual changes of color. Reversing four marks produces the same agreement pattern as reversing the fifth alone. The two changes of color assignment are distinguishable.

Choose five cuts of (171.2) and follow the intervening groups once around the record. All five marks must reverse over the passage, so each supplies the net change of one group. Two divisions beginning at cut 0 give different first net reversals.

| Selected cuts | Group lengths | Net changes |
|:----------------------|:-------------------|:-----------------|
| 0, 3, 6, 9, 12 | 3, 3, 3, 3, 3 | C D E A B |
| 0, 1, 2, 13, 14 | 1, 1, 11, 1, 1 | A C D B E |

There are sixteen permissible divisions. Seven include cut 0, four include cut 1 and five include cut 2. Those three counts repeat around the record. Every cut permits a completion.

A stronger requirement is that the cut itself determine the next cut wherever it occurs in a division of this oriented record. If $S$ gives that next cut, we require

$$
S^5(i)=i
\qquad\text{(171.5)}
$$

for every cut $i$, with five nonempty groups making one traversal. Each cycle visits five distinct cuts. Any two cycles sharing a cut have the same continuation and therefore coincide. A rule of this kind would divide the fifteen cuts into three disjoint cycles of five.

<a id="why-the-fifteen-beginnings-cannot-agree"></a>

## 171.6 The obstruction to one common rule

The fifteen agreement patterns preclude those three cycles even if we release the requirement that the cuts follow the order of the record.

Use the missing pattern as a reference. Label each present pattern by the marks reversed relative to that reference, choosing the smaller of a set and its complement. This gives five single names and ten pairs. Here A and AB each designate an entire agreement pattern.

One reversal connects a single name to a pair containing it. Two single names cannot be neighbors. Two pairs can be neighbors exactly when they are disjoint, since reversing the fifth mark changes one pair into the complement of the other.

Each five-cycle can contain at most two single names. To include all five, three cycles must contain two, two and one. Call the lone single name in the third cycle E and its neighbors AE and BE. The two intervening pairs must be disjoint and avoid E. The first must also avoid A and the second B. Up to interchanging C and D this forces

$$
\mathrm{E}\to\mathrm{AE}\to\mathrm{BC}\to\mathrm{AD}\to\mathrm{BE}\to\mathrm{E}.
\qquad\text{(171.6)}
$$

The remaining pairs are AB, AC, BD, CD, CE and DE. A must now neighbor AB and AC. B must neighbor AB and BD. They share the cycle AC, A, AB, B, BD.

That leaves C, D, CD, CE and DE. C must neighbor CD and CE, and D must neighbor CD and DE. Closing the last cycle would join CE to DE. Both contain E.

**Every cut permits a division into five groups with one net reversal apiece. On the fifteen cuts alone, those divisions cannot share one rule for continuation.**

<a id="what-the-next-enclosure-supplies"></a>

## 171.7 The distinction retained across a replacement

The next enclosure can distinguish the cycle in which a cut occurs. Four cycles suffice to include every cut of (171.2).

| Cycle | Successive cuts, returning to the first | Net changes |
|:-------|:----------------------------------------|:-------------|
| I | 0, 1, 2, 13, 14 | A C D B E |
| II | 0, 3, 6, 9, 12 | C D E A B |
| III | 1, 2, 3, 4, 5 | C A B D E |
| IV | 7, 8, 9, 10, 11 | E C D A B |

Cuts 0, 1, 2, 3 and 9 each occur twice. A binary distinction at each of those cuts identifies its place in the table.

Cycles I and III both pass from cut 1 to cut 2. In both we have just reversed C. From cut 2 the next group ends at cut 13 in cycle I and at cut 3 in cycle III. The enclosing cycle fixes which net reversal follows C. We arrived at cut 1 from cut 0 in one cycle and from cut 5 in the other. A count of net reversals can leave out the intervening changes. To identify the successor at cut 2, our record must also retain which cycle we are following.

Require each distinguishable position on the enlarged record to have one successor and to return in five steps over one traversal. Each cycle contributes five positions. Three cycles cannot cover the cuts by §171.6. The table attains the minimum of

$$
4\cdot5=20.
\qquad\text{(171.7)}
$$

One realization follows five of these twenty positions. To preserve all sixteen divisions as separately realizable under the same rule requires sixteen cycles, or eighty positions. Each cycle realizes one division.

<a id="how-many-ways-can-c-be-replaced"></a>
<a id="two-realizations-of-the-same-five-replacements"></a>

<a id="1718-two-realizations-of-the-same-five-replacements"></a>

## 171.8 Two realizations of the same five net reversals

With three changes per group and net reversals C, D, E, A and B in order, exactly two complete passages are possible.

| Passage | C | D | E | A | B |
|:--------------|:------:|:------:|:------:|:------:|:------:|
| I | ACA | BDB | CEC | DAD | EBE |
| II | ECE | ADA | BEB | CAC | DBD |

Write $p_i$ for the net reversal in group $i$, taking indices modulo five. Each group has the form $X_i,p_i,X_i$. Each mark occurs once in the middle and changes three times in all. It must be the outside name of exactly one group.

The outside name must differ from both neighboring middle names. Otherwise four changes crossing a group boundary would have the form $X,Y,X,Y$, restoring every agreement. This leaves

$$
X_i=p_{i+2}\qquad\text{or}\qquad X_i=p_{i-2}.
\qquad\text{(171.8)}
$$

Once group $i$ uses $p_{i+2}$, group $i+4$ must also use the plus choice. The minus choice there would repeat the same outside name. Advancing by four visits every group. The choices are therefore all plus or all minus. The two rows realize both possibilities. Reversing the passage and renaming the marks to restore their net order interchanges them.

Five independent binary choices would give thirty-two combinations. Each of the other thirty repeats an outside name and omits another. Renaming gives the same result for all 120 net orders.

For groups of three, the two rows realize the same ordered sequence of net reversals, C, D, E, A, B. At the boundary that counts those sequences, this one has multiplicity two. This is recursive replacement applied to the complete passage.

If I follow the individual changes, knowing whether A or E returned in the first group identifies the whole passage. The same distinction can be recovered at the other end of the record. EBE identifies ACA. DBD identifies ECE.

## 171.9 The ruler and the clock

A ruler identifies the same increment again. A clock identifies the same recurrence again. In (171.2) the fifteen elementary changes and the five net reversals mark the same completed passage.

At the selected cuts the conversion of counts is $3k\mapsto k$. Extending that conversion additively to every elementary change in whole units would require

$$
3f(1)=f(3)=1.
\qquad\text{(171.9)}
$$

There is no integer solution. We can count thirds, retain our position within a group or restrict the comparison to completed groups. Even with groups of variable length, §171.6 shows why the fifteen cuts alone cannot support a unique continuation from every cut.

If a physical background assigns length $\ell$ and duration $\tau$ to each elementary advance, grouping three of each preserves their ratio,

$$
\frac{3\ell}{3\tau}=\frac{\ell}{\tau}.
\qquad\text{(171.10)}
$$

The returns in §171.3 were synchronized before we supplied a physical ruler or clock. Identifying this ratio with the speed of light would require establishing the physical calibration supplied by the background, as discussed in Addendum 163.

The same pedal height recurs on the way up and on the way down. In §171.8 the same reversal of C occurs in two complete passages. In one the next three changes are BDB. In the other they are ADA. Knowing that D reverses next leaves open which path realizes that reversal.

**Area before radius places the complete relationship first. It defines the unit we can count again and which changes can realize it together.**

<a id="finite-verification-and-canonical-connections"></a>

## Mathematical appendix

### A. Counting passages and divisions

Begin with the five marks light. Append one reversal at a time, using each name at most three times. Reject a repeated agreement pattern before the fifteenth change. At the fifteenth change every name has occurred three times. Naming marks in order of first appearance leaves 36 records. Restoring all $5!$ namings gives $36\cdot120=4{,}320$.

For each record choose five of its fifteen cuts in all $\binom{15}{5}=3{,}003$ ways. Count the appearances of each name between successive cuts, reading across the end of the record for the final interval. Retain the division if exactly one name has odd count in each interval.

Each record admits sixteen divisions. Every cut belongs to at least one. The largest union of three divisions contains fourteen cuts.

### B. The two families under all renamings

In §171.4 A was fixed to compare families of equal size. Allowing all five names to be permuted and retaining both directions and all origins gives two disjoint families exhausting the 4,320 passages.

| Count | Generator I | Generator II |
|:---------------------------------------------|-------------:|--------------:|
| Distinct passages | 720 | 3,600 |
| Equal groups possible at some cut | 720 | 0 |
| Equal groups possible from the marked origin | 240 | 0 |

For the second generator four divisions covering all the cuts are $(0,1,2,13,14)$, $(0,3,4,7,14)$, $(2,3,4,5,6)$ and $(8,9,10,11,12)$. Renaming, shifting the origin and reversing the direction carry each cover to a cover. With §171.7 this gives the minimum of twenty positions for every passage when the enclosure can choose the cover.

<a id="references-within-r²d"></a>

## Sources and canonical connections

1. Josh E. Baker, R²D, [Part I, §§3.7–3.8 and Definitions 26, 27 and 32](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md). Local return, compatible closure and recursive carry.
2. [Addendum 105 on the observational inversion](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md) and [Addendum 122, §122.4 on common realization](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md). The enclosing relationship determines which changes can occur together.
3. [Addendum 138, §§138.4–5 on native recurrence](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-138-enclosing-native-recurrence-before-subordinate-decomposition.md), [Addendum 145, §145.10 on propagation and replacement](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-145-propagation-as-enclosing-constraint-and-recursive-replacement.md) and [Addendum 158, §158.5 on the return of a complete record](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-158-bound-closure-occurs-before-force-and-gravitational-geometry.md). First returns and the comparisons that identify them.
4. [Addendum 153, §153.2 on symplectic pairing](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md) and [Addendum 167, §167.10 on multiplicity before geometry](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md). Complete relationships and the meaning of area before radius.
5. [Addendum 163 on the ruler and the clock](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-163-the-ruler-and-the-clock-across-the-horizons.md) and [Addendum 170, §170.5 on continuation](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md). The distinctions required across a change in boundary.
