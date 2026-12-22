---
r2d_id: "addendum-182"
title: "R²D Addendum 182 — Counting Before the Shared Index"
subtitle: "Enclosing Compatibility and Arithmetic Tensor Geometry"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 182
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

I can change the geometry of a count without changing a single permitted arrangement.

I count how many ways an arrangement can be completed. Then I give every arrangement that can be completed a count of one. In the example below, the first count gives a tensor equivalent to a shared index with six values. The second gives a tensor equivalent to a shared index with nineteen values.

**The difference begins with what I count as one.**

## 182.1 A direction without an individual identity

Four switches are numbered 1 through 4. At a marked stage of a return, two switches are on. I write 12 when switches 1 and 2 are on. The reverse return has switches 3 and 4 on at that stage. I write 34.

The six marks make three pairs of opposites.

| First orientation | Reverse orientation |
|:-----------------:|:-------------------:|
| 12 | 34 |
| 13 | 24 |
| 14 | 23 |

As in Addendum 131, a reference stage distinguishes the two orientations of a complete return. Starting at the reference, one return visits 12 and then 34 before returning to the reference. The other visits 34 and then 12. I count the first mark of each return. Counting both marks together would give each switch the same count.

One enclosing occurrence requires three returns. Each switch must be on at least once and off at least once at the three marked stages. There are six appearances of switches in the on position. Two switches must therefore appear twice and the other two once. The enclosing occurrence is distinguished by the pair that appears twice.

Here are three realizations of the occurrence I call 12.

| First return | Second return | Third return | Totals at switches 1, 2, 3, 4 |
|:------------:|:-------------:|:------------:|:-----------------------------:|
| 12 | 12 | 34 | 2, 2, 1, 1 |
| 13 | 24 | 12 | 2, 2, 1, 1 |
| 14 | 12 | 23 | 2, 2, 1, 1 |

In every row there is one more 12 than 34. The other two pairs balance separately. In the first row I can pair either 12 with 34. The enclosing occurrence gives neither 12 a privileged identity.

There are three orders of the first row and six each of the other two. In those fifteen realizations, any of the six marks can occupy any of the three places.

**Fifteen is the multiplicity of this One. Three is the number of subordinate returns in each realization. At the receiving boundary I count one occurrence.**

Completing another cycle is recurrence. Counting all the compatible realizations as ways of being the same One at the receiving boundary is recursive replacement.

## 182.2 What the next occurrence requires

I now supply the occurrence marked 12 with the rest of a return at its new boundary. I apply the same rule to three peer returns at that boundary. Each switch must appear both on and off.

Suppose two of the peers are 34 and 34. The remaining peer has to turn on both 1 and 2 and leave both 3 and 4 off. Only 12 qualifies. Every one of its fifteen realizations qualifies.

Two peers marked 12 and 34 admit all six directions. Two marked 13 and 14 admit 23 and 24. Switch 1 has to be off, switch 2 has to be on, and either 3 or 4 can be on.

| Two peers | Directions they admit |
|:---------:|:----------------------|
| 34, 34 | 12 |
| 13, 14 | 23 or 24 |
| 12, 34 | All six |

For each direction there is a pair of peers that admits that direction alone. Merging any two directions would give a wrong answer for at least one comparison. Keeping the six directions gives the correct answer for every comparison.

If I require only that some continuation be possible, the same two opposite peers work in every case. This is the distinction developed in Addendum 178 between keeping one continuation possible and preserving every permission.

## 182.3 The arithmetic of the surviving direction

Write $x_i$ for the number of times switch $i$ is on in a list of $r$ first marks. Let $D_{ij}$ be the number of marks $ij$ minus the number of their reverses.

A mark $ij$ contributes two to $x_i+x_j$. Its reverse contributes zero. Every other mark contributes one. Subtracting one for each return gives

$$
D_{ij}=x_i+x_j-r.
\qquad (182.1)
$$

The enclosing requirement specifies only the four totals. It fixes every directional imbalance. Any additive reading that changes sign under reversal is a weighted sum of the three differences.

The same count explains a factor of one-half. Every return contributes to two switch totals. Consequently $2r=\sum_i x_i$. Reversing each return gives

$$
x'_i=r-x_i=\frac{1}{2}\sum_j x_j-x_i.
\qquad (182.2)
$$

The signed comparison $R_4=J/2-I$, with $J$ the matrix of ones, is the arithmetic expression of reversing the six marks in pairs. Every reversed count is a nonnegative integer.

At six switches with three on, the triples $(123,145,456)$ and $(124,135,456)$ have the same totals $(2,1,1,2,2,1)$. In the first triple 123 and 456 balance. In the second, 456 has no reverse. The totals have lost a directional distinction. Which comparisons survive depends on the permitted family of returns.

