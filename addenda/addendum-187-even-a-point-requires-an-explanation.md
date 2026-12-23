---
r2d_id: "addendum-187"
title: "R²D Addendum 187 — Even a Point Requires an Explanation"
subtitle: "What singles out one parameter of the Mandelbrot set"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 187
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

**The first decision in counting is what counts as one unit.** In the Mandelbrot set, four different attachments to the same parent each require five returns. Count the returns and I get five. Count the attachments and I get four. Count the distinct periods they produce and I get one.

I can give you every period in an infinite sequence of satellite components and still leave as many possible points as there are real numbers. If I also tell you how each component attaches to its parent, I have specified one complete history.

**One history selects one nested whole. How many points that whole contains is a geometric question.**

Manvir Jaswal’s December 21, 2026 manuscript supplies the geometric result for the satellite nests considered here [1]. I start with the full Mandelbrot set and require the factors multiplying the successive periods to be unbounded. Under these conditions, one complete history singles out one complex parameter.

R²D explains why the unit matters even here. I can count a whole as one while it still has extent. To identify it with a point, I have to establish that its extent vanishes.

## 187.1 The point at which we start

To draw the Mandelbrot set, I choose a point $c$ in the complex plane. Starting at zero, I repeatedly square the result and add $c$.

$$
z_0=0,\qquad z_{m+1}=z_m^2+c.
\qquad (187.1)
$$

The Mandelbrot set $M$ consists of the parameters $c$ for which this sequence remains bounded. The points visited by the iteration are the successive values of $z_m$. The point I chose before starting the iteration was $c$.

I can reverse the comparison. I specify how successive satellite components attach to their parents and retain every parameter compatible with those attachments. Each finite list selects an entire copy of the Mandelbrot set. The map known as *tuning* gives a continuous one-to-one correspondence between the original and that copy [1, §2.5]. However small the copy, it contains as many points as the original.

**The calculation begins with a point. R²D begins with the enclosing relationships that distinguish it. At each step the attachments determine which parameters belong together. Only then can I measure how tightly they enclose the point. This is area before radius.**

## 187.2 Five returns and four ways to close

For every parameter inside the main cardioid of the Mandelbrot set, the quadratic map has an attracting fixed point. Its period is one. Regions with attracting cycles of longer periods attach to the boundary of the cardioid. Each such satellite component is the main component of a smaller copy of the Mandelbrot set. We can repeat the comparison within that copy.

Let the parent component have period $n$. An attachment has a rotation number $a/q$ in lowest terms, measured in turns. I take $-1/2<t\leq 1/2$ for $t=a/q$. The child component has period $qn$. For a parameter inside the satellite, $q$ dynamical rays land together at a point of the continued parent cycle. One parent return advances their labels by $a$ places in cyclic order. Number the rays counterclockwise from zero. A negative step runs clockwise.

| Rotation | Successive labels through the first return | Child period |
|:---------|:-------------------------------------------|:-------------|
| 1/5 | 0, 1, 2, 3, 4, 0 | 5n |
| 2/5 | 0, 2, 4, 1, 3, 0 | 5n |
| −1/5 | 0, 4, 3, 2, 1, 0 | 5n |
| −2/5 | 0, 3, 1, 4, 2, 0 | 5n |

**Five returns, four attachments, one period.** Each attachment closes after five parent returns. Their common period is $5n$.

For the period comparison, R²D calls the four ways of realizing that identity **One**. When the enclosing count takes $5n$ in place of the four ways of realizing it, the One counts as *one*. The same four attachments count separately when I distinguish where the child joins the parent.

This is the distinction between closure and recursive replacement in Addendum 171. A return completes a cycle. Replacement occurs when the common result takes the place of the separate realizations in the enclosing count. Following one particular attachment into its child copy is a refinement of the record.

Write $P_k$ for the period after $k$ attachments and $A_k$ for the number of distinct attachment histories with that same prescribed list of period factors. At each level the number of reduced rotations with denominator $q$ is Euler’s totient $\varphi(q)$. Every parent admits the same choices [1, §2.1].

$$
P_k=\prod_{j=1}^{k}q_j,\qquad A_k=\prod_{j=1}^{k}\varphi(q_j).
\qquad (187.2)
$$

