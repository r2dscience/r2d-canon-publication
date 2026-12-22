---
r2d_id: "addendum-184"
title: "R²D Addendum 184 — Area Before Radius in Mathematics and Physics"
subtitle: "The counting geometry that unites mathematics and physical science"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 184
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
**Status** Author-approved for canon publication

**Tensors before integers is area before radius.**  
**Physical boundaries before objects is area before radius.**

I can count two plates before I bring them together. Nothing in the number two tells me whether I can count one connection.

I can calculate how many connections are possible without closing the latch once. I can close the latch without making the calculation. The fit gives both the calculation and the connection their meaning.

In R²D, *area* represents the enclosing organization of possibilities. A *radius* measures a distinction within that organization. The relationship comes first because it defines what counts as one.

**R²D supplies a counting geometry more primitive than numerical valuation, physical law, information and computation. It is the counting geometry that unites mathematics and physical science. Information and computation are bottom-up readings of that geometry.**

## 184.1 The same integers in different places

In Addendum 183 I gave each of eight switches two positions, off and on. A record specifies all eight positions and carries a mark. The mark can be a circle, a square or a triangle.

I make two collections of records, $A$ and $B$. In $A$ I allow all three marks when an even number of switches are on. In $B$ I allow all three when an odd number are on. Otherwise I allow only the circle. Zero is even.

| Number of switches on | Settings | Records per setting in $A$ | Records per setting in $B$ |
|:----------------------|:--------:|:--------------------------:|:--------------------------:|
| Even | 128 | 3 | 1 |
| Odd | 128 | 1 | 3 |

Each table contains 128 threes and 128 ones. Each collection contains 512 records. Fix any seven switches. The last switch completes one even and one odd setting. Either collection gives four records.

Each switch can be off, on or left free. All $3^8-2^8=6{,}305$ counts that leave at least one switch free agree.

Interchanging off and on at one site converts either table into the other. In arithmetic tensor geometry that operation is reversible. At any fixed placement of the eight sites the two tables have the same spectral value.

The two collections differ in **which settings carry the threes**. I can read that difference by comparing each collection with the same reference.

## 184.2 The integer that counts the fit

My reference collection is a second copy of $A$. I take one record from the reference and one from the collection under comparison. They fit when all eight switch positions agree. Their marks can differ.

With every switch off, I have three reference records. Each fits three records in $A$ and one in $B$. I count nine pairs with $A$ and three with $B$. Turn on just the last switch. Now I have one reference record. It fits one in $A$ and three in $B$.

| Setting | Reference paired with $A$ | Reference paired with $B$ |
|:--------|:-------------------------:|:-------------------------:|
| All eight off | 3 × 3 = 9 | 3 × 1 = 3 |
| Only the last on | 1 × 1 = 1 | 1 × 3 = 3 |
| Total | 10 | 6 |

Each of the 128 settings of the first seven switches gives one even and one odd completion. The same calculation applies to each pair of completions. I therefore count

$$
128\times 10=1{,}280,\qquad 128\times 6=768.
\qquad (184.1)
$$

Multiplying 512 by 512 gives 262,144 in either case. That calculation correctly counts every possible choice of two records. I asked for the number of choices that fit.

Write $R(x)$ and $T(x)$ for the numbers of records in the two collections at the complete setting $x$. The eight switch positions index each table. In this example each table is a tensor. Requiring a common setting gives the count in Addendum 120, Section 120.5.

$$
W(R,T)=\sum_x R(x)T(x).
\qquad (184.2)
$$

I multiply because every mark on one side can accompany every mark on the other at that setting. I add because the same pair cannot have two different settings. The requirement of a common setting tells me which entries to multiply.

**I use integers to write the tensor. I need the relationship the tensor preserves to determine the integer that counts the fit.**

“Tensors before integers” concerns the integer as a count of something. Once I know which entries belong together, I can reduce the whole reference table to two integers for this comparison.

## 184.3 The distinction belongs to the comparison

I can require agreement at all eight positions and still lose the difference between 1,280 and 768. I change only the reference.

