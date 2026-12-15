---
r2d_id: "addendum-171"
title: "R²D Addendum 171 — What Counts as One Replacement?"
subtitle: "Recurrence and the Compatibility That Defines It"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 171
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

**Josh E. Baker** · December 13, 2026  
**Status** Author-approved for canon publication

## 171.1 Has A returned?

We change A, then C, then A again. How many replacements have we made?

Consider five marks, A through E. Each can be light or dark. At the boundary of the five marks we can distinguish which marks agree with one another. A second, subordinate comparison follows A alone. Begin with all five light.

| After | A | B | C | D | E | Marks differing from E |
|:--|:--:|:--:|:--:|:--:|:--:|:--|
| Start | $\circ$ | $\circ$ | $\circ$ | $\circ$ | $\circ$ | None |
| A | $\bullet$ | $\circ$ | $\circ$ | $\circ$ | $\circ$ | A |
| A C | $\bullet$ | $\circ$ | $\bullet$ | $\circ$ | $\circ$ | A, C |
| A C A | $\circ$ | $\circ$ | $\bullet$ | $\circ$ | $\circ$ | C |

A has changed twice. It has completed one local return. Comparing the two ends of the record, we find one net change, the reversal of C. The relationship among the five marks has yet to return.

Look again at A. The first time A changes, it goes from agreeing with C to differing from C. The second time A changes, it does exactly the same thing. In between, C has changed to agree with A. A has returned to its original color. Its relationship to C has changed.

Part I distinguishes a local return from its compatibility with an enclosing occurrence. We encounter the same distinction when we ask what can be counted as one replacement. An enclosing area defines the relationship whose recovery we count. It also defines which changes can belong to that recovery.

Suppose we decide to count A C A as one replacement of C. The endpoints support that reading. Elsewhere in the same passage we might count A as the mark that changes and another mark as the one that returns.

> Can we give one meaning to a replacement that holds wherever we begin reading the passage?

## 171.2 Must every mark change before any mark changes again?

If we reverse all five marks together, every agreement and every difference is preserved. We can therefore recover the entire relationship while changing the value of every mark. Let us require this stronger endpoint, complete reversal, and permit one mark to change at a time.

For $N$ marks, let $n_i$ count the changes of mark $i$ in a passage to complete reversal. Each mark changes an odd number of times. The length $L$ of the passage satisfies

$$
n_i=1+2e_i,\qquad L=N+2\sum_i e_i,\qquad e_i\geq 0.
\qquad\text{(171.1)}
$$

Here the $e_i$ are integers. A passage of length $N$ changes each mark exactly once. If a passage of that length must reach complete reversal from **every** starting point, every consecutive group of $N$ changes contains each name once. Move the starting point forward by one change. The name that enters must be the name that left. The order repeats.

Conversely, requiring all the other marks to change before any one changes again gives exactly this property. This identifies the additional condition. Every starting point must begin a complete reversal in exactly $N$ single changes.

We can now test a different enclosing condition. Read the following fifteen changes from left to right. Spaces help us follow the record.

$$
\mathrm{ACA}\quad\mathrm{BDB}\quad\mathrm{CEC}\quad\mathrm{DAD}\quad\mathrm{EBE}
\qquad\text{(171.2)}
$$

Each mark changes three times. To record the complete relationship, give A, B, C and D the weights 1, 2, 4 and 8. Add the weights of the marks that differ from E. This labels every possible agreement pattern exactly once. Beginning with the five marks alike, we read

$$
0,\ 1,\ 5,\ 4,\ 6,\ 14,\ 12,\ 8,\ 7,\ 3,\ 11,\ 10,\ 2,\ 13,\ 15,\ 0.
\qquad\text{(171.3)}
$$

The first fifteen readings are distinct. Every mark is reversed at the end. A returned to its original value as early as the third change. The complete relationship first returns at the fifteenth.

> Every mark participated in the replacement. A participated again before B, D or E had participated once.