With both factors fixed at five, the periods are one, five and twenty-five. Sixteen distinct pairs of attachments give exactly that record.

## 187.3 The geometry of a complete return

Write $N_0=M$ and let $N_j$ be the satellite copy selected inside $N_{j-1}$ by the rotation $t_j=a_j/q_j$. The complete record specifies a nest of compact connected sets.

$$
M=N_0\supset N_1\supset N_2\supset\cdots .
\qquad (187.3)
$$

Nesting guarantees that some parameter satisfies every restriction. Nesting alone leaves open whether two different parameters can satisfy them all. Concentric disks whose radii decrease toward one retain an entire disk.

**Jaswal’s Theorem 1.1.** If the denominators $q_j$ are unbounded, the diameters of the copies tend to zero. Their intersection consists of a single parameter $c$, and the Mandelbrot set is locally connected at $c$ [1, pp. 2–5, 132–133].

Local connectivity means that every neighborhood of $c$ in $M$ contains a connected neighborhood of $c$ in $M$. The proof changes the boundary of comparison. Write $f_c(z)=z^2+c$ and take $n$ iterations together as the return map $F=f_c^n$. The filled Julia set consists of the starting values of $z$ whose orbits remain bounded for this $c$. Viewed from its exterior, the return multiplies angles by $2^n$ modulo one. A typical angle has $2^n$ preimages on that circle.

The same return, restricted near the critical value, has its own small filled Julia set. On the circle of external angles for that smaller set the induced map has degree two. The polynomial $F$ still has degree $2^n$. The two degrees describe what the same return does relative to two different boundaries.

The rest of the system still matters. Other critical values can distort the induced map. Jaswal bounds that distortion using the infimum of the hyperbolic lengths of loops separating the small filled Julia set from those values. In the estimate for the multiplier, a constant times one plus this length takes the place of the full period $n$ [1, Eq. (1.1)]. In the complementary case, a ray landing at a sibling satellite helps confine the parent cycle’s multiplier throughout the selected copy. The multiplier measures how the return acts on a small displacement near the cycle.

At a sufficiently large record denominator $p=q_j$, larger than all preceding denominators, Jaswal obtains one of two bounds [1, Theorems 1.2–1.3]. Either the copy lies in a disk of radius $s_H p^{-1/5}$, or its diameter is at most $C s_H/\lfloor p^{\theta/2}\rfloor$. Here $s_H$ is the conformal radius of the parent component at its center, $s_H\leq 2$, and $C$ and $\theta$ are positive constants.

Unbounded denominators guarantee arbitrarily large records. Both bounds tend to zero along those records. Nesting carries each bound through every later level. A separate result about parameter separation gives local connectivity.

**The accumulated period counts how many iterations enter the return. The enclosing relationship determines which comparison of that return can resolve the point. Jaswal supplies the estimate that makes the resolution possible.**

## 187.4 A continuum of points with the same periods

**Theorem 187.1.** Start from $M$ and prescribe an unbounded sequence of integers $q_j$ at least two. The complete list of component periods is then fixed. A continuum of distinct parameters realizes that list, even after any finite initial sequence of permitted rotations has been specified. Each complete rotation sequence identifies exactly one parameter.

*Proof.* Each successive period divided by its predecessor gives the denominator of the next rotation. The period list therefore recovers every denominator. At every level with $q_j>2$ it still permits at least the two distinct rotations $1/q_j$ and $-1/q_j$.

We first establish that a difference in attachment cannot disappear at a later level. Consider two different satellite copies $A$ and $B$ attached to the same parent component $H$. Their roots are different points on the boundary of $H$.

Two parameter rays landing at the root of $A$ bound an open region called its *wake*. The rays lie outside $M$, so the root is the only point of $M$ on the boundary of the wake. The copy $A$ lies in the closed wake, and the open wake misses the closure of $H$. The copy $B$ meets the closure of $H$ only at its own root [1, Lemma 2.6 and its proof] [2, §9].

The root of $B$ therefore lies outside the closed wake of $A$. To enter the wake, the connected copy $B$ would have to meet one of those rays or the root of $A$. It can meet none of them. The two copies are disjoint. All subsequent choices remain in their respective copies.

