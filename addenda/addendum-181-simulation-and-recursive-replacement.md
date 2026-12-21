---
r2d_id: "addendum-181"
title: "R²D Addendum 181 — Simulation and Recursive Replacement"
subtitle: "Why an Exact Simulation Can Give a False Account of Its Source"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 181
text_status: "authoritative"
review_status: "author_approved"
publication_status: "published"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-19"
revision_date: "2026-12-21"
canon_revision: "2026-09-25"
approval_date: "2026-12-21"
promotion_basis: "explicit_author_authorization_2026-12-21"
---

**Josh E. Baker** · Revised December 21, 2026  
**Status** Author-approved for canon publication

I can use one physical system to simulate another for a specified comparison. **I can reproduce every result of that comparison and still be wrong about how the original system produced it.**

## 181.1 Two switches and one bit

The light on my stairs is off when the upstairs and downstairs switches agree. At the switch boundary, both up and both down are distinct arrangements. At the boundary of the light, they count as one state, *off*. The two ways the switches can disagree count as one state, *on*. Each state of the light has multiplicity two.

That change in count identity is **recursive replacement**. It holds whether or not I build a computer model of the light.

Moving either switch reverses the state of the light. I can simulate that relationship on a computer. I begin with the light off. Each time I am told that someone has moved a switch, I change one bit. I can report whether the light is on or off without ever being told which switch moved.

In Addendum 180 I used the light nine times. I turned it on and off each time. There were 262,144 ways to make the 18 moves. My simulation gives the correct answer after every move in every sequence. It works just as well for any number of moves.

## 181.2 One change in the instruction

I begin with both switches down. I turn on the light downstairs. I can turn it off downstairs or upstairs. The computer reports that the light is off in either case.

I change the instruction from *reverse the downstairs switch* to *leave the downstairs switch down*. If the switch is down, it stays down.

| Positions before the instruction | Light before | Light after |
|:---------------------------------|:------------:|:-----------:|
| Both down | Off | Off |
| Both up | Off | On |

The computer begins with the same bit and receives the same instruction in both cases. It cannot give both correct answers.

I can make the original simulation work again by telling the computer whether the downstairs switch actually moved. To do so I have to distinguish the two positions of that switch. I have put the missing comparison back into the experiment and supplied the computer with the result.

**My simulation can follow every reversal of the light. It cannot tell me whether the new instruction will reverse it.**

## 181.3 Area before radius

I place a circular light behind a square array of nine point detectors, three across and three down. The middle detector is at the center of the light. Each detector reports whether the point directly behind it is luminous.

The detectors are one centimeter apart. The circle has an area of five square centimeters. Its radius is about 1.26 centimeters. The center and the four nearest detectors register light. The four corner detectors are outside the circle.

I use the five positive readings to build a second light. At each of the five positions I center a luminous square one centimeter on a side, with its edges parallel to the grid. The five squares form a cross.

The two lights have the same area. They agree at every detector, including the four that register no light.

I leave the detectors in place and turn each source through 45 degrees about its center.

![](figure-181-circle-and-cross.png){width=100% fig-alt="The circle and the unturned cross light the center and four nearest detectors. Turning the cross 45 degrees lights the center and the four corners instead."}

| Source | Center | Four nearest | Four corners | Total lit |
|:-------|:------:|:------------:|:------------:|:---------:|
| Circle, either orientation | 1 | 4 | 0 | 5 |
| Cross, before the turn | 1 | 4 | 0 | 5 |
| Cross, after the turn | 1 | 0 | 4 | 5 |

**Even after the turn, the count is right. Eight of the nine readings are wrong.**

I began with a circle, built a cross from my readings and used the cross to reproduce those readings exactly. If I now explain the circular light as an assembly of five luminous squares, I have given an accurate account of how I built the cross.

## 181.4 The origin of a computational artifact

In R²D, *area before radius* expresses the priority of the enclosing relationship in defining the distinctions I can count. In this example I specified both the area and the circular form. Together they determine the radial extent. The spacing and orientation of my detectors enter when I read that extent as five points on a square grid.

In the first experiment the square grid belongs to my instrument. In the second I built that grid into the source. My first set of readings told me where to put the squares.