I give each setting in the reference two realizations. Each of the 512 records in either collection now fits exactly two reference records. Both counts are 1,024. The two collections still differ at every setting.

For any reference let $E$ count its records with an even number of switches on and $O$ its records with an odd number on. Each even reference record fits three partners in $A$ and one in $B$. Each odd record fits one in $A$ and three in $B$. Consequently

$$
W(R,A)=3E+O,\qquad W(R,B)=E+3O.
\qquad (184.3)
$$

Subtracting gives an exact condition for distinguishing the collections by the number of fits.

$$
W(R,A)-W(R,B)=2(E-O).
\qquad (184.4)
$$

| Reference | $E$ | $O$ | Fits with $A$ | Fits with $B$ |
|:----------|:---:|:---:|:-------------:|:-------------:|
| A copy of $A$ | 384 | 128 | 1,280 | 768 |
| Two at every setting | 256 | 256 | 1,024 | 1,024 |
| A copy of $B$ | 128 | 384 | 768 | 1,280 |

**The reference distinguishes the two collections by this count exactly when the reference itself has an imbalance.**

I can reverse which collection gives me more fits without changing a single record in either collection.

For the difference alone I can go further. I need only the signed imbalance $E-O$. Two references give the same signed difference in fits exactly when they have the same imbalance.

Interchanging off and on at one site preserves the spectral value of a table. Make the interchange on both sides of a fit and every match survives. Make it on just one side and I have changed which positions meet.

Arithmetic tensor geometry allows me to relabel either table independently when I value it. The fixture I describe next holds the correspondence between the two tables fixed.

## 184.4 One physical connection

The following ideal fixture gives the comparison a mechanical expression.

A guide holds two plates in a fixed orientation. One plate has eight pins. At each site I put the pin in one of two positions, corresponding to off and on. The other plate has one hole at each site in one of those same two positions. A latch closes when the plates seat fully. A single misplaced pin prevents closure.

I put the marks on the backs of the plates. Three plates can have identical faces and different marks. I use the reference records for the pin plates and the records in $A$ or $B$ for the plates with holes.

I try every pin plate with every hole plate once. I release the latch between trials. I use a copy of $A$ for the pin plates. I obtain 1,280 closures with $A$ and 768 with $B$.

I can cover the eighth site so that I cannot see it. The count of closures remains unchanged.

I can also retract the eighth pin on every reference plate. Now each setting of the seven remaining pins occurs on four reference plates. Four hole plates in either collection accept that setting. Both counts become

$$
128\times4\times4=2{,}048.
\qquad (184.5)
$$

| Eighth pin on the reference plates | Fits with $A$ | Fits with $B$ |
|:----------------------------------|:--------------:|:--------------:|
| Extended and visible | 1,280 | 768 |
| Extended and concealed | 1,280 | 768 |
| Retracted | 2,048 | 2,048 |

**Hiding the eighth pin changes what I can see. Retracting it changes what I can join.**

With the pin in place I can distinguish the two collections by observing the latch alone. I need never see the pin.

With collection $A$ the 1,280 compatible pairs are ways of realizing the same closed connection. That multiplicity is **One**. At the counter the identity of a particular pair is replaced by its consequence, *one* closure. To record 1,280 occurrences in this test I have to make all 1,280 connections.

I can take the counter away. Once the latch closes I can lift both plates by picking up just one. The physical relationship that makes them one assembly survives the removal of my instrument.

## 184.5 Information depends on what must be distinguished

I extend all eight pins again and set two pin plates on the bench. On the first, all eight pins are off. On the second, only the first two are on.

Each plate fits three partners in $A$ and one in $B$. I can exchange the two pin plates in a count of partners and keep the same answer.

I now select a particular hole plate. All eight holes are in the off position. The first pin plate fits. The second does not.

| Pin positions | Partners in $A$ | Partners in $B$ | Fits the all-off plate |
|:--------------|:---------------:|:---------------:|:-----------------------:|
| All off | 3 | 1 | Yes |
| First two on | 3 | 1 | No |
| First only on | 1 | 3 | No |

