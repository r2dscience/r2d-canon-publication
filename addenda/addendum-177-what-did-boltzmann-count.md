---
r2d_id: "addendum-177"
title: "R²D Addendum 177 — What Did Boltzmann Count?"
subtitle: "Multiplicity, Enclosing Compatibility and the Direction of Mathematical Explanation"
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
revision_date: "2026-12-17"
canon_revision: "2026-09-25"
approval_date: "2026-12-17"
promotion_basis: "explicit_author_authorization_2026-12-17"
---

**Josh E. Baker** · December 17, 2026  
**Status** Author-approved for canon publication

There is a growing sense that AI is discovering a fundamental mathematical structure that humans have somehow missed.

**Not all humans have missed it.**

Nearly 150 years ago, Ludwig Boltzmann gave us a table with three columns. In the first he numbered the rows. In the second he specified how seven units of energy were distributed among seven molecules. In the third he counted the assignments of energy to individual molecules that would give each distribution.

Consider two entries in his last column.

| Row | Distribution | Number of arrangements |
|--------------:|:--------------------------------:|--------------------------------------------------:|
| 9 | 0001114 | 140 |
| 11 | 0001222 | 140 |

Cover the middle column and set the row numbers aside.

What did we lose?

We know the number of molecules, the total energy and the number of ways of realizing either distribution. Give the system one additional unit of energy. In each case there are 980 ways to assign that unit to a molecule in one of the original arrangements. In each case the assignments lead to 665 distinct arrangements.

Which of the two distributions did we start with? Either fits every count so far.

**Now keep the arrangements that belong together.**

One row gives groups of 105, 140 and 420. The other gives groups of 35, 210 and 420. We can tell the rows apart.

Boltzmann supplied the first table. The additional unit of energy is our experiment. It asks how much of the relationship in his middle column can be recovered from the multiplicities in successive tables, even after every distribution in those tables has been concealed.

## 177.1 What the middle column contains

