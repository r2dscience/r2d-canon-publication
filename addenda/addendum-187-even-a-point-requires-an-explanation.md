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

**I can give you every period in an infinite sequence of satellite components of the Mandelbrot set and still leave as many possible points as there are real numbers. If I tell you how each component attaches to its parent, I can distinguish one.**

Both records are infinite. Both are exact. One preserves a count of returns. The other preserves the relationships that give those returns their identity.

Manvir Jaswal’s December 21, 2026 manuscript on local connectivity supplies the geometric result I use here [1]. I begin with the full Mandelbrot set and consider successive satellite copies for which the factors multiplying the periods are unbounded. For a given list of periods I will count the ways of satisfying the entire list. The coastline paradox gives a second way to see why the distinction matters. The same refinement that makes an ideal curve infinitely long can locate a point on it with arbitrary precision.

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

**Five counts the parent returns in one child period. Four counts the distinct attachments to this parent that give that period.**

In R²D the second count requires me to say what counts as the same. If I retain only the period, the four attachments are four ways of realizing **One** period class. I carry that class forward as *one* value, $5n$. If I retain the location of the attachment, the four remain distinct.

This is the distinction between closure and recursive replacement in Addendum 171. A return completes a cycle. Replacement occurs when the enclosing comparison takes a common result in place of the distinctions among its realizations. Selecting a particular child copy refines the comparison.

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

These estimates force the copies to become arbitrarily small at levels where the denominator exceeds every preceding denominator. Unbounded denominators guarantee infinitely many such records. Nesting carries each bound through all later levels. A separate result about parameter separation gives local connectivity.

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

There are three different senses of *one* in this comparison.

One period can represent several attachments. One finite sequence of attachments selects a whole copy of the Mandelbrot set. One complete sequence, under the conditions established by Jaswal, singles out a point.

The first comparison replaces differences by a common reading. The second preserves a particular relationship through a finite number of refinements. The third specifies every relationship along the nest. Confusing these operations would make it appear that repeating the period count with ever greater accuracy should eventually recover the point. Even the exact infinite period record fails.

This is also why I distinguish the four ways of realizing the period in Section 187.2 from the continuum of points in Section 187.4. The four belong to a finite comparison with a specified parent and period. The continuum is the cardinality of a mathematical set. It supplies no physical multiplicity or instrument with infinite resolving power.

Consider one of these points. In the full Mandelbrot set it has arbitrarily small connected neighborhoods. Restrict the comparison to the satellite parameters with its exact period record. Every connected component of that Cantor set is a single point, yet no point is isolated. The point has stayed fixed. The enclosing comparison has changed.

Jaswal notes that $M$ can be locally connected at the selected parameter even when the Julia set for that parameter fails to be locally connected [1, p. 2]. One comparison concerns the organization of parameters. The other concerns the dynamics for a fixed parameter. A property of the enclosing family can be absent from the individual system.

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

**Corollary 187.3.** Under the hypotheses of Theorem 187.1, retain every period and every relative rotation except the rotation at level $j$. Exactly $\varphi(q_j)$ distinct parameters remain compatible with the record.

*Proof.* The periods determine $q_j$. Each of the $\varphi(q_j)$ permitted rotations gives a different child of the same parent. The prescribed later rotations are relative to their successive parents, so the same continuation is possible inside every child. Compactness gives at least one parameter in each nest. Separation keeps the answers distinct. Jaswal’s shrinking theorem gives exactly one parameter per nest. $\square$

Omit a rotation with denominator two and the point remains uniquely identifiable. Omit one with denominator five and exactly four points remain, even if I give you every subsequent rotation. The number of omissions is the same. The number of ways of satisfying the surviving relationships is different.

This is the predictive content of area before radius in this example. Before calculating a single coordinate, I can identify which omission will destroy uniqueness. In the second case I can establish a lower bound of four from the permitted continuations and their separation alone. Jaswal’s geometric estimate turns that lower bound into an exact count. Addendum 167 anticipated the loss of identity under counting. The shrinking and local connectivity of the satellite nests required a separate proof.

The periods belong to the successive components. They need not be periods of the orbit of zero at the limiting parameter. I can measure a coast at many resolutions and count returns at every level of a satellite nest. The epiphenomenological (EP) projection error is to make the measurements generate the coast or the counts generate the attachment relationships. In each case the enclosing relationship defines what I can count.

**A point has no extent. The relationships required to distinguish it can extend through an infinite hierarchy of enclosing comparisons. Even a point requires an explanation.**

### Sources and canonical connections

1. Manvir Jaswal, *Local connectivity of the Mandelbrot set at satellite parameters with unbounded denominators*, manuscript dated December 21, 2026. Theorems 1.1–1.3, §§2.1 and 2.5, Lemma 2.6 and §22.2. This manuscript supplies the shrinking result used in Theorems 187.1–187.2 and Corollary 187.3.
2. John Milnor, [Periodic Orbits, External Rays and the Mandelbrot Set](https://arxiv.org/abs/math/9905169), *Astérisque* 261 (2000), 277–333, §§8–9. Parameter rays, wakes and satellite components.
3. Josh E. Baker, R²D Addenda [167](addendum-167-multiplicity-before-geometry.md), [171](addendum-171-what-counts-as-one-replacement.md) and [172](addendum-172-what-does-multiplication-preserve.md). The Koch curve, nested classifications, recursive replacement and the units of multiplication.
4. R²D Addenda [185](addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.md), Theorem 185.5, and [186](addendum-186-enclosing-compatibility-before-compositional-design.md), §186.2. Recovery of a distinction from the complete surviving record.
5. R²D Addenda [41, §29](addendum-041-gravitational-area-occurs-before-areal-radius.md#this-is-the-gravitational-form-of-the-coastline-inversion) and [84, §6](addendum-084-paradox-as-boundary-projection.md#coastline-the-boundary-defines-its-ruler). The enclosing boundary and the ruler used to measure it.
