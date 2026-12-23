---
r2d_id: "addendum-188"
title: "R²D Addendum 188 — What Counting Cannot Identify"
subtitle: "The structural predictive power of R²D"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 188
text_status: "authoritative"
review_status: "author_approved"
publication_status: "published"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-22"
revision_date: "2026-12-22"
canon_revision: "2026-09-25"
approval_date: "2026-12-22"
promotion_basis: "explicit_author_authorization_2026-12-22"
---

**Josh E. Baker** · December 22, 2026  
**Status** Author-approved for canon publication · Revised December 22, 2026

**I can count steps in both directions at every position on a ring and still be unable to tell whether a single circuit was completed.**

On November 20, I published [two rules for a ring with four positions](https://github.com/r2dscience/r2d-canon-publication/blob/67f3a2e0bc12b1d779030ef8e19fa6bae6339417/addenda/addendum-139-observational-coherence-across-recursive-backgrounds.md#L150-L230). Each record specifies a starting position and two independent choices of direction. That gives sixteen records. One rule repeats the first choice four times. The other uses both choices in order, then reverses each in turn.

Both rules bring every record back to its starting position. At each stage every position occurs four times. Each move from a position to either neighbor occurs twice. Under the first rule all sixteen records complete a circuit. Under the second, none do.

Compare the first and third steps *within each record*. Under the first rule their directions agree sixteen times. Under the second they agree zero times.

**One count resolves what the entire collection of step counts misses.** It preserves which steps belong together.

## 188.1 What counts as one

Recursively Realized Distinguishability, or R²D, begins with the relationship that defines a unit. I call the many compatible ways of realizing one identity *One*. When that identity replaces those alternatives at the next boundary, I count *one*. A return to the starting position counts as one return under either rule. A circuit is a different unit.

This is *area before radius*. The enclosing rule determines which sequences are possible. From those sequences I can count the steps. If I then make the step counts determine the possible sequences, I have reversed the relationship. R²D calls that an epiphenomenological (EP) projection error.

[Part I, Theorem 13](https://github.com/r2dscience/r2d-canon-publication/blob/17064b4f76b66fe071e57e1c5eee00b9caa9525d/canon/part-i.md#L4847-L4871) made the loss of identity explicit in the October 7 record of the canon. In early November, [Addendum 120](https://github.com/r2dscience/r2d-canon-publication/blob/76c71d75fb04c7308e34fee7652d715fc6a7eedb/addenda/addendum-120-boundary-owned-identity-and-the-algebra-of-recursive-replacement.md#L197-L224) gave the exact test.

**A record identifies a distinction exactly when all realizations compatible with the record agree on that distinction.**

Before the recent papers on tensors, compositional design, elliptic curves, the Mandelbrot set and the Riemann hypothesis appeared, R²D had specified how identification through counting can fail. The same test tells me when a distinction can safely disappear.

## 188.2 Arithmetic tensor geometry

**The December geometry distinguishes two tables I published in October. A third table shows exactly what the geometry leaves unresolved.**

[Addendum 113](https://github.com/r2dscience/r2d-canon-publication/blob/cd2eff735f86b34ba0f683b4686ae0bc5e1485b5/addenda/addendum-113-r2d-and-the-black-hole-information-paradox.md#L176-L260) modeled two preparations and two possible radiation records. The totals for each preparation and each record agreed in both tables. Only in the first could I identify the preparation from a single record.

OpenAI’s [*Arithmetic tensor geometry*](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268) (ATG), dated December 11, assigns a geometric cost to sharing a label across sites. The paper gives a lower bound on that cost even when two kinds of approximation are allowed.

In their [three-site example](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L306-L334), split the sites into two groups in every possible way. Each split turns a tensor into a matrix. Two tensors have the same matrix rank across every split. Yet the gap between their geometric values can grow without bound.

### The October tables under the December test

Place the preparation and the record one unit apart. At that distance the spectral value of a nonzero matrix is the base-two logarithm of its rank. Rank one gives zero. Rank two gives one.

I use the October tables with eight realizations per preparation. Each pair counts how many ways preparations A and B can produce the indicated record. The third row is a new test.

| Table | Record 0 (A, B) | Record 1 (A, B) | ATG value | Exact recovery |
| --- | --- | --- | --- | --- |
| October I | (8, 0) | (0, 8) | 1 | Yes |
| October II | (4, 4) | (4, 4) | 0 | No |
| Additional test | (6, 2) | (2, 6) | 1 | No |

In the new table, record 0 admits six realizations of A and two of B. It favors A while still allowing B. The spectral value is the same as in the first table.

There are exactly nine nonnegative integer tables with these row and column totals. The number of ways A produces record 0 ranges from zero to eight and fixes the rest. At four the two pairs are identical. Only at zero and eight does each record identify a single preparation.

**Eight tables have spectral value one. Only two of those eight permit exact recovery.** Exact recovery requires just one nonzero entry in each pair.

[Addendum 183](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-183-enclosing-compatibility-and-the-spectral-value.html#three-tables-give-two-spectral-values) extends the comparison to eight switches. Three tables agree on all 6,305 counts that leave at least one switch unspecified. Their spectral values on a unit segment are 0, 1 and 1. Count realizations with an even number of switches on and subtract those with an odd number. The results are 0, +256 and −256.

## 188.3 One missing turn in the Mandelbrot set

On December 13, [Addendum 167](https://github.com/r2dscience/r2d-canon-publication/blob/365931dabdec40d1723beda4c414c61cd1b744b9/addenda/addendum-167-multiplicity-before-geometry.md#L184-L199) placed four labels into two pairs in two different ways. Both classifications had the same counts at every level. The relationship lost in the count was which labels belonged together.

In the Mandelbrot set, a satellite component attaches to a parent. When the child’s period is five times the parent’s, four different attachments are possible. Their rotations are one, two, three or four fifths of a turn. The period records the factor five. It leaves the numerator undecided.

**Keep every period and omit just that one rotation from an otherwise complete record. Four histories remain, even with infinitely many later entries.**

Each attachment admits the same later relative choices. A count has lost a distinction that no later count of the same kind can restore. A factor of two admits only a half turn. I can omit that rotation and lose nothing. The permitted attachments decide this before I calculate a single coordinate.

Manvir Jaswal’s December 21 manuscript on [local connectivity at satellite parameters](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-187-even-a-point-requires-an-explanation.html#the-geometry-of-a-complete-return) supplies the decisive geometric result. For the nested satellite copies considered here, starting from the full Mandelbrot set with unbounded period multipliers, the copies along each complete history shrink to one parameter. The Mandelbrot set is locally connected there.

[Corollary 187.3](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-187-even-a-point-requires-an-explanation.html#what-area-before-radius-predicts) combines the two results. Nesting, compactness, connectedness and separation give four connected components in the restricted set. Shrinking gives **exactly four points**. The [Lean proofs](https://github.com/r2dscience/r2d-lean/tree/bf85790b06a2b7506d98a2cf503be039b3d9a2b7/UnitResolution) make Jaswal’s geometric bounds explicit assumptions. With the same counting rules, a [different geometry](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-187-even-a-point-requires-an-explanation.html#what-counts-as-one-unit) can leave an entire segment.

## 188.4 When three correct lists admit impossible designs

On November 20, [Addendum 122](https://github.com/r2dscience/r2d-canon-publication/blob/67f3a2e0bc12b1d779030ef8e19fa6bae6339417/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md#L217-L249) showed how joining two correct lists through a shared label can turn two permitted combinations into four. On November 30, Lee Marom and Markus J. Buehler introduced [FormalGen](https://arxiv.org/abs/2611.41809), which uses Lean to verify how physical mechanisms fit together. I applied the earlier test to an equation in its bamboo model.

The equation requires *h = a + b*. Give *a* and *b* twenty integer values each, from 1 to 20. There are 400 valid triples. Keep every permitted pair of values for each pair of variables, then join the three lists. The joined lists admit [5,340 triples](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-186-enclosing-compatibility-before-compositional-design.html#two-exact-projections-that-cannot-be-recomposed).

For instance, *a = 1* can occur with *h = 3* if *b = 2*. Likewise, *b = 1* can occur with *h = 3* if *a = 2*. The pair *a = b = 1* is also permitted. Put all three pairings together and one plus one has to equal three.

**All three lists are exact. Their recombination admits 4,940 impossible triples.** This is my test of what the separate lists preserve. FormalGen itself retains joint constraints.

## 188.5 What equality of ranks establishes

The Birch and Swinnerton-Dyer conjecture, or BSD, relates two counts. One counts independent rational directions on an elliptic curve. The other gives the order of the first nonzero term in the expansion of the curve’s *L*-function about *s = 1*.

On December 13, I [applied R²D to BSD](https://github.com/r2dscience/r2d-canon-publication/blob/365931dabdec40d1723beda4c414c61cd1b744b9/addenda/addendum-167-multiplicity-before-geometry.md#L328-L361). I separated the position of the first nonzero term from its coefficient. The expressions 3(*s* − 1)² and 7(*s* − 1)² both vanish to order two at one. The count two cannot distinguish three from seven.

On December 19, OpenAI [reported a proof of the rank equality](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/README.md) for elliptic curves over the rationals. The general formula for the leading coefficient remains open in that work. A [companion manuscript](https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md) reports that the Tate–Shafarevich group is finite. This group records arithmetic classes that look trivial in every local comparison but can remain distinct globally. Establishing finiteness still leaves the exact number of classes to determine.

The distinction between rank and leading coefficient goes back to the [classical conjecture](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf). In July 2025, [Asuka Shiga](https://arxiv.org/abs/2507.18574v1) exhibited infinitely many pairs of non-isomorphic elliptic curves sharing even their *L*-functions and BSD invariants. Shiga’s result predates the public canon. What R²D identified six days before the December announcement was the limit of the conclusion one could draw from rank equality alone.

## 188.5a The Riemann hypothesis and Boltzmann’s 140 {#the-riemann-hypothesis-and-boltzmanns-140}

**One infinite list of exact counts identifies every prime. Another can leave the identity of an entire number field unresolved.**

In [Addendum 173](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-173-what-is-a-prime-number.html#the-minimum-number-of-visits), I marked every second occurrence, every third occurrence and so on through ten. Two counts agree whenever both are marked or both are unmarked. I returned to the same three consecutive positions in the joint cycle and observed only the agreements among larger counts. Eleven visits suffice to recover every pairwise agreement among the counts through ten. Ten visits can fail.

When I include eleven among the smaller counts, I need thirteen visits. Including twelve leaves the requirement at thirteen. Including thirteen raises it to seventeen. **From nine onward the requirement increases exactly at the primes.**

The jump from eleven visits to thirteen counts as one increase. So does the jump from thirteen to seventeen. Through thirty there are six increases, at 11, 13, 17, 19, 23 and 29. Adding the four primes through eight gives ten. Keeping that running total at every integer lets me recover the primes one by one.

The Riemann hypothesis puts every nontrivial zero of the Riemann zeta function on the line with real part one half. In the language of [§173.10](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-173-what-is-a-prime-number.html#the-distribution-of-changes-in-the-recovery-count), it bounds how far the accumulated number of increases can depart from its smooth estimate. The recovery argument identifies the events. The Riemann hypothesis constrains their distribution.

On November 20, Levent Alpöge [announced a formally verified proof](https://www.claymath.org/news/millennium-prize-problems-update/) developed [with Claude](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/). OpenAI’s [December 11 manuscript](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/README.md) extends the conclusion to the Dedekind zeta function of every number field.

A [Dedekind zeta function](https://math.mit.edu/~drew/ArithmeticEquivalenceLectureNotes.pdf#page=1) records an infinite table. For each positive integer it counts the nonzero integral ideals of that norm. Among the ordinary integers, the multiples of five form an ideal. Its norm is five because division by five leaves five possible remainders.

I can also count ideals by the relationship that makes several of them one class. Two ideals belong to the same class when multiplying one by a nonzero element of the field gives the other. The number of distinct classes is the *class number*.

In 1994, [Bart de Smit and Robert Perlis](https://arxiv.org/pdf/math/9410216#page=2) exhibited two number fields with identical counts in every column. They have the same zeta function and therefore the same zeros. **One field has twice as many ideal classes as the other.**

**This is Boltzmann’s 140 taken to infinity.** Two distributions of energy in Boltzmann’s table give the same count of 140 arrangements. The two number fields agree in every column of an infinite table.

In the first record each increase locates a prime. In the second I can count every ideal at every norm and still lose the relationship that makes many ideals *one* class.

## 188.6 What R²D predicted

**R²D anticipated that every count in a description could be correct while the description still failed to identify the whole.**

The recovery criterion is a familiar fact about functions. In R²D I use it to decide what to measure. Specify what counts as one. Hold the proposed counts fixed. Change the relationship among the things counted. If the answer changes, no improvement in the precision of those counts can recover it.

I published the criterion and explicit examples of failure before these recent manuscripts appeared. The tensor calculation, the design counts and the four-point result came afterward. The example of de Smit and Perlis predates R²D. In December I applied the criterion in Addendum 173 to distinguish the recovery of each prime from the bound on their distribution. The mathematics of each field establishes which alternatives actually exist.

The strongest test makes two predictions on the same set of possibilities. It specifies a comparison that will fail and one that will succeed. The ring gives a precise example. Counting every individual move fails. Comparing the first move with the third succeeds in every case. That is the structural predictive power I claim for R²D.

**Before I ask for a more accurate count, I can establish whether a perfectly accurate count would answer the question.**

## 188.7 Where R²D began

**Kepler, Carnot, Boltzmann, Schwarzschild and A. V. Hill all counted the right thing.**

[Kepler](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-040-keplerian-closure-occurs-before-gravitational-force.html#kepler-ii-defines-areal-recurrence) gave me a way to divide a planet’s year into four equal parts. I draw four lines from the Sun to the ellipse so that the four sectors have equal area. The planet takes exactly a quarter of its year to sweep out each sector. On an eccentric orbit it can travel very different distances in those four equal intervals.

[Carnot](https://r2dscience.github.io/r2d-canon-publication/canon/part-ii.html#carnot-provides-the-complementary-calibration) took one complete cycle as the unit. At the end of the cycle the gas in the engine is back in its initial state. The weight it lifted stays up. If I compare the initial and final states of the gas, I miss all the work the engine delivered. If I plot pressure against volume throughout the reversible cycle, the area enclosed by the loop gives me that work.

[Boltzmann](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-177-what-did-boltzmann-count.html#two-distributions-with-the-same-multiplicity) put the distinction in two columns of his 1877 table. In the middle column, rows 9 and 11 describe different distributions of energy among seven molecules. In the last column, both rows give exactly 140 arrangements. In [Addendum 177](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-177-what-did-boltzmann-count.html#the-distribution-of-the-final-arrangements) I gave one additional unit of energy to any one molecule in each arrangement. Both rows led to 665 distinct final arrangements. When I grouped them by their final energy distributions, the counts were 105, 420 and 140 for one row and 210, 35 and 420 for the other. **Keeping track of which arrangements belonged together identified the starting row.**

In [Schwarzschild’s geometry](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-041-gravitational-area-occurs-before-areal-radius.html#schwarzschild-geometry-makes-the-distinction-explicit), *area before radius* is literal. The surface area of a sphere defines its areal radius. For circular free fall in the vacuum outside a spherical star, [Kepler’s third law holds exactly](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-158-bound-closure-occurs-before-force-and-gravitational-geometry.html#keplerian-compatibility-selects-the-schwarzschild-clock-coefficient) when I use that radius and time normalized at infinity. One such orbit gives me the star’s gravitational mass. Two such stars with the same mass and surface area can have different internal density profiles and [identical exterior geometries](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-042-gravitational-retention-occurs-before-schwarzschild-geometry.html#the-complete-exterior-geometry). Measuring every possible exterior circular orbit would still leave those interiors indistinguishable.

In R²D, the enclosing relationship determines which realizations count as one. The EP projection error is to make the count of those realizations determine the relationship that defined them.

I first encountered that inversion in muscle.

**A more detailed count can be less informative than the count it was intended to explain.**

In 1938, [A. V. Hill](https://doi.org/10.1098/rspb.1938.0050) established the relationship among muscle force, shortening velocity and shortening heat. In 1957, [A. F. Huxley](https://pubmed.ncbi.nlm.nih.gov/13485191/) reconstructed Hill’s force–velocity relationship from the proposed behavior of individual myosin crossbridges.

I approached the problem from the opposite direction.

In [1998](https://pubmed.ncbi.nlm.nih.gov/9501195/), my colleagues and I resolved two distinct orientations of the myosin light-chain domain. We could distinguish the two states of the switch.

In [1999](https://pmc.ncbi.nlm.nih.gov/articles/PMC1300540/), we held active scallop muscle at a fixed length and simultaneously measured force and the distribution of myosin between the two states. Figure 1 shows the response to adding 50 mM inorganic phosphate. **Force fell by an average of 14% while the estimated fraction of strongly bound myosin changed by only 0.3 percentage points** (Table 1).

Within the resolution of our measurements, the same molecular population count accompanied two very different muscle forces.

In [2000](https://pubmed.ncbi.nlm.nih.gov/11032344/), David Thomas and I derived Hill’s force–velocity equation from the thermodynamics of the motor ensemble and the force dependence of the reaction rates. The force of the whole muscle entered the chemical balance of the individual switch.

For a given load, Hill’s equation told me the steady shortening velocity of the muscle. Multiplying the force by that velocity told me how much mechanical power the muscle would deliver. I could answer both questions without identifying which myosin molecules were bound.

Hill had already identified the relationship that the molecular mechanisms were required to realize.

**The scientific advance was recognizing that Hill had counted the right thing.**

[This is where R²D began.](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-165-muscle-contraction-the-experimental-origin-of-r2d.html) The failure of identification we observed in muscle is precisely what R²D anticipated in the mathematical examples described here.

**Before attempting a more accurate count, establish what counts as one.**
