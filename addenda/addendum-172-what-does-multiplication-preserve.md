---
r2d_id: "addendum-172"
title: "R²D Addendum 172 — What Does Multiplication Preserve?"
subtitle: "Addition Across Count Boundaries"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 172
text_status: "authoritative"
review_status: "author_approved"
publication_status: "approved_pending_deployment"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-14"
revision_date: "2026-12-14"
canon_revision: "2026-09-25"
approval_date: "2026-12-14"
promotion_basis: "explicit_author_authorization_2026-12-14"
---

**Josh E. Baker** · December 14, 2026  
**Status** Author-approved for canon publication

## 172.1 How many changes had we made?

“Stop after D.”

I can tell you which marks were light and which were dark when we stopped. I know the order of all five replacements, which two we completed and which three remained. I can even tell you that the entire passage took fifteen elementary changes.

“How many changes had we made when we stopped?”

Consider the five marks of Addendum 171. Begin with A, B, C, D and E light. Each letter records one reversal of that mark. Two colorings have the same agreement pattern when the same pairs of marks agree. Reversing every color preserves the pattern.

Require each mark to change three times. No agreement pattern may recur before the fifteenth change. In each column below, the group of changes leaves just the named mark reversed relative to the start of the group. We count that group as one replacement.

| Passage | C | D | E | A | B |
|:----------------|:-------------:|:----------:|:----------------------------:|:-----------:|:-----------:|
| I | ACA | BDB | CEC | DAD | EBE |
| II | C | D | CAEADBDECEB | A | B |

In both passages we stop with C and D dark. In fact, the two passages agree on the color of every mark at the end of every replacement. The complete pattern of agreements first returns at the fifteenth change.

In passage I we have made six changes. In passage II we have made two.

At the enclosing boundary we read $2+3=5$ in both passages. At the subordinate boundary we read $6+9=15$ in one and $2+13=15$ in the other. Both give three elementary changes per replacement when we divide the total by five.

Now write

$$
3(2+3)=3\cdot 2+3\cdot 3.
\qquad\text{(172.1)}
$$

The arithmetic is exact. Which passage have we described?

> What entitles us to put the same factor in front of the two and the three?

## 172.2 What belongs to one occurrence?

Addition counts successive occurrences in the unit defined by their common boundary. Before we can read that sum at a subordinate boundary, we must know what belongs to each occurrence.

An occurrence is a realized instance of a possibility defined by its boundary. An enclosing occurrence may be realized through several completed subordinate replacements. There may also be several permissible ways of realizing that occurrence. How many ways are possible and how many replacements take place in one of those ways are different questions.

Fix one realization. Let the enclosing relationship assign each counted subordinate completion to exactly one enclosing occurrence. Call that assignment $\pi$. For a collection $U$ of enclosing occurrences, $\pi^{-1}(U)$ denotes all the subordinate completions that belong to them.

Divide the enclosing record into two disjoint parts $U$ and $V$. Keep the assignment as we make the division. Writing $\sqcup$ for disjoint union, we have

$$
\pi^{-1}(U\sqcup V)=\pi^{-1}(U)\sqcup\pi^{-1}(V).
\qquad\text{(172.2)}
$$

Every completion on the left is present once on the right, assigned to the very same occurrence. We could erase the numbers from our table and still establish this correspondence. If a completion is shared or still in progress at the cut, we must first decide how the enclosing comparison carries it.

## 172.3 Distributivity as the arithmetic expression of enclosing compatibility

Let $U$ contain $b$ occurrences and $V$ contain $c$. Suppose any part containing $k$ whole occurrences carries the same number $F(k)$ of subordinate completions. Counting the two sides of (172.2) gives

$$
F(b+c)=F(b)+F(c).
\qquad\text{(172.3)}
$$

If each occurrence can be read separately, put $a=F(1)$. The empty part contributes zero. Each additional occurrence contributes $a$. By induction, $F(k)=ak$ for every available count. Substitution gives

$$
a(b+c)=ab+ac.
\qquad\text{(172.4)}
$$

Conversely, if the same multiplier measures every whole part, applying it to each occurrence separately shows that each carries exactly $a$ subordinate completions.