I can also cut a single cross-shaped opening in a sheet and light it from behind. I recover the entire outline of the five squares at every angle. Even a perfect measurement of that outline leaves open whether the source consists of five separate lights.

With five separately powered lights I can switch off one square and predict which part of the image will go dark. I can repeat the test with each of the other four. Now I have evidence that the pattern depends on the separate operation of its parts.

**A computational artifact would have to be generated from the bottom up.** It is one thing to read a computation from an observed pattern. It is another to show that a particular operation produced the pattern. In a numerical calculation I can rotate the grid while holding the physical problem fixed. If a preferred direction in the answer turns with the grid, I have evidence that the grid introduced it.

Beane, Davoudi and Savage predict a possible directional pattern in the highest-energy cosmic rays for a simulation on a particular cubic lattice. Their proposal gives us a way to constrain that model. Finding the pattern in the sky would still leave us with the distinction between the cross I cut from a sheet and the cross I assembled from five lights.

## 181.5 Why the simulation works

Horsman and colleagues distinguish the physical evolution of a device from the calculation we use it to perform. A correspondence between the device and the system under study specifies what the simulation can tell us.

Rosas and colleagues describe a condition they call *computational closure*. Several changes distinguishable at one scale can be counted together at another scale while preserving a definite rule for the next change. For the stair light, reversing either switch always takes me from off to on or from on to off. The new instruction in §181.2 breaks that agreement.

Both up and both down still count as *off* after I add the new instruction. What changes is whether *off* suffices to predict the next state. I can simulate the enlarged set of instructions by keeping track of all four switch arrangements. That simulation succeeds even though it distinguishes every arrangement I started with.

In R²D the enclosing relationship determines which arrangements count together. The test for simulation asks whether the distinctions I retain suffice to reproduce each subsequent reading. Success on that test alone establishes no change of count boundary.

**A difference can be indispensable to the system I am studying and immaterial to the comparison I am making.**

## 181.6 A box of bits and a skull full of neurons

A box of bits can no more contain the universe that sustains it than a skull full of neurons can contain the world that sustains me. I can picture the circulation delivering oxygen to my brain. I cannot replace that oxygen with my picture of it.

Addenda 85 and 88 distinguish the world I can represent from the world on which the act of representation depends. A small device can reproduce a relationship extending over a great distance. The size of the device alone tells me very little about the extent of that relationship.

The physical cost of a simulation depends in part on the distinctions it has to preserve. The one-bit account of the light works for an arbitrarily long sequence. To record which switch moved on each of the 18 occasions, I must distinguish 262,144 possible records. To report the present positions of the two switches I need to distinguish only four.

Gödelian incompleteness concerns a different limit. In Addendum 174 I included a 129th candidate in a count and removed it if a proof of a contradiction appeared in Peano arithmetic. A computer can check the proof codes through any specified finite bound. Certifying that the candidate survives every bound amounts to proving the consistency of the arithmetic. If consistent, that arithmetic cannot supply its own proof of consistency.

To rule out a simulation on this basis, I would have to show that reproducing the physical process requires the program to settle the undecidable question. It can perform each successive check without ever settling that question.

## 181.7 The simulation hypothesis

The proposal that another civilization has simulated our experience places a computer in a world that encloses the simulation. The computer, the civilization and the conditions that sustain them still require a physical account. Moving the apparatus outside our observable universe leaves the direction of dependence intact.

R²D explains why a computational description can be accurate without taking computation as a primitive. The claim that we inhabit someone else’s simulation requires independent evidence.

I can say exactly where the five squares came from. I used my reading of the circle to make them. To put those squares back inside the original circle as the cause of the reading is the epiphenomenological (EP) projection error of Addendum 105.

**Information is a bottom-up reading of top-down replacement. Computation is a bottom-up reading of top-down recursive replacement. In a simulation I use that reading to reproduce a specified relationship in another system.**

## Mathematical appendix

<a id="a.-exact-replacement-through-successive-changes"></a><a id="a-exact-replacement-through-successive-changes"></a>

### A. Exact simulation through successive changes

Let $x$ denote a state of the original system and $p(x)$ the distinction retained by the simulation. Let $T_a$ be a change of the original system under an allowed instruction $a$. A deterministic simulation using only $p(x)$ and $a$ gives the correct next reading exactly when