## 171.3 Two readings of one recurrence

Begin with the five marks alike. Admit every sequence in which each mark changes three times and the first fifteen agreement patterns are distinct. Call the position just before a change a *cut*. We distinguish the starting cut, keep the names and admit both directions of traversal.

There are 4,320 such passages, as verified in the appendix. We can establish a common period for two readings before calculating that number.

**Which marks agree?** Repeat one admitted passage. After fifteen changes every mark is reversed, so the agreement pattern returns at every cut. No earlier return is possible. The individual light and dark assignments return after thirty changes.

**How many passages admit this relationship?** Let $W(q)$ count passages from the marked origin that visit pattern $q$. Count each passage once. This counts possible complete realizations. It says nothing about how often any one of them occurs.

Each passage misses one of the sixteen patterns. Call it $z$. Begin again at a visited pattern $x$ and reset the five marks to light. The missing pattern becomes $z\oplus x$, where $\oplus$ adds the four comparison bits modulo two. Only $x=z$ would give zero. The fifteen possible origins therefore give every nonzero missing pattern once.

Changing the starting cut permutes the family. For any family of $M$ passages with this property, each nonzero pattern is missed $M$ times across fifteen choices of origin, hence $M/15$ times at a fixed origin. We obtain

$$
W(0)=M,\qquad W(q)=14M/15\quad(q\ne 0).
\qquad\text{(171.4)}
$$

For the full family we read 4,320 at the reference and 4,032 at every interior cut. Following those counts along a repeated passage gives one maximum in every fifteen changes.

The succession of relationships supplies an order for a spatial comparison. The recurrent maximum supplies a clock comparison. Both have least period fifteen, before assigning a distance or a duration.

The clock marks the return. What can it tell us about the fourteen intervening cuts?

## 171.4 The same count at every comparison

Consider two enclosing families. We can generate each from one record by the same procedure. Number the cuts from 0, just before the first letter. Count across the end of each record as we did when repeating the passage.

| Family | Generating record | Cuts beginning a triple of the form $X,Y,X$ |
|:--------------|:----------------------------------------|:------------------------------------------|
| I | ACABDBCECDADEBE | 0, 3, 6, 9, 12 |
| II | ABACBDBCEDCAEDE | 0, 4, 12 |

Keep the name A fixed. Permute B through E, allow all fifteen starting cuts and read in either direction. The successive gaps between the three appearances of A are 2, 8, 5 in the first record and 2, 9, 4 in the second. In each case the unequal gaps distinguish all rotations and reflections. Each family therefore contains $24\cdot15\cdot2=720$ distinct passages.

Ask whether we can divide the circular record into five equal groups, each leaving exactly one mark reversed. No two consecutive changes can have the same name. They would restore an agreement pattern too soon. A group of three with one net reversal must consequently have the form $X,Y,X$. The outside changes cancel in the comparison of the ends.

Family I permits such a division. We saw it in (171.2). The net changes in order are C, D, E, A and B. Family II has only three possible starts for such triples. Five are required. Renaming, shifting or reversing a record preserves the existence of a division.

| Enclosing comparison | Family I | Family II |
|:-----------------------------------------------------------|-------------------:|-------------------:|
| Complete passages | 720 | 720 |
| Passages through the reference | 720 | 720 |
| Passages through each other agreement pattern | 672 | 672 |
| Least period of the count along a repeated passage | 15 | 15 |
| Passages admitting five equal groups | 720 | 0 |

We could measure $W(q)$ exactly for every pattern and reproduce its entire recurrence. We would still be unable to decide whether five equal replacements were possible.

> What distinguishes the two families is which comparisons can succeed one another within a single passage.

## 171.5 Can we begin anywhere?

Release the requirement that the groups have equal length. Keep the requirement that a group leave exactly one mark reversed. We count that net change by following the actual light and dark assignments across the group. A change of four marks would give the same final agreement pattern as a change of the fifth alone. The present comparison distinguishes those two realizations.