**We can add and then change count boundaries, or change count boundaries and then add. Distributivity expresses the agreement of those two readings under one common assignment and one common unit.**

## 172.4 Where does the three come from?

Return to the two passages. Both satisfy (172.2). Only the first permits us to use three for each of the five replacements. In the second we must retain the five separate counts. In the notation of Part III, if $d_j$ completions belong to occurrence $j$, the subordinate total for $E$ occurrences is

$$
L=\sum_{j=1}^{E}d_j.
\qquad\text{(172.5)}
$$

Now change the question. How many elementary changes belong to the replacement of C **across all permissible passages**?

Keep the starting cut and the net order C, D, E, A, B. Retain the complete passage conditions of Addendum 171 and allow the unequal groups of §171.5. There are 192 passages with this reading. They give 71 different sequences of group lengths.

| Changes in the group | 1 | 3 | 5 | 7 | 9 | 11 |
|:---------------------------------------|---------:|---------:|---------:|---------:|---------:|---------:|
| Passages at any one specified position | 122 | 24 | 8 | 16 | 6 | 16 |

In 122 passages the replacement of C takes just one change. In only 24 does it take three. The very same counts apply to D, E, A and B.

Why does the same row describe every position? Begin a passage again after its first group. Reset the starting colors to light and rename D, E, A, B, C as C, D, E, A, B. This rearranges the complete family reversibly. Each position takes its turn as the first.

Count every passage once. Keep each elementary change identified with its passage and assign it to its position among the five groups. The 2,880 changes divide equally among the five positions. Each carries 576. At the cut after D we obtain

$$
576(2+3)=1{,}152+1{,}728=2{,}880.
\qquad\text{(172.6)}
$$

Only now divide by 192. We recover (172.1) exactly. The same conversion holds at every cut in this comparison of the complete family. No assumption about how frequently a passage occurs entered the count.

Of the 192 passages, 22 give six changes followed by nine. Only two give three changes for every replacement.

> Three measures the mean at every position across the complete family. In two passages it measures each individual replacement as well. Which three have we measured?

## 172.5 Whose nine changes belong with whose six?

Let us grant that we have counted both parts correctly. We stopped after six changes. Nine remained. We can go further and specify exactly how many times each mark changed in each group.

Exactly three passages in this family have group lengths 5, 1, 7, 1, 1.

| Passage | C | D | E | A | B |
|:----------------|:-------------:|:----------:|:----------------------------:|:-----------:|:-----------:|
| P | ACEAE | D | BDECBDC | A | B |
| Q | AECEA | D | CEDBCBD | A | B |
| R | EACAE | D | CEBDCDB | A | B |

Read down any column. Every row contains the same number of A’s, the same number of B’s and so on. The order within a group can differ. All three passages arrive at exactly the same assignment of light and dark at the cut after D.

Give me the first six changes of P and the last nine of Q.

$$
\mathrm{ACEAE}\quad\mathrm{D}\quad\mathrm{CEDBCBD}\quad\mathrm{A}\quad\mathrm{B}
$$

After four changes, C and E are dark and the other marks are light. After twelve changes, C and E are dark and the other marks are light. We have recovered an earlier agreement pattern before completing the passage. The enclosing condition excludes this combination.

All six exchanges between different rows fail. Of the nine pairings of these three beginnings with these three endings, only the three original pairings are permissible.

Count the elementary changes across these three passages. Here the common factor counts passages.

$$
3(6+9)=3\cdot 6+3\cdot 9=45.
\qquad\text{(172.7)}
$$

Move the endings up one row, giving the last row the ending of the first. We still count eighteen changes on the left of the cut and twenty-seven on the right. We have lost **every permissible passage**.

Distributivity still holds. What failed was our identification of its two terms with parts of the same three permissible realizations.

The same three passages supplied both terms in (172.7). The numeral three occurs twice on the right. Where does it say which six belong with which nine?

> We can distribute the count of a relationship over its parts. We cannot infer from that distribution that the parts are independently realizable.

## 172.6 What does the clock carry?

Suppose a selected replacement always takes three successive ticks of one subordinate clock. This is an additional specification. Three peers completing their replacements together could also supply a count of three.