In Section I of his [1877 paper](https://doi.org/10.3390/e17041971), Boltzmann assigned each molecule a kinetic energy in integer units of a common quantity. For his seven-molecule example the total was seven units. He called a specification of the energy of each individual molecule a *complexion*. We shall call it a labeled arrangement.

Consider the following two arrangements. The letters identify the molecules.

| Arrangement | A | B | C | D | E | F | G |
|:----------------------|----------:|----------:|----------:|----------:|----------:|----------:|----------:|
| First | 0 | 0 | 0 | 1 | 1 | 1 | 4 |
| Second | 4 | 0 | 1 | 0 | 1 | 0 | 1 |

Both give row 9. Three molecules have no energy in this count, three have one unit apiece and one has four. Which molecule has four units is a distinction between arrangements. It makes no difference to the identity of the distribution.

For $n$ molecules let $w_j$ be the number assigned $j$ units. Write $E$ for the total number of energy units. The permissible distributions satisfy

$$
\sum_{j\ge0}w_j=n,\qquad \sum_{j\ge0}j w_j=E.
\qquad\text{(177.1)}
$$

Write $x$ for a distribution. We use $m(x)$ for the multiplicity Boltzmann denoted by $\mathcal P$. Permuting labels within one energy level leaves the arrangement unchanged. Hence

$$
m(x)=\frac{n!}{\prod_{j\ge0}w_j!}.
\qquad\text{(177.2)}
$$

For row 9 choose the molecule with four units in seven ways. Choose the three with one unit from the remaining six in twenty ways. This gives 140 arrangements. In row 11 we choose the one molecule with one unit and then the three with two units. Again there are 140.

We made two successive identifications. First we counted as the same distribution all the arrangements with the same occupancies. Then we retained only the size of each resulting class. The second operation made two different classes numerically indistinguishable.

**The question of what counts as the same thing has already been answered by the time we count how many ways there are to be that thing.**

## 177.2 One further unit

Keep the number of molecules fixed. At the next comparison distribute $E+1$ units in all possible ways, with each molecule assigned a nonnegative integer. There is no separate upper bound on the energy of a molecule. A particular assignment at total $E$ may continue to an assignment at total $E+1$ when exactly one molecule receives one additional unit and all other assignments are preserved.

This rule relates two complete tables. It adds a condition that neither table supplies by itself. It specifies no physical transition rate, waiting time or probability of absorption.

Suppose a molecule at level $j$ receives the unit. For $w_j>0$, the resulting distribution $y_j$ has one fewer molecule at $j$ and one more at $j+1$. Every other occupancy remains the same. Each occupied level gives one distinct successor distribution, which we call a branch.

How many ways lead to this branch? Each of the $m(x)$ starting arrangements offers $w_j$ choices of recipient. How many of those ways lead to the same labeled endpoint? At that endpoint any one of the $w_{j+1}+1$ molecules at the new level could have received the unit.

Counting the same assignments in the two directions gives

$$
\boxed{m(x)w_j=m(y_j)(w_{j+1}+1).}
\qquad\text{(177.3)}
$$

Every arrangement of $y_j$ is reached. Lower any one of its molecules at level $j+1$ by a unit to obtain a permissible predecessor in $x$.

### Four histories of one arrangement

Take row 9 and give the unit to a molecule at zero. There are $140\cdot3=420$ choices. The result has two zeros, four ones and a four. Suppose the final labeled arrangement is $0011114$.

Which molecule received the unit? It could have been C, D, E or F. Lower any one of those four entries to zero and recover a different starting arrangement of row 9. All four paths end at precisely the same labeled arrangement.

Thus there are $420/4=105$ distinct endpoints on this branch. To count 420 we kept the identity of the recipient. To count 105 we kept only the final assignment of energies.

## 177.3 Where the two counts of 665 differ

Perform the same comparison at every occupied level of the two original rows. The fourth column counts choices of a starting arrangement and a recipient. The fifth counts how many of those choices lead to each particular endpoint.

| Row | Change | New distribution | Paths | Paths per endpoint | Endpoints |
|---------:|:------------:|:--------------------:|------------:|-----------------------:|----------------:|
| 9 | $0\to1$ | 0011114 | 420 | 4 | 105 |
| 9 | $1\to2$ | 0001124 | 420 | 1 | 420 |
| 9 | $4\to5$ | 0001115 | 140 | 1 | 140 |
| 11 | $0\to1$ | 0011222 | 420 | 2 | 210 |
| 11 | $1\to2$ | 0002222 | 140 | 4 | 35 |
| 11 | $2\to3$ | 0001223 | 420 | 1 | 420 |

Even the three numbers of paths, with their labels removed, agree. Each row gives 140, 420 and 420. The endpoint totals agree as well.

$$
105+420+140=210+35+420=665.
\qquad\text{(177.4)}
$$

In row 9, all 315 excess paths are accounted for by the 105 endpoints reached four ways. In row 11, the 210 endpoints reached twice account for 210 excess paths. The 35 endpoints reached four ways account for the other 105.

We could therefore have retained the multiplicity of the original distribution, the number of branches, the multiplicity of paths on each branch without its label, the total number of endpoints and the total excess of paths over endpoints. We would still be unable to identify the original distribution.

What must we retain? For these two rows it suffices to ask whether any endpoint has exactly two labeled predecessors in the original row. Only row 11 permits that relationship.

**How many paths coincide at a particular endpoint is a property of the relationship between the two tables.** Once that relationship has been discarded, subtracting the two totals gives the same answer in both experiments.

## 177.4 Recovering Boltzmann’s table

Conceal the energy levels, the names of the molecules and the names of the branches. Retain the number of distinct endpoints belonging to each successor distribution. Sort these numbers into a list $L(x)$, keeping repeated entries. Let $U(x)$ be their sum. Different successor distributions have disjoint sets of labeled arrangements.

The first three columns below reproduce Boltzmann’s example by calculation. The last two apply the comparison in §177.2. The row numbers serve only to check the answers.

| Row | Distribution | $m(x)$ | $U(x)$ | $L(x)$ |
|----------:|:--------------------:|--------------:|--------------:|:------------------------------------|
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

**Finite result.** The fifteen distributions contain 1,716 labeled arrangements. The original multiplicities take seven distinct values. The endpoint totals take fourteen. The lists take fifteen.

There is a qualification to the word *recover*. The comparisons distinguish every distribution in the specified table. To give the recovered row its energy labels we must know the table or be able to construct it. To identify a particular one of the 140 labeled arrangements of row 9 would require a further distinction.

What happens if we begin with the next table?

## 177.5 When the next table is insufficient

Begin with eight units distributed among the same seven molecules. There are 21 distributions. They give nineteen distinct lists of endpoint counts. The two pairs that remain unresolved are

| First row | Second row | Original multiplicity | Common list after one step |
|:-----------------:|:-----------------:|------------------------:|:------------------------------------|
| 0000026 | 0000035 | 42 | 42, 42, 210 |
| 0000125 | 0000134 | 210 | 105, 210, 210, 420 |

Take the first pair. In two steps we can raise the three in 0000035 to five. We obtain 0000055. Choosing the two molecules that have five units gives 21 arrangements.

From 0000026 the two largest entries cannot meet in two steps. If all five zeros remain zero, there are 42 ways to assign the two distinct positive energies. If a lower entry rises to meet the two, the resulting row 0000226 has 105 arrangements. In all other cases with a newly raised lower entry the two highest levels remain singly occupied, which alone gives 42 choices. The multiplicity 21 distinguishes the two starting distributions.

In the second pair the unique branch with 105 arrangements provides a comparison. Its own list is 105, 210, 420 for the first row and 105, 210, 210 for the second. Keeping each further comparison with the branch that admits it distinguishes all 21 original rows.

### What survives in the record

Write $x\to y$ when $y$ is one of the distinct successor distributions of $x$. Call the number of successive additions the depth. At depth zero retain only $m(x)$. At each further depth keep the record for each successor with the parent to which it belongs. In symbols,

$$
R_0(x)=m(x),\qquad
R_{d+1}(x)=\big(m(x),\,\{\!\{R_d(y):x\to y\}\!\}\big).
\qquad\text{(177.5)}
$$

The double braces denote an unordered list with repetitions. If two distinct successors give the same record, keep two copies. If two paths later reach the same distribution, we need no label announcing that coincidence. We have retained which comparisons were possible at each step. The energy entries and molecular identities are concealed.

Can successive readings of this kind recover an arbitrary finite distribution?

## 177.6 The branch that cannot reach the first equality

**Theorem 177.1.** Fix the number of molecules $n\ge2$ and the total $E\ge0$ in integer units. Under the continuation rule of §177.2, the record (177.5) determines the original distribution by the first depth $D$ at which any branch has multiplicity one. In particular, depth $(n-1)E$ always suffices.

**Proof.** Write the unknown energies in nonincreasing order, $x_1\ge\cdots\ge x_n$, and put $M=x_1$. A distribution has only one labeled arrangement precisely when all its entries are equal. Since entries can only increase, the earliest equality occurs by bringing every entry up to $M$. This is permissible. It takes

$$
D=nM-E,\qquad M=\frac{E+D}{n}.
\qquad\text{(177.6)}
$$

The first appearance of a single arrangement therefore reveals the original maximum. If $D=0$, all original entries are already equal. Otherwise mark every path that reaches multiplicity one at depth $D$. We can do this directly on the record by tracing back from those endpoints.

At any marked position before depth $D$, the current maximum is still $M$. Increasing an entry below $M$ leaves exactly enough steps to raise all remaining entries to $M$. Increasing an entry already at $M$ makes equality at depth $D$ impossible. All choices of an entry at $M$ give the same successor distribution.

**Exactly one branch leaves the marked paths at each such position.** Keep its multiplicity. If $k$ molecules are already at $M$, this branch places one of them at the previously empty level $M+1$. By (177.3),

$$
\boxed{k=\frac{m(\text{unmarked successor})}{m(\text{marked parent})}.}
\qquad\text{(177.7)}
$$

The record now gives $k$ at every marked position. At the final marked positions set $k=n$. Let $t_j$ be the earliest marked depth at which at least $j$ molecules have reached $M$, with $t_0=0$. Each selected entry costs its own deficit from $M$. The $j$ largest entries have the smallest total deficit. Filling them first gives a marked path, so the minimum is attained. Thus

$$
t_j=\sum_{i=1}^{j}(M-x_i),\qquad
\boxed{x_j=M-(t_j-t_{j-1}).}
\qquad\text{(177.8)}
$$

This recovers every entry. Since $M\le E$, equation (177.6) gives the stated bound. The first appearance of equality is a sufficient stopping rule. Some rows are distinguishable much earlier.

## 177.7 Reading the original energies back

Return to the two rows of multiplicity 140. In row 11 the first path to a single arrangement has length seven. We know only the total, the number of molecules and what the record reports. Equation (177.6) gives $M=(7+7)/7=2$.

The three branches carry 35, 210 and 420 arrangements. Of the three, only the branch with 420 cannot reach a single arrangement at depth seven. Equation (177.7) tells us immediately that $420/140=3$ of the original molecules were already at the highest level.

In row 9 the first single arrangement occurs at depth 21. The maximum is four. The branch that leaves the paths to earliest equality has multiplicity 140, so just one molecule was at four.

The successive first depths recover the remaining entries. The order here runs from the largest energy to the smallest.

| Reading | First | Second | Third | Fourth | Fifth | Sixth | Seventh |
|:-----------------|----------:|-----------:|----------:|-----------:|----------:|----------:|-------------:|
| Row 9, $t_j$ | 0 | 3 | 6 | 9 | 13 | 17 | 21 |
| Increments | 0 | 3 | 3 | 3 | 4 | 4 | 4 |
| Energies | 4 | 1 | 1 | 1 | 0 | 0 | 0 |
| Row 11, $t_j$ | 0 | 0 | 0 | 1 | 3 | 5 | 7 |
| Increments | 0 | 0 | 0 | 1 | 2 | 2 | 2 |
| Energies | 2 | 2 | 2 | 1 | 0 | 0 | 0 |

The unmarked branch is a permissible continuation of its parent. A further condition excludes it from the marked paths. It cannot reach equality at the earliest possible depth. Without that condition we would have three numbers and no reason to divide one particular number by 140.

### What supplies the reference?

If the original total is withheld, (177.8) still gives every difference $M-x_j$. Adding the same integer to all energies, whenever the shifted row remains permissible, preserves the entire record at every depth. Every continuation shifts with it.

Thus the record alone, for known $n$, determines the distribution up to a common shift. The total fixes that shift. A physical energy unit requires a further calibration. These are three distinct contributions to the measurement.

## 177.8 How far away can a distinction be?

Theorem 177.1 gives finite recovery for every fixed total. Can we choose one depth that always suffices for seven molecules, however large the total becomes?

**Theorem 177.2.** For every integer $d\ge1$ there are two distributions of the same total among seven molecules whose records agree through depth $d$ and first differ at depth $d+1$.

**Proof.** Let the first five entries be zero in each row. Give the last two entries the following energies.

| Distribution | Sixth entry | Seventh entry | Total |
|:-------------------|------------------------:|-----------------------------:|------------------------:|
| A | $d+2$ | $2d+5$ | $3d+7$ |
| B | $d+3$ | $2d+4$ | $3d+7$ |

For the first $d$ additions the five lower entries stay strictly below the two higher entries. The higher entries also remain distinct from each other. Pair every addition to a lower level in A with the same addition in B. Pair an addition to the smaller of the two higher entries with the corresponding choice in B, and likewise for the larger.

This pairs all branches in both directions. Corresponding nodes have identical occupancies among their five lower entries and two more levels occupied once each. By (177.2) their multiplicities agree. The pairing preserves the entire record through depth $d$.

At the next step B can have both higher entries equal to $2d+4$ by assigning all $d+1$ additions to the smaller one. Its multiplicity is then

$$
\frac{7!}{5!\,2!}=21.
$$

In A the two higher entries are still distinct and strictly above all five lower ones. Assigning those two entries to molecules gives $7\cdot6=42$ choices before assigning the remaining five. Every multiplicity at this depth in A is a positive multiple of 42. The 21 in B distinguishes the rows. This proves the assertion.

The two results describe different limits. Each specified distribution can be recovered after finitely many comparisons. No fixed number of comparisons guarantees recovery over all totals. A difference may exist throughout the succession and first become readable at the next enclosing resolution.

## 177.9 What is primitive in a multiplicity?

Part I of R²D takes Boltzmann’s count as a founding principle. At a given boundary, a macrostate is a distinction readable there. A formal microstate is a complete compatible realization of it. The definition already requires a decision about which differences among realizations leave the macrostate unchanged.

In row 9 we can exchange the energies of A and G in the first arrangement of §177.1. We have changed which molecule carries four units. We have preserved the distribution. At the resolution of the distribution, the two assignments count as two ways of realizing **One**. We must read a different record to establish which assignment occurred.

There is an ambiguity in saying that multiplicity is primitive. We may mean the many ways of being One, with the relationship that makes them ways of being the same One. We may also mean the number 140. The distinction between those meanings is the distinction between the middle and last columns of Boltzmann’s table.

Write $\pi$ for the assignment of labeled arrangements to distributions. The compatible realizations of $x$, their count and its logarithm are respectively

$$
\pi^{-1}(x),\qquad m(x)=\left|\pi^{-1}(x)\right|,\qquad S(x)=\ln m(x).
\qquad\text{(177.9)}
$$

Here $S$ is the dimensionless logarithmic count used in Part I. Taking its logarithm preserves all the information in a positive count. The loss that made rows 9 and 11 indistinguishable had already occurred when we replaced each class by its size.

**Even the numerical multiplicity is a projection of the compatibility that defines it.**

Does Theorem 177.1 reverse that loss with numbers alone? The numbers in the proof remain attached to a relationship. We know which branches issue from the same parent and which can reach a common condition at the same depth. We had to preserve that information in order to identify the branch whose multiplicity gave us the missing occupancy.

Keep both tables exactly as they are. Now permit a complete redistribution of all eight units after the additional unit is supplied. Every initial row can reach all 3,003 labeled arrangements in the next table. Every initial row gives the same list of successor multiplicities. The two tables alone never required the answer 665.

This is *area before radius*. The enclosing relationship determines which distinctions a measurement can preserve. In the first experiment we could read a property of the original distribution because the condition on what could change had carried that property forward.

## 177.10 The direction of mathematical explanation

When a distinction becomes readable, which relationship did the comparison have to preserve?

In Addendum 170, any seven of eight binary answers can leave two incompatible rules equally possible. Addenda 171 and 172 ask what a complete replacement carries as one occurrence at another boundary. In Addendum 173 one visit recovers every pair at a given place. Counting the successes for each pair separately can conceal the common occurrence.

Addendum 174 distinguishes the existence of a distinction from its resolution by a specified theory. Here the delay in reading a distinction can be arbitrarily long, yet every finite distribution is recoverable under the stated conditions. That last fact separates this example from Gödel’s undecidability result for a fixed formal theory.

In the geometry of Addendum 175, averaging over possible copies of a reading removes a precisely measurable contribution to its height. In the arithmetic model of Addendum 176, one change of basis must serve the comparisons at all primes. In each case we can ask which relationship a number or a geometric form has preserved.

### What did Boltzmann count?

Boltzmann understood the distinction between the middle column and the last. He wrote them both down. We embraced the mathematics of multiplicity. I think we have been considerably less willing to reconsider the direction in which we count.

Boltzmann began this calculation with molecules and the energies assigned to them. R²D extends the question of multiplicity to the identity of the molecule itself.

When I count one molecule of myosin in a muscle, how many arrangements of the protein and its surroundings preserve what I recognize as that molecule? I have used a relationship to identify my unit before I have counted a second one. That is where a question about thermodynamics becomes a question about counting.

When AI finds the same mathematical form in several sciences, we may imagine a deeper geometry of which they are all projections. I would first ask what each science agreed to count as the same thing.

Give an AI only the numbers 140, 980 and 665. No amount of intelligence can tell it which of our two rows we chose. Preserve which arrangements belong together, and the distinction is elementary.

Perhaps we have simply been counting backward.

Boltzmann tried to tell us something nearly 150 years ago. He put the relationship and its measure side by side. We have spent a great deal of time reading the last column.

**AI may finally force us to listen.**

## Verification and sources

### What was checked

The calculations use nonnegative integer energies and labeled molecules. The first program enumerates the assignments and all choices of recipient. A second calculation constructs the occupancies and uses (177.3) to count the branches independently.

| Total units | Distributions | Arrangements | Paths | Distinct initial counts | Distinct totals | Distinct lists |
|---------:|----------------:|----------------:|----------:|---------------:|--------------:|-------------:|
| 7 | 15 | 1,716 | 12,012 | 7 | 14 | 15 |
| 8 | 21 | 3,003 | 21,021 | 8 | 18 | 19 |

In the last two columns the totals and lists refer to endpoints after one addition. Keeping two successive comparisons distinguishes all 21 rows at eight units. The initial multiplicity may be omitted in these two small identification tests.

The reconstruction program receives only $n$, $E$ and the record (177.5) through the first appearance of multiplicity one. It recovered all 309 distributions for $2\le n\le7$ and $0\le E\le8$. The largest stopping depth in that test was 48. The delayed pairs of Theorem 177.2 were checked for $1\le d\le12$. The proofs in §§177.6 and 177.8 establish the general results.

### Historical source and canonical connections

1. Ludwig Boltzmann, 1877, [*On the Relationship between the Second Fundamental Theorem of the Mechanical Theory of Heat and Probability Calculations Regarding the Conditions for Thermal Equilibrium*](https://doi.org/10.3390/e17041971). English translation by Kim Sharp and Franz Matschinsky, *Entropy* 17 (2015), 1971–2009. See Section I, especially the table on p. 1978 and equations (1)–(3). The one-unit comparisons and recovery theorems are developed in this addendum.
2. Josh E. Baker, R²D, [Part I, §§3.1–3.2](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md) and [We’ve been counting backward](https://r2dscience.github.io/r2d-canon-publication/introduction/). The count boundary and the distinction between One and one.
3. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md) and [167, §§167.2 and 167.10](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md). Enclosing priority, common assignments and the distinction between a count and its representation.
4. Addenda [170](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html), [171](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-171-what-counts-as-one-replacement.html), [172](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-172-what-does-multiplication-preserve.html), [173](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-173-what-is-a-prime-number.html) and [174](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html). Readability, recurrence, multiplication, primes and logical resolution.
5. [Addendum 175](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-175-can-a-count-have-a-height.html), *Can a Count Have a Height?*, §§175.4 and 175.9, and [Addendum 176](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-176-what-must-agree-across-all-primes.html), *What Must Agree Across All Primes?*, §§176.4 and 176.10. Companion addenda on successive enclosing comparisons.