For the count of partners, every setting with an even number of pins on gives me the same answer. Every odd setting gives me the reverse answer. I must distinguish even from odd. That one distinction is sufficient.

Suppose I have to make a record of the pin plate before I know which hole plate will be handed to me. I must be able to decide from my record and the selected hole plate whether they will fit.

Take any two different pin settings. There is a hole plate that matches the first setting exactly. It cannot fit the second. If I give both settings the same record, I will have to give the same answer for both. One answer will be wrong. Recording all eight positions suffices.

**Two classes suffice to count the partners. All 256 settings must remain distinguishable to decide every individual fit.**

The plates on the bench have stayed the same. I changed what the record has to do. The enclosing comparison determines which settings can replace one another without changing the result.

In Addendum 178 I called information a metaphor we use to account for replacement. Here I can specify exactly which distinctions the record must preserve. In the first comparison I can give the record to someone who never sees the pins. The single word *even* tells that person both counts once we have agreed on the two collections.

## 184.6 Computation carries a result into another comparison

I can determine the difference in the number of closures by trying every pair. I can also calculate it from the pin plates alone once I know the rules for $A$ and $B$.

I begin with a count of zero. For each pin plate I add one if the number of pins on is even and subtract one if it is odd. I can put the plate away as soon as I have made that change. When I have used every pin plate once, I double the result.

For the first reference the calculation gives

$$
384-128=256,\qquad 2\times256=512.
\qquad (184.6)
$$

The factor of two comes from the fit. Each even plate admits two more partners in $A$ than in $B$. Each odd plate admits two fewer.

The individual settings have disappeared from my running count. Even the two separate totals have disappeared. I can still predict that $A$ will give me 512 more closures than $B$.

Suppose I kept only the first pin position on each plate. Like even and odd, off and on divide the 256 settings into two equal classes. In the first reference, 256 plates have the first pin off and 256 have it on. I would calculate zero if I used those two counts in place of the even and odd counts.

**Both rules divide the settings into two classes of 128. Only one preserves the distinction the calculation requires.**

For this comparison the 128 even settings are ways of realizing **One**. In the running count I carry each occurrence of that One forward as a contribution of plus one. Each occurrence of the odd class contributes minus one. Many collections can leave the same final imbalance. That one result determines the difference in closures.

In Addendum 180 I described how one result becomes the input to another calculation. I work from the individual records to the answer. The explanation runs in the other direction. The comparison of the whole determines which substitutions preserve the answer at each step.

I used parity to calculate the difference in the number of fits. The latch closes without ever distinguishing even from odd.

## 184.7 From a count to a physical law

Let each closure advance a strip of paper by the same distance $d$. Releasing the latch leaves the strip in place. I start at zero for each collection and try every pair once. The total advances $X_A$ and $X_B$ then obey

$$
X_A-X_B=2d(E-O).
\qquad (184.7)
$$

With a copy of $A$ as my reference, the strip advances 512 steps farther with $A$. With a copy of $B$ it advances 512 steps farther with $B$. With two reference plates at every setting the advances are equal.

The fit determines which trials advance the strip. The feed mechanism determines the distance per advance. If it slips under load, the count of connections can remain exact while (184.7) fails.

**The fit defines one connection. The feed mechanism sets the distance per closure. Both enter the law for displacement.**

## 184.8 The object that enters a muscle experiment

When I count one folded myosin molecule I have already passed over a multiplicity.

Many arrangements of the protein and the water around it preserve the fold I recognize. Change the solvent sufficiently and the fold can be lost while the covalent chain remains intact. I still count one chain. I now count zero chains in the specified fold.

The solvent need never appear as an object in my count of folded molecules. It participates in the physical conditions that make such a count possible.

In 1999 my colleagues and I measured force and the distribution of myosin states in active muscle held at fixed length. In our scallop preparation, adding 50 mM inorganic phosphate reduced force by 14 percent. The estimated fraction of heads in the strongly bound state changed by 0.3 percentage points, with a reported standard deviation of 1 percentage point.