Stop the clock after two ticks. No enclosing replacement has been completed. Take the remaining tick in isolation, beginning again at zero. Again no replacement has been completed. Yet together the two readings span one replacement.

What did we lose when we began again at zero? We lost **where we were in the replacement**. Retaining that distinction makes the third tick consequential. A further enclosing comparison can supply it even when the two fragments separately carry no record of it.

The conversion from whole replacements to ticks distributes over addition. Counting whole replacements across an arbitrary cut requires us to carry the unfinished part across the cut. These are the two directions of the comparison in §171.9.

## 172.7 Can another boundary intervene?

Let one enclosing occurrence carry $b$ intermediate replacements, each carrying $a$ subordinate completions. Composing the two conversions through the same intermediate replacements gives

$$
F_a(F_b(k))=a(bk)=(ab)k.
\qquad\text{(172.8)}
$$

For a prime multiplier there is no intervening uniform whole-number conversion with both factors greater than one. A composite multiplier admits a numerical factorization. Whether the intermediate replacements are permissible remains a question for the enclosure. In §171.4 two families have fifteen changes per passage. Only one admits a division into five equal groups with one net reversal apiece.

Part I, Axiom 5, also uses multiplication to count possible combinations when every joint choice is permitted. Our three beginnings and three endings give nine candidate pairings. The enclosing relationship admits three. The distinction between these products matters whenever we pass from counting occurrences to counting possibilities.

## 172.8 Area before radius

Multiplication preserves addition across count boundaries wherever the same conversion applies to each whole occurrence. The enclosing area defines the occurrences and which divisions preserve that common measure.

Return to the six changes I gave you. You can verify the count. You can verify every color at the cut. You can even verify the number of changes of each mark on both sides.

**To tell me which nine changes can follow, you still need to know which six I gave you.**

## Finite verification and canonical connections

**Passages.** Start with the five marks alike. Append one reversal at a time, using each name at most three times. Keep the agreement pattern at the start and after each of the first fourteen changes distinct. At the fifteenth change every mark has reversed. This gives 4,320 passages with the starting cut, names and direction retained.

**Divisions.** Begin at the marked origin. Follow the light and dark assignments and select five successive nonempty groups with exactly one net reversal apiece. Since all five marks are reversed at the end, each name must occur once as a net reversal. There are 23,040 marked divisions. Renaming gives equal counts for all 120 orders. For a fixed order each successive assignment is specified and cannot occur twice before the return, so the division is unique whenever it exists. This gives $23{,}040/120=192$ distinct passages per order.

**Cuts.** The table gives the cumulative number of elementary changes across all 192 passages and the number of individual passages agreeing with the mean at that cut.

| After | Start | C | D | E | A | B |
|:---------------------------|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|
| Total changes | 0 | 576 | 1,152 | 1,728 | 2,304 | 2,880 |
| Mean changes | 0 | 3 | 6 | 9 | 12 | 15 |
| Passages at the mean | 192 | 24 | 22 | 22 | 24 | 192 |

**Exchanges.** In §172.5 each off-diagonal entry gives two cuts with the same agreement pattern. Number the cuts by the number of elementary changes already made. The first column identifies the beginning. The remaining columns identify the ending.

| Beginning | Ending P | Ending Q | Ending R |
|:--|:--:|:--:|:--:|
| P | Admitted | 4, 12 | 1, 12 |
| Q | 2, 7 | Admitted | 1, 12 |
| R | 1, 11 | 1, 9 | Admitted |

For example, beginning P with ending Q repeats the agreement pattern at cuts 4 and 12. The companion program enumerates the finite domain and tests every entry. The argument for distributivity in §§172.2–172.3 applies independently of that enumeration.

### References within R²D

1. [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), Axioms 4–6, and [Part III](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iii.md), §§2.2–2.4. Compatible multiplicity, recursive replacement and realized closure degeneracy.
2. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md) and [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md). Enclosing priority, common realization and preservation of the complete relationship.
3. Addenda [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§170.3–170.6, and [171](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md), §§171.3–171.9. Joint permissibility, admissible divisions and recurrence across count boundaries.