Number the cuts of (171.2) from 0 through 14. Choose five cuts and read the five intervening groups in order, going around once. The last group continues through the end of the record if necessary. Each of the five marks must supply one of the five net changes, since all five are reversed over the complete passage.

Here are two readings that begin at the same cut.

| Selected cuts | Sizes of the groups | Net changes |
|:--|:--|:--|
| 0, 3, 6, 9, 12 | 3, 3, 3, 3, 3 | C D E A B |
| 0, 1, 2, 13, 14 | 1, 1, 11, 1, 1 | A C D B E |

The two readings even disagree about which mark changes first.

There are sixteen permissible divisions of this record. Seven include cut 0. Four include cut 1. Five include cut 2. Those three counts repeat around the record. Wherever we begin we can complete the five replacements.

Now require that the cut itself, within this same oriented record, determine where the next replacement ends. If two readings reach the same cut they must continue to the same next cut. Write $S$ for that assignment. From every starting cut $i$ we require

$$
S^5(i)=i
\qquad\text{(171.5)}
$$

after one complete traversal in five nonempty groups. We return to the same agreement cut with all five colors reversed.

Following $S$ from one cut gives five distinct cuts before returning. Any two such cycles that share a cut must coincide, since they have the same continuation from that cut. A single assignment on fifteen cuts would therefore divide them into three disjoint cycles of five.

> We can begin anywhere. Can all fifteen beginnings share one rule for what comes next?

## 171.6 Why the fifteen beginnings cannot agree

We can prove that the three cycles are impossible even if we allow the cuts to be visited in any order. The proof uses only the complete agreement patterns and the requirement of one net change.

Use the one missing pattern as the reference. Label each of the fifteen present patterns by the marks that differ from that reference, choosing the shorter of a set and its complement. A simultaneous reversal preserves the relationship. The labels are therefore five single marks and ten pairs. In this proof A and AB label whole patterns. The letters tell us which marks changed relative to the missing pattern, up to simultaneous reversal.

Two labels can be neighbors when one reversal changes one pattern into the other. There are just three rules.

- Two single marks cannot be neighbors.
- A single mark can neighbor a pair exactly when it belongs to the pair.
- Two pairs can be neighbors exactly when they have no mark in common. Reversing the fifth mark changes one pair into the complement of the other.

A five-cycle can therefore contain at most two single marks. Three disjoint cycles covering all five single marks would have to contain two, two and one.

Call the lone single mark in the third cycle E. Name its neighbors AE and BE. The intervening two pairs must be disjoint from each other and must both avoid E. The first must avoid A and the second must avoid B. Up to interchanging C and D the cycle is forced.

$$
\mathrm{E}\ \longrightarrow\ \mathrm{AE}\ \longrightarrow\ \mathrm{BC}\ \longrightarrow\ \mathrm{AD}\ \longrightarrow\ \mathrm{BE}\ \longrightarrow\ \mathrm{E}
\qquad\text{(171.6)}
$$

Remove that cycle. The six pairs left are AB, AC, BD, CD, CE and DE.

A can now have only AB and AC as its two neighbors. B can have only AB and BD. They must therefore share the cycle containing AB. Its five places are filled by AC, A, AB, B and BD.

That leaves C, D, CD, CE and DE. To complete the last cycle, C must neighbor CD and CE, and D must neighbor CD and DE. The two remaining ends, CE and DE, would have to meet.

**CE and DE share E. They cannot be neighbors.**

Every starting point permitted a completion when considered separately. The contradiction arose when we required the same cut to have the same continuation everywhere it appeared.

## 171.7 What the next enclosure supplies

Return to the record that began A C A. A larger comparison can distinguish the cycle in which a cut is reached. We can see exactly what it would have to retain.

