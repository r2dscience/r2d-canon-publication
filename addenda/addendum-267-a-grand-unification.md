---
r2d_id: "addendum-267"
title: "R²D Addendum 267 — A Grand Unification"
subtitle: "How enclosing multiplicity connects mathematics and physics"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 267
text_status: "authoritative"
review_status: "author_approved"
publication_status: "published"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
approval_date: "2027-01-01"
promotion_basis: "explicit_author_authorization_2027-01-01"
date: "2027-01-01"
canon_revision: "2026-09-25"
---

**Josh E. Baker** · January 1, 2027

**Status** Educational addendum · Author-approved for canon publication

## Abstract

I flip the second of two switches. One detector reports a change. Another reports that the state stayed the same. Both are right.

In Recursively Realized Distinguishability (R²D), the enclosing relationship defines which changes preserve an identity. We can then count how many realizations share that identity. Changing what we count can change the geometry, the units and the physical theory. The counting rule stays the same.

**We have to establish what counts as One before we can count how many.**

## 267.1 One replacement, three readings

The two circles at the top of the figure contain the same four realizations.

$$
A=(+,+),\qquad B=(+,-),\qquad C=(-,+),\qquad D=(-,-).
$$

Replace $A$ with $B$. Compare three readings of that single change.

| What I read | Class containing $A$ | What I record for $A\to B$ |
|:---|:---|:---|
| First sign | $A, B$ | $+$ stays $+$ |
| Second sign | $A, C$ | $+$ becomes $-$ |
| Number of plus signs | $A$ alone | 2 becomes 1 |

Call the reading $\pi$ and the answer $i$. The multiplicity $W_i=\lvert\pi^{-1}(i)\rvert$ counts all the realizations giving that answer. The first two readers both count two. They disagree about whether $B$ can replace $A$ while preserving the answer.

**Each pair constitutes One. Each One counts as one at the next scale.**

The two ways to realize a positive first sign constitute *One*. Their common identity counts as *one* alternative at the next boundary. I can see both switches in perfect detail and still count zero changes in the first sign. Recursive counting requires no coarse-graining.