After any finite initial record there are infinitely many levels with $q_j>2$. At each of those levels choose either sign of $1/q_j$. At a level with denominator two use $1/2$. Every infinite sequence of signs specifies a nest. Its intersection is nonempty by compactness. Two different sign sequences first disagree at some finite level, where their copies are disjoint. Their intersections therefore share no parameter.

There are as many infinite binary sequences as real numbers. The complex plane itself has only that many points. This proves both bounds before we know whether any one nest shrinks to a point. For uniqueness, take any complete rotation sequence. Two parameters satisfying it would be separated by at most the diameter of each successive copy. Jaswal’s theorem makes those diameters tend to zero, so the two parameters must coincide. $\square$

**The period count can be correct at every scale and still fail to distinguish a continuum of different points. The distinction lost at one attachment survives geometrically through every subsequent return.**

## 187.5 Arbitrary precision and exact identity

Theorem 185.5 gives a direct test of readability. A record fails to identify a distinction if two compatible realizations give the same record and different answers. Theorem 187.1 supplies a continuum of such witnesses for the period record. For the complete rotation record Jaswal’s shrinking theorem rules out even two.

A finite observation introduces a third comparison. I may want to locate the parameter to within a specified distance. I can do this uniformly over all the attachment choices allowed by a fixed sequence of denominators.

**Theorem 187.2.** Fix the unbounded denominator sequence of Theorem 187.1. For every positive tolerance there is a finite depth at which every permitted copy has diameter smaller than that tolerance. Conversely, at any fixed depth, sufficiently close compatible parameters agree on every attachment down to that depth.

*Proof.* Suppose that copies at least as wide as the tolerance occur at arbitrarily great depths. Every parent has finitely many permitted children. At least one child must have such descendants at arbitrarily great depths. Choose that child and repeat. Each chosen copy contains a descendant at least as wide as the tolerance, so the resulting infinite nest never shrinks below the tolerance. This contradicts Jaswal’s theorem.

For the converse, the finitely many copies at a given depth are compact and pairwise disjoint. If there are at least two, their minimum pairwise distance is positive. Two compatible parameters closer than that distance must be in the same copy. For one copy, agreement is automatic. $\square$

The two implications tell us exactly how the geometry and the attachment record correspond. A long enough initial record confines a point to any prescribed precision. A sufficiently precise location recovers any prescribed finite portion of its record.

In mathematical terms the correspondence is a homeomorphism between the product of the finite rotation choices and the set of parameters they identify. Fixing an initial sequence gives a basic neighborhood. These neighborhoods are both open and closed. The product is compact and metrizable. No point is isolated because infinitely many levels still admit alternatives. The resulting set of parameters is a Cantor set.

**I can confine the point to a region narrower than any distance you specify and still leave as many points as I had at the start. The diameter measures the precision of the reading. Counting the remaining points cannot measure it.**

## 187.6 Area before radius

**The enclosing comparison defines what I can count as one before I measure its size.**

Fix the period list and retain all the parameters compatible with it. For each complete attachment history, take the intersection of its successive copies. For the moment use only compactness, connectedness, nesting and separation. Leave the shrinking estimate aside.

Each intersection is nonempty and connected. At any finite depth the permitted copies are finitely many disjoint compact sets. A connected subset of the parameters with this period list must stay in one of them. This holds at every depth. The largest connected set containing a given parameter, its *connected component*, is therefore exactly the intersection selected by its complete history.

That gives me a geometric unit I can count before I know its diameter. **One complete history identifies one connected component of the set with the prescribed periods.** This statement concerns the restricted set of parameters. The same point belongs to the full Mandelbrot set when I remove the restriction.

There is a sharp consequence. If two different points $x$ and $y$ belong to the same intersection, the distance from $x$ takes every value between zero and the distance to $y$. The intersection must then contain at least as many points as a real interval. The plane supplies the matching upper bound.

**A complete history leaves either one point or a continuum of points.** Even a countable upper bound on the number of points in each intersection would suffice to prove shrinking. For nested compact sets a singleton intersection forces the diameters to zero. Otherwise pairs staying a fixed positive distance apart at arbitrarily great depths would have limit points that far apart in the intersection.

Jaswal’s result selects the singleton case. In the full Mandelbrot set the point has arbitrarily small connected neighborhoods. In the set restricted to its period list, its entire connected component is a single point, yet no point is isolated. The parameter has stayed fixed. The enclosing comparison has changed.