| Cycle | Successive cuts, returning to the first | Net changes |
|:--|:--|:--|
| I | 0, 1, 2, 13, 14 | A C D B E |
| II | 0, 3, 6, 9, 12 | C D E A B |
| III | 1, 2, 3, 4, 5 | C A B D E |
| IV | 7, 8, 9, 10, 11 | E C D A B |

Together the four cycles cover every cut. Five cuts occur twice, namely 0, 1, 2, 3 and 9. A binary distinction at each of these five cuts suffices to identify the continuation in this selection.

Follow cycles I and III. Both pass from cut 1 to cut 2. Even knowing the last replacement, the change of C, leaves us unable to say what follows. In cycle I the next replacement ends at cut 13. In cycle III it ends at cut 3.

The enclosing comparison can settle the matter by distinguishing what preceded cut 1. In cycle I we arrived there from cut 0. In cycle III we arrived from cut 5. That relationship remains consequential at cut 2, where even the immediately preceding pair of cuts is identical.

**How much must be retained?** Require every fine cut to be represented, with a unique next step on the enlarged record and a return of each enlarged state in five steps around one traversal. Each cycle then contributes five states. Section 171.6 rules out three cycles. The table supplies four. The least number of distinguishable states for this purpose is

$$
4\cdot 5=20.
\qquad\text{(171.7)}
$$

The twenty states are positions in four alternative cycles. One realization follows five of them. If we require every one of the sixteen permissible divisions to remain separately realizable under the same deterministic return condition, we need sixteen cycles and eighty states. Each cycle realizes just one division.

> The additional distinction belongs to the relationship in which the cut occurs. We can read it at one end of a replacement and require it at the other.

## 171.8 How many ways can C be replaced?

We can now make the complementary comparison. Give the observer the five net changes C D E A B and specify that each group contains three elementary changes. How many original passages could have given that reading?

Let $p_i$ be the net change in group $i$, with indices taken modulo five. Each group has the form $X_i,p_i,X_i$. Every mark changes three times in the complete passage and occurs once as a middle name. It must therefore appear as the outside name of exactly one group.

The outside name cannot be the middle name of either neighboring group. Otherwise four successive changes across their common boundary would have the form $X,Y,X,Y$. All agreements would return after those four changes. It follows that

$$
X_i=p_{i+2}\qquad\text{or}\qquad X_i=p_{i-2}.
\qquad\text{(171.8)}
$$

If group $i$ chooses $p_{i+2}$, group $i+4$ cannot make the minus choice. It would use the very same outside name. Repeating this argument visits every group. All five must make the plus choice, or all five must make the minus choice.

| Complete passage | First | Second | Third | Fourth | Fifth |
|:--|:--:|:--:|:--:|:--:|:--:|
| One realization | ACA | BDB | CEC | DAD | EBE |
| Other realization | ECE | ADA | BEB | CAC | DBD |
| Net change | C | D | E | A | B |

Five separate binary choices would give thirty-two combinations. Only two are permissible. Each of the other thirty uses some outside name twice and leaves another out. The same count holds for all 120 net orders.

Reversing the passage and renaming the marks to restore the net order interchanges the two realizations. Either orientation is available. A further enclosing comparison can distinguish them.

If the observer asks only which mark remains reversed at each step, the two realizations give identical answers. If the observer counts complete realizations, each net order carries multiplicity two. If the observer asks which mark returned while C was being reversed, a single comparison distinguishing A from E identifies the entire passage.

This is the continuation criterion of Addendum 170. What must survive depends on the question the next enclosure asks. One binary choice belongs to the whole passage. Any of its five parts can reveal it.

## 171.9 The ruler and the clock

A ruler requires a comparison that identifies the same increment again. A clock requires a comparison that identifies the same recurrence again. Does a common return identify a common unit?

In (171.2) the fifteen elementary changes and the five net changes mark the same completed passage. At the selected cuts each net increment corresponds to three elementary increments.

With independently marked integer units the conversion at those cuts is $3k\mapsto k$. Extending it additively to every elementary increment would require