**Canon** [Part I, §3.2](https://r2dscience.github.io/r2d-canon-publication/canon/part-i.html) · [Addendum 188, §1](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-188-what-counting-cannot-identify.html) · [189, §1](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-189-entropy-as-squared-length.html) · [259, §§1–2](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html) · [260, §2](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-260-what-are-the-ones-beneath-one-bit.html) · [261, §2](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-261-what-are-you-counting.html)

<!-- page -->

![Figure 267.1. A Grand Unification. Follow the replacement of A by B from the two groupings at the top through the branches below. The six examples of closure identify what a theory requires a replacement to preserve.](figures/Addendum267/R2D-Grand-Unification-Bohr.png)

<!-- page -->

## 267.2 What a count can tell us

### Statistical physics and thermodynamics

Count plus signs. $D$ has zero, $B$ and $C$ each have one, and $A$ has two. This gives the three bars in the figure, with multiplicities $1,2,1$. Now fix the first sign instead. There are two rows, each with multiplicity two.

Boltzmann’s expression gives $S_i=k_{\mathrm B}\ln 2$ for either row. It gives the same entropy for either column. **The entropy tells me how many possibilities remain. It leaves open which ones remain.**

### Observation and information

Suppose all four realizations are equally likely. For a snapshot of $A$, reading the first sign alone leaves $A$ and $B$ possible. Reading the second sign alone leaves $A$ and $C$ possible. Each answer supplies one bit. Together they identify $A$.

$$
I_{\mathrm{first}}=\log_2(4/2)=1\ \mathrm{bit},\qquad
I_{\mathrm{both}}=\log_2(4/1)=2\ \mathrm{bits}.
$$

The snapshot rules out three alternatives for this occurrence. They remain among the possibilities the macrostate admits. Boltzmann’s entropy measures the multiplicity left within a class. Information measures the reduction in alternatives when I learn the answer.

### Computation and frequency

Flip the second sign at every tick. The update $g(u,v)=(u,-v)$ leaves each row in place and exchanges the columns. The first sign stays fixed. The second returns to its initial value after two ticks. With a tick of duration $\Delta t$, its frequency is $1/(2\Delta t)$.

### Arithmetic and Langlands

Read the same signs as choices of roots of $x^2=2$ and $y^2=3$. In the field of 49 elements, $8=1$ and $27=-1$. Raise both roots to the seventh power.

$$
x^7=2^3x=x,\qquad y^7=3^3y=-y.
$$

Frobenius at 7 keeps the first sign and flips the second. At each prime other than 2 and 3, ask which roots keep their signs. The two sign rules give the quadratic characters of Addendum 259.

In Addendum 259, the proposed absolute shtuka uses a nested family of comparisons called a *flag*. Under its chart rules, the flag distinguishes rows from columns. Entropy gives the size of the class. The flag distinguishes which realizations belong together.

**Canon** [Addendum 181](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-181-simulation-and-recursive-replacement.html) · [207](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-207-occupancy-before-observation.html) · [224](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-224-what-makes-a-return-a-clock.html) · [251](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-251-what-must-langlands-preserve.html) · [258](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-258-enclosing-multiplicity-and-the-absolute-shtuka.html) · [259, §§3–7](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html) · [260](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-260-what-are-the-ones-beneath-one-bit.html)

<!-- page -->

## 267.3 Geometry before observation

Each row meets each column in exactly one realization. Those four intersections define a geometry before we take a single snapshot.

### The Ising model

Mark two corners of a square on a simple cubic lattice. Adjacent marks share a bond. Opposite corners do not. The occupancy is two in either case, yet the two patterns can admit different numbers of compatible completions.

Divide the count after adding a mark by the count before. On the specified lattice, positive counts, nearest-neighbor locality and lattice symmetries give the ratio $ab^k$ for $k$ marked neighbors. The factor $a$ applies when none are marked. Each marked neighbor multiplies it by $b$. The dimensionless Ising coupling is $K=(\ln b)/4$.

### Continuous spacetime

Hold the area $A$ fixed. In the square grid of Addendum 263, $N$ distinguishable positions give each square area $A/N$. The ruler step is $\sqrt{A/N}$. The area defines the ruler. A clock requires a repeatable return and a reference against which to count it.

In the smooth limit the stepped outline approaches a circle. Below that limit the steps belong to the geometry. We can draw every one of them before placing an occupant on the grid. **A finer ruler and a longer record answer different questions.**

### Quantum interference and the Hopf fibration

For two coherent waves of equal amplitude, changing their relative phase can turn a bright fringe into a dark one. Advancing both phases equally leaves the pattern unchanged. A single detection records one spot. Repeated detections reveal the pattern while the individual paths remain unresolved.

The Hopf fibration gives the common shift a geometry. Normalize two complex amplitudes so that $|z_1|^2+|z_2|^2=1$. Multiplying both by the same phase moves the pair along a circle in $S^3$. Every position on that circle gives the same point on $S^2$. The circle contains all the realizations of **One** such reading.

### Horizon geometry

At the R²D quantum horizon I can read a frequency without resolving the individual returns. At the gravitational horizon I can read an area without resolving how many enclosing returns occurred. A fourfold gain in multiplicity illustrates the latter problem. The endpoints alone cannot tell one factor of four from two successive factors of two.

**Canon** [Addendum 185, §9](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.html) · [195](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-195-what-does-the-hopf-fibration-count.html) · [204](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-204-when-can-the-ones-be-replaced-separately.html) · [226](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-226-what-makes-a-correspondence-spatial-or-temporal.html) · [241, §1](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-241-gravitational-area-and-the-unreadability-of-its-recurrence.html) · [243](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-243-enclosing-multiplicity-in-quantum-gravity.html) · [263](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-263-geometry-before-observation.html) · [265, §4](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-265-the-ising-hamiltonian-from-enclosing-multiplicity.html)

<!-- page -->

## 267.4 What closure preserves

A full turn returns us to the same mark. Kepler lets me vary an orbit’s eccentricity while preserving a ratio. Carnot lets me change the working substance while preserving an efficiency. The circle marks a complete return. Each theory tells us what must survive.

| Example | What the comparison fixes | What a replacement must preserve |
|:---|:---|:---|
| Kepler | Total mass $M$ of a Newtonian two-body system | Period $T$ and semimajor axis $a$ satisfy $T^2/a^3=4\pi^2/(GM)$. |
| Schwarzschild | A circular geodesic, areal radius $r$ and time normalized at infinity | The angular frequency obeys $\Omega^2r^3=GM$. |
| Bohr | Ideal hydrogen at principal quantum number $n$ | The allowed radius is $a_n=a_0n^2$. |
| Carnot | A reversible engine between fixed reservoir temperatures | Its efficiency is $\eta=1-T_c/T_h$. |
| A. V. Hill | Muscle shortening under the conditions of Hill’s measurements | $(F+a)(V+b)=(F_0+a)b$ for force $F$ and velocity $V$. |
| Witten | The modular and vacuum conditions of the proposed $k=1$ spectrum | The coefficient of $q$ in $J(q)$ counts 196,884 states. |

**What does four mean?** At $n=2$ the Bohr radius ratio is $a_2/a_0=4$. In the ideal nonrelativistic hydrogen atom the same level admits four orbital states when spin is excluded. The same numeral gives a length ratio in one calculation and a state count in the other.

### The comparison that changes the answer

I came to R²D through muscle. A myosin head can bind and detach many times during one contraction. Mechanochemistry describes the switch. Hill’s equation relates the force and shortening velocity of the muscle.

In 1999 we varied inorganic phosphate at fixed muscle length. In each of two preparations, the estimated fraction of strongly bound heads changed by $0.003\pm0.010$. Force fell by 14% in one and 40% in the other. Measuring force revealed a difference the population reading missed.

Start at $A$ and flip the second sign repeatedly. Read the second sign. Then record $+$ when the signs agree and $-$ when they differ. Both records alternate identically forever.

**Now replace $A$ with $C$.** The second sign stays positive. Agreement becomes disagreement. One different replacement separates the two readings.

**R²D starts with the enclosure. It defines which replacements preserve One.**

**Sources** [Addenda 148](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-148-bound-closure-across-gravitational-and-quantum-reads.html) · [159](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-159-bound-closure-compatibility-occurs-before-physical-coupling.html) · [243, §6](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-243-enclosing-multiplicity-in-quantum-gravity.html) · [245, §8](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-245-the-absolute-shtuka-and-the-arithmetic-of-recursive-replacement.html) · [246](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-246-the-universality-of-enclosure-and-the-limits-of-mathematical-unification.html) · [259, §8](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html) · [262](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-262-two-states-within-two-states.html) · [Baker et al., Table 1](https://www.cell.com/article/S0006349599771006/pdf#page=4) · [Witten, §3](https://arxiv.org/pdf/0706.3359#page=33)

<!-- page -->

## 267.5 Guide to the formal results

The figure cites published Lean proofs of counting arguments. Each total covers the cited work, including supporting lemmas. Experiments and physical theories supply the interpretation of the counts.

**[R²D Part I](https://r2dscience.github.io/r2d-canon-publication/canon/part-i.html)** · [878 named results](https://github.com/r2dscience/r2d-lean/blob/5507f3665a968e712874d819c4c5f588371b60f6/PartI/Theorems.md) in the foundational project, including selected addenda.

| Branch | Addenda | Named results |
|:---|:---|---:|
| Statistical physics | [259](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html), [263](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-263-geometry-before-observation.html) | 262 |
| Arithmetic & Langlands | [251](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-251-what-must-langlands-preserve.html), [252](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-252-how-much-arithmetic-does-enclosure-determine.html), [253](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-253-the-geometry-of-compatible-replacements.html), [254](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-254-the-arithmetic-cost-of-a-geometric-distinction.html), [255](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-255-what-does-arithmetic-height-count.html), [256](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-256-what-forces-equal-replacement-intervals.html), [257](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-257-the-enclosing-origin-of-the-arithmetic-reference.html), [258](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-258-enclosing-multiplicity-and-the-absolute-shtuka.html), [259](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html) | 356 |
| Thermodynamics | [259](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html) | 150 |
| The Ising model | [264](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-264-what-makes-two-replacements-interact.html), [265](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-265-the-ising-hamiltonian-from-enclosing-multiplicity.html), [266](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-266-the-arithmetic-of-enclosing-multiplicity.html) | 152 |
| Observation | [207](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-207-occupancy-before-observation.html), [263](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-263-geometry-before-observation.html) | 272 |
| Information | [259](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html), [260](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-260-what-are-the-ones-beneath-one-bit.html) | 232 |
| Computation | [181](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-181-simulation-and-recursive-replacement.html), [259](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html) | 178 |
| Frequency | [224](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-224-what-makes-a-return-a-clock.html), [259](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-259-from-boltzmann-to-the-absolute-shtuka.html) | 251 |
| Continuous spacetime | [226](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-226-what-makes-a-correspondence-spatial-or-temporal.html), [239](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-239-continuous-gravitational-geometry-from-discrete-multiplicity.html), [263](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-263-geometry-before-observation.html) | 300 |
| Quantum interference | [243](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-243-enclosing-multiplicity-in-quantum-gravity.html), [263](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-263-geometry-before-observation.html) | 214 |
| Topology · Hopf fibration | [195](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-195-what-does-the-hopf-fibration-count.html), [204](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-204-when-can-the-ones-be-replaced-separately.html), [209](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-209-recursive-orbital-replacement-and-the-hopf-fibration.html) | 406 |
| Horizon geometry | [185](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.html), [241](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-241-gravitational-area-and-the-unreadability-of-its-recurrence.html), [242](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-242-the-incompatibility-of-quantum-and-gravitational-readability.html) | 266 |
| Closure | [213](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-213-the-form-of-muscle.html), [215](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-215-the-form-of-an-orbit.html), [243](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-243-enclosing-multiplicity-in-quantum-gravity.html), [262](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-262-two-states-within-two-states.html) | 324 |

### How to read the totals

The 29 addenda in the figure account for **2,175 named theorems and lemmas**. For example, the 150 results in Addendum 259 appear in several branches and enter the combined count once.

Addendum 204 reuses six results from 195. Addendum 242 reuses 34 from 241. The index assigns each to its first source. The horizon total includes 20 results written for Addendum 185 and 121 supporting results in its index. The Part I count is reported separately.

**Scope of the unification.** Take two readings of the same set of realizations. They define the same classes exactly when they agree, for every pair, on whether exchanging its members preserves the answer. Each theory supplies further structure, such as a lattice, a field or a clock. This educational addendum draws on existing proofs and adds no new Lean declarations.

**Formal sources** [R²D Formal Foundations](https://github.com/r2dscience/r2d-lean/blob/5507f3665a968e712874d819c4c5f588371b60f6/README.md) · [Part I verification](https://github.com/r2dscience/r2d-lean/blob/5507f3665a968e712874d819c4c5f588371b60f6/Verification.txt) · [Addendum 259 proof guide](https://github.com/r2dscience/r2d-lean/blob/5507f3665a968e712874d819c4c5f588371b60f6/Addendum259/PROOFS.md) · [Ising proof guide](https://github.com/r2dscience/r2d-lean/blob/5507f3665a968e712874d819c4c5f588371b60f6/Addenda264-266/PROOFS.md)