$$
p(x)=p(y)\quad\Longrightarrow\quad p(T_a x)=p(T_a y)
\qquad\text{(181.1)}
$$

for every pair of states and every allowed instruction, assumed here to be available in every state. The common value defines the simulated change $S_a$ by

$$
S_a(p(x))=p(T_a x).
\qquad\text{(181.2)}
$$

Starting with matching readings, (181.2) restores agreement after one change. Reapplying it proves agreement after any finite sequence. If (181.1) fails, one simulated state requires two different responses to the same instruction.

For the identity map $p(x)=x$, (181.1) holds for every deterministic change on the original state space. Every original distinction survives. The criterion for exact simulation therefore holds even when the count boundary stays fixed.

Write $d$ and $u$ for the two switch positions, $0$ for down and $1$ for up. The light is given by $p(d,u)=d\oplus u$, where $\oplus$ denotes addition modulo two. Reversing either switch changes $p$ to $1-p$. Setting the downstairs switch down gives $p(0,u)=u$.

The present light and the light after setting the downstairs switch down determine $p$ and $u$, hence also $d$. All four initial positions are distinguishable under these tests. Four internal states are necessary and sufficient for the enlarged simulation if it receives only the instructions and has no other record.

### B. Equal areas and unequal readings

Measure lengths in centimeters. The centered circle has radius $\sqrt{5/\pi}$, strictly between $1$ and $\sqrt{2}$. The cross consists of five unit squares centered at the origin and its four nearest grid points. Their interiors are disjoint.

After a 45-degree turn, a nearest detector at $(1,0)$ has coordinates $(1/\sqrt{2},-1/\sqrt{2})$ relative to the cross. Both absolute coordinates exceed $1/2$, so the point is outside both arms. A corner detector at $(1,1)$ has coordinates $(\sqrt{2},0)$. It lies inside the arm extending to $3/2$. Symmetry gives the other six changes. The center stays lit.

The area and the number of positive readings agree in both orientations. The identities of the positive readings agree in only one of the two.

## Sources and canonical connections

1. R²D Addenda [85, §§9.1–2](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-085-local-agency-and-enclosing-dependence.md), [88, §4](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-088-sustained-closure-experience-and-recursive-surveying.md) and [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md). Enclosing dependence and the observational inversion.
2. R²D Addenda [123, §123.6](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-123-enclosing-possibility-before-model-based-decision.md), [167, §§167.8–10](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-167-multiplicity-before-geometry.html) and [170, §170.8](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html). Simulated continuations, area before radius and equal counts.
3. R²D Addenda [174, §§174.6 and 174.9](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html), [178, §§178.1–2](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-178-information-and-recursive-replacement.html) and [180, §§180.1–5 and Appendix B](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-180-computation-and-recursive-replacement.html). Certification, information and computation.
4. Silas R. Beane, Zohreh Davoudi and Martin J. Savage, [*Constraints on the Universe as a Numerical Simulation*](https://arxiv.org/abs/1210.1847). A proposed observational test for a particular lattice.
5. Horsman, Stepney, Wagner and Kendon, [*When Does a Physical System Compute?*](https://arxiv.org/pdf/1309.7979#page=16), pp. 16–18. Physical implementation and representation.
6. Fernando E. Rosas and colleagues, [*Software in the Natural World*](https://arxiv.org/pdf/2402.09090#page=6), Fig. 4. Computational closure under a change of scale.
7. Mir Faizal and colleagues, [*Consequences of Undecidability in Physics on the Theory of Everything*](https://arxiv.org/abs/2507.22950) and [their reply](https://jhap.du.ac.ir/article_2056.html). Evan Redden, [*Provability vs. Execution*](https://arxiv.org/abs/2512.11807). The dispute over what incompleteness implies for simulation.
8. Franco Vazza, [*Astrophysical Constraints on the Simulation Hypothesis for This Universe*](https://doi.org/10.3389/fphy.2025.1561873), and Eliott Edge and Chad Ashton Brown, [commentary](https://doi.org/10.3389/fphy.2026.1808725). Resource estimates under different requirements for reproduction.
9. Nick Bostrom, [*Are You Living in a Computer Simulation?*](https://simulation-argument.com/simulation/). The argument concerning simulations of observers.