$$
3f(1)=f(3)=1.
\qquad\text{(171.9)}
$$

There is no integer answer. We could introduce thirds, retain the position within a group or restrict the comparison to the selected cuts. Each choice specifies what the receiving comparison can distinguish. Section 171.6 shows why even variable group lengths cannot give the required five-step return on the fifteen cuts alone.

Now let a physical background assign a common length $\ell$ and duration $\tau$ to each elementary advance. Grouping three of each preserves the ratio,

$$
\frac{3\ell}{3\tau}=\frac{\ell}{\tau}.
\qquad\text{(171.10)}
$$

Addendum 163 asks when independently marked references preserve a common unit. We have constructed synchronized returns before introducing an electromagnetic field or a three-dimensional geometry. To identify the ratio of length to duration with the speed of light, we would still have to establish which physical ruler and clock the background supplies.

Return to the first three changes. Suppose we saw only the net reversal of C. We missed every change inside that group. Can we still tell whether A returned?

Look at the last group in §171.8. If E returned while B changed, A returned while C changed. If D returned while B changed, it was E that returned while C changed.

**Area before radius** places the complete relationship first. It defines what counts as one replacement and which replacements can belong to the same realization.

> We can learn what returned in the first replacement by observing the last. The relationship that makes this possible belonged to the whole passage from the beginning.

## Finite verification and canonical connections

The obstruction in §171.6 is a direct proof for any fifteen distinct agreement patterns of five binary marks. It uses no enumeration. The counts below concern the particular domain specified in §171.3.

**Passages.** Begin with all five marks alike. Append one change at a time, allowing each name at most three times. Reject a repeated agreement pattern before the fifteenth change. At the fifteenth change every name has occurred three times, so the signed assignment is reversed. Naming marks in order of first appearance leaves 36 records. Restoring all $5!$ namings gives $36\cdot120=4{,}320$.

**Divisions.** For each record test all 3,003 ways to choose five of the fifteen cuts. Read the changes along each forward interval, continuing across the origin when necessary. Keep the division if exactly one name occurs an odd number of times in each interval. Every record admits sixteen divisions. Each cut belongs to at least one. The largest union of three divisions contains fourteen cuts.

| Under all renamings, shifts and reversals | Family I generator | Family II generator |
|:-------------------------------------------------|------------------------:|------------------------:|
| Distinct records generated | 720 | 3,600 |
| Records admitting equal groups at some cut | 720 | 0 |
| Records beginning at such a group boundary | 240 | 0 |

Here we allow A to be renamed as well. The two sets are disjoint and exhaust the domain. In §171.4 we kept A fixed in both constructions to compare equal totals.

**Continuation.** A cover of four cycles for the second generator uses the cut sets $(0,1,2,13,14)$, $(0,3,4,7,14)$, $(2,3,4,5,6)$ and $(8,9,10,11,12)$. Together with §171.7 this proves the twenty-state bound throughout the domain when a further enclosure may choose the cover. The companion verification program also checks the two realizations of each aligned order and the obstruction with the traversal order relaxed.

### References within R²D

1. [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.7–3.8 and Definitions 26, 27 and 32. Local return, compatible closure and recursive carry.
2. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md) and [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), especially §122.4. Enclosing priority and the admission of one common realization.
3. Addenda [138](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-138-enclosing-native-recurrence-before-subordinate-decomposition.md), [145](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-145-propagation-as-enclosing-constraint-and-recursive-replacement.md) and [158](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-158-bound-closure-occurs-before-force-and-gravitational-geometry.md), especially §§138.4–138.5, 145.10 and 158.5. First return, minimal traversal and the return of a complete record.
4. Addenda [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md) and [167](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md), especially §§153.2 and 167.10. Complete relationships and the meaning of area before radius.
5. Addenda [163](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-163-the-ruler-and-the-clock-across-the-horizons.md) and [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), especially §§163.4 and 170.5. Faithful comparison of units and the continuations a reading must preserve.