At four switches the construction iterates. Give each new occurrence its own complete return and specify how successive groups of three count together. When all compatible subgroups can be combined independently once their directions are fixed, the multiplicity for a specified direction at depth $h$ is

$$
F_0=1,\qquad F_{h+1}=15F_h^3,\qquad F_h=15^{(3^h-1)/2}.
\qquad (182.3)
$$

At depth two there are 50,625 realizations. Counting all nine marks together and requiring only the same net direction gives 195,426. Three 12s in the first group, followed by two groups of $(12,34,34)$, give the required net excess of one 12. The first group fails the intermediate requirement. The two multiplicities belong to different enclosures.

## 182.4 Several comparisons of the same occurrence

I give each of several sites a pair of peers. The two peers at a site are read together. Each site tests the **same** enclosing occurrence. Once its direction is fixed, I permit every combination of local pairs that admits it.

At one site I have 13 and 14. They admit 23 and 24. At a second site I have 13 and 12. They admit 24 and 34. The only direction admitted at both sites is 24.

I can replace the second pair with 12 and 34. Now both 23 and 24 qualify. I can also replace it with 34 and 34. Now neither qualifies.

| First site | Second site | Common directions | How many | Any at all |
|:----------:|:-----------:|:------------------|:--------:|:----------:|
| 13, 14 | 13, 12 | 24 | 1 | 1 |
| 13, 14 | 12, 34 | 23, 24 | 2 | 1 |
| 13, 14 | 34, 34 | None | 0 | 0 |

The last two columns agree about every permissible arrangement. They disagree about the identity of the unit being counted.

For a pair $u$ let $S(u)$ be the set of directions it admits. At $m$ sites define

$$
X=\bigcap_{i=1}^{m} S(u_i),\qquad M=|X|,\qquad E=\mathbf{1}_{X\ne\varnothing}.
\qquad (182.4)
$$

The entry of $M$ counts compatible directions. The entry of $E$ counts the completed permission once. In the first comparison I could also count the fifteen subordinate realizations of each common direction. That would give $15M$. There is only one occurrence under comparison across the sites.

## 182.5 The shared index of arithmetic tensor geometry

A tensor here is a table with one coordinate for each site. A shared index with $d$ values has entry one when every site gives the same label and zero otherwise. Write $D_I(d)$ for that table on the set of sites $I$.

Arithmetic tensor geometry permits a separate linear map at each site. I call two tensors equivalent when each can be obtained from the other by such maps. The maps need only give the stated results on the tensors being compared.

For each direction $B$ put $C(u,B)=1$ if $u$ admits $B$ and zero otherwise. Counting one common choice across the entire comparison gives

$$
M(u_1,\ldots,u_m)=\sum_B\prod_{i=1}^m C(u_i,B).
\qquad (182.5)
$$

This is exactly the result of applying the table $C$ at each site of $D_I(6)$.

In the other direction keep just the six local pairs consisting of the same mark twice. Name each by the unique direction it admits. A direction qualifies at all sites precisely when these names agree. The restricted entries reproduce $D_I(6)$.

**The multiplicity tensor and a six-valued shared index are equivalent in both directions.** Both constructions use only zeros and ones.

Independent repetitions give words in six directions. Selecting the same $d$ distinct words at each site from a sufficiently long list of words gives any specified finite index size $d$. Independent comparisons can be assigned to different sets of sites. Where two sets overlap, retain both local coordinates. This constructs finite products of the shared indices studied in arithmetic tensor geometry.

The construction specifies which occurrence is compared across the sites. The six distinctions it requires follow from the peer tests in Section 182.2.

## 182.6 The same permissions give nineteen

I now replace the number of qualifying directions by one whenever any direction qualifies. There are still six directions and 36 ordered pairs of peers.

The 36 pairs define nineteen different sets of permissions.

| Relationship of the peers | Ordered pairs | Different sets of directions |
|:--------------------------|:-------------:|:----------------------------:|
| The same mark twice | 6 | 6 singletons |
| One switch in common | 24 | 12 two-element sets |
| Opposite marks | 6 | 1 complete set |

When the peers share a switch, there are four choices for the switch missing from both and three remaining choices for the switch common to both. These twelve choices give the twelve distinct sets of two directions.

For any number of sites, the intersection $X$ is empty or is one of the nineteen sets. Write $N_j(X)$ for the number of those sets of size $j$ contained in $X$. Then

$$
E=N_1(X)-N_2(X)+7N_6(X).
\qquad (182.6)
$$

| Common directions | $N_1$ | $N_2$ | $N_6$ | Result |
|:------------------|:-----:|:-----:|:-----:|:------:|
| None | 0 | 0 | 0 | 0 |
| One | 1 | 0 | 0 | 1 |
| Two | 2 | 1 | 0 | 1 |
| All six | 6 | 12 | 1 | 1 |