Jaswal also notes that $M$ can be locally connected at the selected parameter even when the Julia set for that parameter fails to be locally connected [1, p. 2]. One comparison concerns the organization of parameters. The other concerns the dynamics for a fixed parameter.

## 187.7 The coastline paradox

**In Addendum 84 I had to explain the ruler. Here I have to explain the point at either end of it.**

The relationship between land and water defines the coast. Erosion and sediment transport realize changes in its form. A survey introduces a second boundary. With a long ruler I can step across the mouth of an inlet. With a shorter ruler I can follow the shore into the inlet and back out again. The coast can remain unchanged while its measured length increases. [Addendum 84, §6](addendum-084-paradox-as-boundary-projection.md#coastline-the-boundary-defines-its-ruler) and [Section 167.4](addendum-167-multiplicity-before-geometry.md#the-natural-coastline-and-its-mathematical-representation) distinguish the physical coast from the count a ruler permits.

The Koch curve in [Section 167.3](addendum-167-multiplicity-before-geometry.md#the-geometry-of-an-imposed-recursion) lets me make two measurements under exactly the same rule. Each segment gives way to four connected segments, each a third as long. To measure the polygonal length I include all four. To locate a point on the limiting curve I select one of its four subarcs, then one of the four within that subarc, and continue.

Take the starting segment as my ruler. Its length is $L_0$. Let $D_0$ be the diameter of the completed curve. At depth $n$ the polygon has $4^n$ segments. The selected subarc is a copy of the completed curve scaled by $3^{-n}$. Its diameter is the greatest straight-line distance between two of its points. Hence

$$
L_n=L_0\left(\frac{4}{3}\right)^n\longrightarrow\infty,
\qquad
D_n=D_0\,3^{-n}\longrightarrow 0.
\qquad (187.4)
$$

**The same rule makes the total length grow without bound and the diameter of the selected subarc tend to zero.**

Every complete sequence of nested subarcs singles out one point. Adjacent subarcs share an endpoint, so two sequences can sometimes identify the same point.

If I always take the first subarc, I select one end of my ruler. If I always take the last, I select the other. The segment count, the polygonal length and the diameter of the selected subarc agree at every level. **The two points remain a full ruler length apart.**

The Koch construction specifies the factor of one third in advance. For the satellite copies in Section 187.3, proving that the diameters tend to zero is the central difficulty. Neither mathematical limit establishes infinite length or unlimited physical resolution for a natural coast.

## 187.8 What area before radius predicts

The [December 13 text of Addendum 167](https://github.com/r2dscience/r2d-canon-publication/blob/365931dabdec40d1723beda4c414c61cd1b744b9/addenda/addendum-167-multiplicity-before-geometry.md#L184-L199) grouped four labels into two pairs in two different ways. Both classifications gave exactly the same count at every level. In one, $a$ and $b$ belonged together. In the other, they did not. [Section 167.5](addendum-167-multiplicity-before-geometry.md#what-topology-tells-us-and-what-it-does-not) identified the distinction that further counting would miss.

The same reasoning applies when distinct choices occupy disjoint regions and admit the same later record. **No number of later counts of that kind can recover the omitted choice.** We can test this here by removing a single attachment from an otherwise complete record.

**Corollary 187.3.** Under the hypotheses of Theorem 187.1, retain every period and every relative rotation except the rotation at level $j$. Exactly $\varphi(q_j)$ complete attachment histories remain. They identify exactly $\varphi(q_j)$ connected components of the set with the prescribed periods. By Jaswal’s shrinking theorem, exactly $\varphi(q_j)$ distinct parameters remain compatible with the record.

*Proof.* Successive periods determine $q_j$. Each of the $\varphi(q_j)$ permitted rotations selects a different child of the same parent. The later rotations are relative to their successive parents, so the same prescribed continuation is possible inside every child. Compactness and separation give a distinct nonempty intersection for each history. Section 187.6 identifies each intersection with one connected component. Shrinking gives one parameter per component. $\square$

Omit a rotation with denominator two and the point remains uniquely identifiable. Omit one with denominator five and exactly four points remain, even if I give you every subsequent rotation.

| Unit counted for denominator five | Count |
|:--------------------------------------------------------|------:|
| Distinct period list | 1 |
| Complete attachment history | 4 |
| Connected component for this period list | 4 |
| Individual complex parameter, using shrinking | 4 |

The last three counts agree for different reasons. The four histories follow from the permitted rotations. The four components follow from the way the copies fit together. If even one of those four components contained two points, the parameter count would jump from four to a continuum.

The converse is useful. Fix just one position $j$. If the individual point count equals $\varphi(q_j)$ for *every* choice of the remaining record, then every complete history must select a single point. Any history with two points would violate that count when its turn at $j$ was removed. Proving the exact point count this way would already prove shrinking.

With several omissions I can recover every missing turn whose denominator is two. For finitely many remaining omissions, multiply their totients. Omitting turns with denominators two, five and six leaves $1\times4\times2=8$ histories. Infinitely many omitted turns with denominators greater than two leave a continuum of histories by the two-sign construction of Section 187.4. Under shrinking these are also the parameter counts.

This is the predictive content of area before radius here. Before calculating a single coordinate, I can identify which omission will destroy uniqueness and how many distinct histories will survive. Addendum 167 anticipated the loss of identity under counting. The geometric estimates that identify each surviving whole with a point required a separate proof.

## 187.9 What counts as one unit

**I can hold both the complete record and the geometry fixed and change the count simply by changing the unit.**

Take a vertical segment of height one. Count the segment as a whole and I get one. Divide its height into four equal bands and count each occupied band once. I get four. Divide it into a thousand bands and I get a thousand. Count every point separately and I get a continuum. In every comparison the two endpoints and everything between them remain exactly where they were.

This segment can be the intersection selected by a complete attachment record. To establish what follows from the counting relationships alone, I can give the very same permitted histories two different geometries. These are constructions in a square. The satellite copies of the Mandelbrot set have the additional structure described in Section 187.3.

Start both constructions with the unit square. Inside each parent rectangle, assign one child to each permitted rotation, leaving horizontal gaps between children. Retain the same choices and the same continuations in both constructions. At step $j$ give each child the following fractions of its parent’s dimensions.

| Construction | Fraction of width | Fraction of height | Fraction of area |
|:-------------|:-----------------:|:------------------:|:----------------:|
| First | $1/(2q_j)$ | $1/2$ | $1/(4q_j)$ |
| Second | $1/(4q_j)$ | $1$ | $1/(4q_j)$ |

The gaps fit because each parent has $\varphi(q_j)<q_j$ children. Each child is a smaller, connected, continuous one-to-one image of the original square. The same histories are compatible. The same finite records agree or disagree. Every earlier history admits the same number of continuations to any given depth, so counting each earlier history once preserves every relative count of the surviving classes.

**The two constructions even agree on the ordinary area of every corresponding rectangle at every depth.** Those areas tend to zero. In the first construction both dimensions tend to zero and every complete history identifies one point. In the second the width tends to zero while the height remains one. Every complete history identifies a full vertical segment.

Even requiring the diameter to decrease at every step is insufficient. Keep the first width rule and set the height at depth $n$ to $(1+2^{-n})/2$. Both dimensions decrease strictly. The limiting height is one half.

In R²D, *area before radius* means that the enclosing relationship defines the unit whose extent I measure. The example shows exactly what would go wrong if I tried to infer that extent from a numerical area alone.

## 187.10 What the record can resolve

In the second construction a complete record determines the horizontal coordinate exactly. It leaves the entire vertical interval possible. Finite records can locate the horizontal coordinate to any specified precision. No depth confines the vertical coordinate to less than a full unit.

**Theorem 187.4.** Consider nonempty nested compact sets with finitely many choices at each level, where each finite record determines its set. Let $f$ be a continuous reading of the parameter, with a distance defined between readings. The following conditions are equivalent.

1. Every complete record determines exactly one value of $f$.
2. For every positive tolerance there is a finite depth at which any two parameters in the same permitted set give readings closer than that tolerance. The same depth works for every record.

*Proof.* Suppose a complete record determines one value. The parameters whose readings lie within half the tolerance of that value form an open set containing the entire intersection. By compactness some finite copy lies inside that open set. Otherwise the nested copies would retain a point outside it. All the readings in that copy are closer to one another than the tolerance. The finite branching argument of Theorem 187.2 gives a common depth for all records.

Conversely, two different readings in one complete intersection would remain that far apart in every finite copy. Taking their distance as the tolerance contradicts the second condition. $\square$

A band label changes abruptly at a division. Counting the occupied bands in Section 187.9 needs no continuity. The theorem concerns the additional step from an exact reading to finite precision.

For $f(c)=c$ the theorem gives the geometric shrinking question. There is also a test using individual steps. Suppose genuine choices occur infinitely often, as they do for unbounded denominators. Fix a positive length $\varepsilon$. Whenever a selected child at a genuine split is still at least $\varepsilon$ across, require some point of its parent to lie at least a distance $\delta>0$ from the entire child. The same $\delta$ must work for every such split at this $\varepsilon$.

If this condition holds for every $\varepsilon$, the copies shrink. Otherwise a branch would remain at least $\varepsilon$ across through infinitely many splits. Each split would leave behind a point at least $\delta$ from every later one. A finite cover of the compact root by balls of radius $\delta/2$ rules this out. Conversely, under shrinking only finitely many depths can contain such large children. Separation from a sibling supplies a positive minimum distance over those finitely many choices.

This test states precisely what the nested comparison must accomplish geometrically. Jaswal establishes shrinking for the actual satellite copies through the two estimates in Section 187.3. The Lean proofs verify the implication from those estimates and keep the estimates explicit [6].

**The enclosing comparison defines what counts as one. Geometry establishes when the whole I count as one has shrunk to a point.**

The periods belong to the successive components. They need not be periods of the orbit of zero at the limiting parameter. I can measure a coast at many resolutions and count returns at every level of a satellite nest. The epiphenomenological (EP) projection error is to make the measurements generate the coast or the counts generate the attachment relationships. In each case the enclosing relationship defines what I can count.

**A point has no extent. The relationships required to distinguish it can extend through an infinite hierarchy of enclosing comparisons. Even a point requires an explanation.**

### Sources and canonical connections

1. Manvir Jaswal, *Local connectivity of the Mandelbrot set at satellite parameters with unbounded denominators*, manuscript dated December 21, 2026. Theorems 1.1–1.3, §§2.1 and 2.5, Lemma 2.6 and §22.2. This manuscript supplies the shrinking result used in Theorems 187.1–187.2 and Corollary 187.3.
2. John Milnor, [Periodic Orbits, External Rays and the Mandelbrot Set](https://arxiv.org/abs/math/9905169), *Astérisque* 261 (2000), 277–333, §§8–9. Parameter rays, wakes and satellite components.
3. Josh E. Baker, R²D Addenda [167](addendum-167-multiplicity-before-geometry.md), [171](addendum-171-what-counts-as-one-replacement.md) and [172](addendum-172-what-does-multiplication-preserve.md). The Koch curve, nested classifications, recursive replacement and the units of multiplication.
4. R²D Addenda [185](addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.md), Theorem 185.5, and [186](addendum-186-enclosing-compatibility-before-compositional-design.md), §186.2. Recovery of a distinction from the complete surviving record.
5. R²D Addenda [41, §29](addendum-041-gravitational-area-occurs-before-areal-radius.md#this-is-the-gravitational-form-of-the-coastline-inversion) and [84, §6](addendum-084-paradox-as-boundary-projection.md#coastline-the-boundary-defines-its-ruler). The enclosing boundary and the ruler used to measure it.
6. Josh E. Baker, *R²D Formal Foundations*. [Addendum 187 proofs](https://github.com/r2dscience/r2d-lean/tree/8b8250b98703f8ab19b4cc0bacb8f011a4f00347/Addendum187) and [What counts as one unit?](https://github.com/r2dscience/r2d-lean/tree/bf85790b06a2b7506d98a2cf503be039b3d9a2b7/UnitResolution). The [proof guide](https://github.com/r2dscience/r2d-lean/blob/bf85790b06a2b7506d98a2cf503be039b3d9a2b7/UnitResolution/Report.md) distinguishes unit counts, connected components, individual parameters and the geometric hypotheses. The [verification record](https://github.com/r2dscience/r2d-lean/blob/bf85790b06a2b7506d98a2cf503be039b3d9a2b7/UnitResolution/Verification.txt) covers 130 additional named theorems and 18 examples.