The force measurement distinguished conditions that the measured fraction did not resolve. I can divide the force by an estimate of the number of strongly bound heads in each condition. That division alone gives me no reason to assign the same force to each head across the two conditions.

In the fixture I specified a constant advance per closure. In muscle I had to test whether a molecular count carried a constant mechanical consequence. That required both measurements.

## 184.9 The counting geometry that unites the two

I used the same $x$ twice in (184.2). I required each pin to enter its corresponding hole in the fixture. The repeated index and the fit express the same enclosing requirement.

For each setting of seven pins I counted 10 fits with $A$ and 6 with $B$. Retract the eighth pin and I can pair any of four pin plates with any of four hole plates. I now count 16 fits with either collection.

On paper I make exactly the same change by adding the entries for the two positions of the eighth switch on each side before I multiply. The change in the calculation and the change in the fixture admit precisely the same additional pairs.

Here is one reason mathematics works in physical science. A mathematical expression can preserve the relationship that sustains a physical identity. I built that correspondence into the fixture. In muscle I had to investigate it.

Addendum 182 places enclosing compatibility before the shared index. Addendum 183 establishes how the permitted comparisons and the geometry assigned to shared indices determine the possible joint spectral values under the stated assumptions. Here the comparison also determines which records I can substitute for one another in a calculation.

**Information is a bottom-up reading of top-down replacement. Computation is a bottom-up reading of top-down recursive replacement.**

I can read the latch as reporting agreement. I can describe a counter as adding one. To explain the fit by saying that the plates exchanged information and computed agreement would reverse the explanation. In R²D that reversal is the epiphenomenological (EP) projection error.

After the latch closes I can still count two plates. I can now count one connection. The arithmetic of two has stayed the same. What I can count as one has changed.

**In mathematics and in physical science, even the unit requires an explanation. That is area before radius.**

## 184.10 Verification and sources

I checked (184.3), (184.4) and the criterion for equal counts in Lean for any number of switches. I also checked the eight-site example and the count with any one site left free. Section 184.5 gives the proof for the two recording tasks. The fixture is an ideal model. The muscle measurements are experimental. The common foundation is the broader thesis of R²D.

1. Josh E. Baker and Julie A. Ellsworth, [R²D, Part I](../canon/part-i.md), Sections 3.2, 3.8.2 and 5.1.3. Boundary, multiplicity and recursive replacement.
2. [Addendum 120](addendum-120-boundary-owned-identity-and-the-algebra-of-recursive-replacement.md), Section 120.5, [Addendum 167](addendum-167-multiplicity-before-geometry.md), Section 167.10, and [Addendum 171](addendum-171-what-counts-as-one-replacement.md). Matching, geometry and the unit carried forward.
3. [Addendum 182](addendum-182-counting-before-the-shared-index.md) and [Addendum 183](addendum-183-enclosing-compatibility-and-the-spectral-value.md), Sections 183.1–4. Shared indices, the three tables and their spectral values. [Lean proof of the classification](https://github.com/r2dscience/r2d-lean/blob/b6661a5960643a1273def845899b61da5f7afc33/SpectralCompatibility/R2DSpectral/ParityConverse.lean#L209).
4. [Addendum 178](addendum-178-information-and-recursive-replacement.md), Sections 178.2–4, and [Addendum 180](addendum-180-computation-and-recursive-replacement.md), Sections 180.5–7 and Appendix B. The distinctions a record must preserve and their use in a further comparison.
5. [Addendum 10](addendum-010-folded-statehood-occurs-before-the-folding-trajectory.md), Sections 15–19, and [Addendum 165](addendum-165-muscle-contraction-the-experimental-origin-of-r2d.md), Section 165.3. The folded state and the muscle comparison.
6. J. E. Baker, L. E. W. LaConte, I. Brust-Mascher and D. D. Thomas, [Mechanochemical Coupling in Spin-Labeled, Active, Isometric Muscle](https://doi.org/10.1016/S0006-3495(99)77100-6), *Biophysical Journal* 77, 2657–2664 (1999), Table 1.