The coefficient seven follows directly from $6-12+7=1$.

To obtain the tensor comparison, keep one peer pair for each of the nineteen sets. Copying the corresponding coordinates restores repetitions. Put the sets in order of increasing size and define

$$
Z(S,A)=\mathbf{1}_{A\subseteq S}.
\qquad (182.7)
$$

This triangular matrix has ones on the diagonal and is invertible. A set $A$ belongs to the count in (182.6) precisely when every site admits all its members. Its contribution thus factors across sites. Applying $Z$ at each site to a diagonal tensor with six coefficients $1$, twelve coefficients $-1$ and one coefficient $7$ gives $E$ on the nineteen local types.

Apply the inverse matrix at each site. Rescale the entries at one site by the reciprocals of the corresponding coefficients. This gives $D_I(19)$. Reversing the operations gives $E$. These are exact linear maps over the rational or complex numbers.

Nineteen measures the diagonal size in this comparison. No new direction has appeared. No realization has negative multiplicity. The minus signs enter when I express the count of one permission in terms of the alternatives it admits.

## 182.7 The geometry of the two counts

In *Arithmetic tensor geometry*, the planar spectral value of a shared index is

$$
H(D_I(d))=\Delta(I)\log_2 d,
\qquad (182.8)
$$

where $\Delta(I)$ is half the perimeter of the convex hull of the sites. For two sites it is their distance. The value cannot increase under separate linear maps at the sites. Two-way equivalence therefore gives equality.

At a fixed placement our two counts give

$$
H(M)=\Delta(I)\log_2 6,\qquad H(E)=\Delta(I)\log_2 19.
\qquad (182.9)
$$

| Count | Two sites one unit apart | Equilateral triangle of side one |
|:------|:------------------------:|:--------------------------------:|
| How many directions qualify | 2.585 | 3.877 |
| Whether any direction qualifies | 4.248 | 6.372 |

The second count discards the distinction between one and several qualifying directions. Its geometric value increases. This proves that the change from $M$ to $E$ cannot be performed by a product of local linear maps on $M$ at these placements. Changing what counts as one is an operation on the enclosing comparison.

There is a further distinction. Divide the sites into any two nonempty groups. Let every site on one side supply opposite marks. This choice accepts every compatible setting on the other side. A label that either side can read independently on every permitted record must therefore be constant. The six directions become separately readable on the restricted family in Section 182.5. The nineteen-value comparison additionally uses signed linear operations.

## 182.8 Area before radius

In Addendum 175, counting the two sides of a comparison independently allowed different proportions of two alternatives in the same list. A single enclosing count restores the common composition. Here the same requirement appears in (182.5). One direction must serve every site that compares that occurrence.

The four switches supply a finite construction of the relationship between R²D and arithmetic tensor geometry. **R²D supplies a more primitive counting geometry for the shared indices in this construction.** Enclosing compatibility defines which realizations count together. Recursive replacement defines the unit carried into the next comparison. Arithmetic tensor geometry gives a geometric value to the resulting tensor at a specified placement.

The choice to compare one occurrence at several sites, the grouping of each pair of peers at one site, and the independence of their permissible choices once a direction is fixed are stated features of the model. The metric and the planar spectral theorem come from arithmetic tensor geometry. No further physical postulate or unique foundation for that theorem follows from this construction.

## 182.9 Verification and sources

The [Lean companion to Addendum 182](https://github.com/r2dscience/r2d-lean/tree/main/ArithmeticTensorGeometry) gives the exact finite counting results and the local maps. It treats an arbitrary finite list of sites. For the inverse nineteen-value comparison it clears the denominator seven. The script checks every entry of both tables at two and three sites. The analytic and spectral results used for the geometric valuation are separate from the Lean development.

1. Josh E. Baker and Julie A. Ellsworth, [R²D, Part I](../canon/part-i.md). Occurrence, closure and recursive replacement.
2. [Addendum 120](addendum-120-boundary-owned-identity-and-the-algebra-of-recursive-replacement.md), Sections 120.3–5, and [Addendum 135](addendum-135-the-admissible-structures-of-symmetric-recurrence.md), Section 135.11. Permitted comparisons and the distinctions that survive replacement.
3. [Addendum 131](addendum-131-symmetric-background-before-turbine-recurrence.md), Sections 131.3–4, and [Addendum 171](addendum-171-what-counts-as-one-replacement.md). Oriented returns and the identity of a replacement.
4. [Addendum 175](addendum-175-can-a-count-have-a-height.md), Appendix D, and [Addendum 178](addendum-178-information-and-recursive-replacement.md), Appendix A. Joint counting and permissible continuations.
5. OpenAI, [*Arithmetic tensor geometry*](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026), December 2026 edition, [Theorem 1.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L219-L239). Shared indices, local restrictions and the planar spectral value.
