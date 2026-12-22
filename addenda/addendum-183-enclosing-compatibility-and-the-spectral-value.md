---
r2d_id: "addendum-183"
title: "R²D Addendum 183 — Enclosing Compatibility and the Spectral Value"
subtitle: "The spectral functional as a projection of enclosing compatibility"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 183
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

**R²D supplies a counting geometry more primitive than the spectral valuation of arithmetic tensor geometry. The general spectral functional is a mathematical projection of enclosing compatibility.**

Before I can assign a value to a table, I have to establish which realizations count together as One, which choices can vary independently and which alternatives remain distinguishable. Those relationships determine what the entries count and how I can compare them.

Addendum 182 established this order for shared indices. Here I extend it to any finite list of nonzero tensors. Given the permitted linear maps, the geometry assigned to shared indices and the spectral assumptions in Appendix A, the enclosing comparisons determine exactly which values can occur together. Every incompatible proposal fails at least one finite comparison.

## 183.1 Four realizations for any seven fixed switches

I count 512 ways to realize the settings of eight switches. I fix any seven switches in any positions and count four ways to complete the setting.

Those counts leave exactly three ways to distribute the 512 realizations among the 256 settings if every setting is permitted. The three tables give two different spectral values at the same eight sites.

A complete record gives the position of each switch, off or on, and carries one mark. I count how many marked records realize each setting. Both enclosures permit all 256 settings.

In the first enclosure I allow a circle or a square on every record. In the second I allow a circle, a square or a triangle when an even number of switches are on. When an odd number are on I allow only the circle. Zero is even.

I leave the eighth switch free and count the permitted records.

| Enclosure | First seven switches | Eighth off | Eighth on | Total |
|:----------|:---------------------|:----------:|:---------:|:-----:|
| First | All off | 2 | 2 | 4 |
| Second | All off | 3 | 1 | 4 |
| First | Exactly one on | 2 | 2 | 4 |
| Second | Exactly one on | 1 | 3 | 4 |

I can leave any switch free. It pairs one even setting with one odd setting. If I leave more switches free, I add more of these pairs. I count 512 realizations in either enclosure.

For each switch I can specify off, specify on or leave it free. Removing the complete settings leaves $3^8-2^8=6{,}305$ partial specifications, including the one that leaves every switch free. Both enclosures give the same count for each of the 6,305.

**The last column preserves the total and erases the distinction between two plus two and three plus one.**

## 183.2 The three possible tables

Let the setting with all eight switches off have $2+c$ realizations. A setting with exactly one switch on must have $2-c$ realizations. The two counts must add to four. Turning a second switch on restores $2+c$. I can reach every setting this way.

With $k$ switches on I therefore have

$$
m(k)=2+c(-1)^k.
\qquad (183.1)
$$

Every setting must have at least one realization. Both $2+c$ and $2-c$ are positive integers. That leaves exactly three tables.

| $c$ | Ways per even setting | Ways per odd setting | Even total | Odd total |
|:---:|:---------------------:|:--------------------:|:----------:|:---------:|
| $-1$ | 1 | 3 | 128 | 384 |
| $0$ | 2 | 2 | 256 | 256 |
| $1$ | 3 | 1 | 384 | 128 |

Each table gives all the required smaller counts. The 128 even settings and the 128 odd settings give a difference of $256c$ when I subtract the odd total from the even total. One comparison of the whole recovers the only distinction those counts leave unresolved.

In Addendum 174, the even and odd rules permitted disjoint sets of complete records. Here every setting is permitted under every rule. **The enclosing distinction can reside entirely in the multiplicity of what is permitted.**

## 183.3 What counts as one

In the second enclosure the setting with all eight switches off admits a circle, a square or a triangle. If the receiving boundary retains only the setting, those three records count together as one occurrence.

**Three is the multiplicity of this One. At the next boundary I count one.**

No individual switch tells me whether the complete setting has one realization or three. Fixing any seven still leaves one completion of each kind.

Counting each permitted setting once erases the difference between one and three. All three tables become the same table of ones.

## 183.4 Three tables give two spectral values

I place one switch at each of eight distinct sites. A tensor here is a table with one coordinate for each switch. The mark contributes to the number in each entry.

A shared index $D_S(d)$ on the sites $S$ has entry one when all sites carry the same one of $d$ labels and zero otherwise. Arithmetic tensor geometry permits a separate linear map at each site. The maps must work for all entries at once. Two tables are equivalent if each can supply the other by these maps.

Write $u=(1,1)$ and $v=(1,-1)$, listing off first. Multiplying the eight selected entries of $v$ gives a minus sign for each switch that is on. Equation (183.1) gives the whole table.

$$
T_c=2u^{\otimes 8}+c\,v^{\otimes 8}.
\qquad (183.2)
$$

At each site I take half the sum and half the difference of the two entries. This sends $u$ to $(1,0)$ and $v$ to $(0,1)$. The operation is reversible. The only entries that can survive are the one in which every site takes the sum and the one in which every site takes the difference. Their coefficients are $2$ and $c$.

At one site I divide the first coordinate by two. If $c$ is nonzero I divide the second by $c$. I now have one shared label when $c=0$ and two when $c=1$ or $-1$. The signs belong to the comparison. Every original count is positive.

Arithmetic tensor geometry assigns a shared index the value $H(D_S(d))=\Delta(S)\log_2 d$. Here $\Delta(S)$ is half the perimeter of the convex hull of the sites, or the length of the segment they span for collinear sites. A single site has extent zero. The value cannot increase under an allowed map. Equivalence therefore gives

$$
H(T_0)=0,\qquad H(T_{-1})=H(T_1)=\Delta(S).
\qquad (183.3)
$$

For sites spanning a line segment of length one, the values are zero and one. The table of twos has value zero because it is a single product, even though it counts 512 realizations. The other two tables favor opposite settings. Interchanging off and on at one site converts either table into the other.

**The smaller counts miss the imbalance. The spectral value distinguishes balance from imbalance. The signed count also distinguishes which settings have the greater multiplicity.**

No individual switch reads the shared label in this calculation. The linear maps reveal it by comparing entries across the table. Counting each setting once gives a single product of ones, with spectral value zero in all three cases.

In Addendum 182 this change of unit increased the equivalent shared index from six labels to nineteen. Here it reduces two labels to one. The direction of the change depends on which realizations the enclosing comparison counts together.

## 183.5 One reading must serve every comparison

The general result applies even when a tensor has no equivalent shared index.

Write $P\to Q$ when one linear map at each site, applied to $P$, gives $Q$. A spectral functional assigns a number to each table in a way that respects all such comparisons. I use two ways of combining tables.

**Independent choices.** If the enclosure permits every realization of one table to occur with every realization of the other, I retain both coordinates at each site. The two entries multiply. I write $P\otimes Q$.

**Distinguishable alternatives.** I mark the choice of alternative at every site. A record in which the marks disagree is excluded. I write $P\oplus Q$. Two copies with different marks give two alternatives even when their entries are identical.

I allow complex entries and linear maps. Take a finite set of sites $U$ with $\delta=\Delta(U)>0$. At this scale write $F_U(T)=2^{H(T)/\delta}$ for a nonzero table. Independent choices multiply these numbers. Marked alternatives add them. A binary label shared on a nonempty subset $I$ has a prescribed reading.

$$
F_U(P\otimes Q)=F_U(P)F_U(Q),\qquad F_U(P\oplus Q)=F_U(P)+F_U(Q).
\qquad (183.4)
$$

$$
F_U(D_I(2))=2^{\Delta(I)/\delta}.
\qquad (183.5)
$$

At an unused site there is just one choice. Adding unused sites leaves $H$ unchanged. The scale $\delta$ and therefore $F_U$ can change. A consistent system respects this relationship in every finite enlargement.

## 183.6 The spectral functional as a projection

Propose values for any finite list of nonzero tensors at specified sites. I include every binary shared index on the sites available for comparison. From these tensors and indices I form products and marked alternatives, with a single trivial choice as the unit. I insert each proposed value $h$ as $2^{h/\delta}$. I can now evaluate each expression both as a tensor and as a number.

**Theorem 1.** Under the spectral assumptions in Appendix A, the proposed values occur together in one consistent planar system if and only if every permitted comparison in every finite enlargement satisfies

$$
P\to Q\quad\Longrightarrow\quad F_U(P)\geq F_U(Q).
\qquad (183.6)
$$

For example, take the six shared directions of Addendum 182 at two sites one unit apart. Give that table a proposed value of $5/2$. Two independent copies can supply 36 shared labels. Keeping 33 of them gives a permitted comparison. The proposal gives the two copies $2^{5/2}\times 2^{5/2}=32$. This one comparison excludes the proposal.

One finite comparison suffices to exclude any incompatible list. Passing a finite selection of tests gives no general guarantee of acceptance.

The word **together** matters. A comparison can involve several proposed values. Theorem 1 recovers the full set of consistent assignments, even when more than one assignment is possible.

## 183.7 The greatest and least compatible values

I can use shared indices as standards of comparison even for a tensor that has no equivalent shared index.

At two sites one unit apart, suppose I can supply two independent copies of a table $T$ and a shared index of size three from 108 shared labels. The output includes the three labels independently of the two copies. I subtract their value before dividing by two.

$$
H(T)\leq\frac{\log_2 108-\log_2 3}{2}=\log_2 6.
\qquad (183.7)
$$

If I can also perform the reverse comparison, the same calculation gives the lower bound. Both comparisons hold for the six directions of Addendum 182 because $108=6\times6\times3$.

For the general case let $B$ be a product of independent shared indices. Let $A$ consist of alternatives $Y_j$, each a product of shared indices, with the alternative marked at every site of $U$. The values of these references are known.

$$
w(B)=\sum_i\Delta(I_i)\log_2 d_i,\qquad
W_U(A)=\delta\log_2\left(\sum_j 2^{w(Y_j)/\delta}\right).
\qquad (183.8)
$$

Here $I_i$ is the set of sites sharing index $i$ of size $d_i$. An empty product supplies just one choice.

**Theorem 2.** For any nonzero $T$ at a fixed placement, the greatest and least values among consistent systems are

$$
\max_H H(T)=\inf_{A\to T^{\otimes n}\otimes B}\,
\frac{W_U(A)-w(B)}{n},
\qquad (183.9)
$$

$$
\min_H H(T)=\sup_{T^{\otimes n}\otimes A\to B}
\frac{w(B)-W_U(A)}{n}.
\qquad (183.10)
$$

I allow every positive integer $n$, all references of the indicated kinds and every finite enlargement of positive extent. In (183.9) I subtract the value of the independent output $B$. In (183.10) I subtract the value of the additional input $A$. The first expression measures the net cost per copy of supplying $T$. The second measures the net value per copy recoverable from it.

Every comparison gives a bound. Appendix B shows that comparisons with these references alone approach both extremes as closely as desired.

Each extreme is attained, possibly by different systems. **The spectral value of a given tensor is unique exactly when its cost and recovery agree in this limit.**

## 183.8 What the counting geometry determines

With all eight switches off, the smaller counts leave three possible multiplicities. A positive spectral value rules out two realizations. It still leaves one or three. The signed count distinguishes them.

Adding the counts for a free switch removes the imbalance. Interchanging off and on at one site reverses the imbalance and preserves the spectral value. In each case I can identify the operation that makes a distinction unreadable.

In R²D, enclosing compatibility defines which realizations count together as One. Recursive replacement carries that One as one occurrence into a further comparison. The linear maps of arithmetic tensor geometry act on the table after I have specified what its entries count.

**The enclosing relationships determine which numerical valuations are possible. Each spectral functional is one projection of those relationships.** A projection can preserve a distinction of the whole while losing another. The eight switches show exactly how much the spectral value preserves.

Theorem 1 determines the possible joint readings. Equation (183.9) identifies the pointwise supremum $\mathcal{P}_2(T)$ in Theorem 1.1 of *Arithmetic tensor geometry* with the least net cost per copy. Taking a supremum for each tensor separately leaves the joint comparison to be made.

This is the priority I claim for R²D. The counting geometry comes before the spectral valuation. Arithmetic tensor geometry supplies the permitted local linear maps and the planar measure. Recursive replacement alone does not select them.

## 183.9 Verification and sources

The [Lean companion to Addendum 183](https://github.com/r2dscience/r2d-lean/tree/b6661a5960643a1273def845899b61da5f7afc33/SpectralCompatibility) verifies the switch example, the integer balances and both general theorems under their stated hypotheses. The [three-table proof](https://github.com/r2dscience/r2d-lean/blob/b6661a5960643a1273def845899b61da5f7afc33/SpectralCompatibility/R2DSpectral/ParityConverse.lean#L209) covers all 6,305 partial specifications at once. Its classification extends to any positive number of switches. For two-site diagonal tensors the project proves strict comparison over any field.

The complex tensor spectrum, strict spectral comparison, planar calibration, restriction to subsets and field extension are inputs. The separate approximation bound in arithmetic tensor geometry lies outside this proof.

1. Josh E. Baker and Julie A. Ellsworth, [R²D, Part I](../canon/part-i.md), and [Addendum 171](addendum-171-what-counts-as-one-replacement.md). The identity carried across a replacement.
2. [Addendum 174](addendum-174-what-makes-a-distinction-readable.md#the-129th-possibility) and [Addendum 175](addendum-175-can-a-count-have-a-height.md). The eight-entry comparison and a common composition.
3. [Addendum 182](addendum-182-counting-before-the-shared-index.md). Shared indices and the two counts of one permission.
4. OpenAI, [*Arithmetic tensor geometry*, Theorem 1.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L269) and [spectral comparison and scalar extension](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L590-L658).
5. OpenAI, [*Euclidean geometry in the asymptotic spectrum of tensors*, Section 2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex). Restriction and normalization.
6. Avi Wigderson and Jeroen Zuiddam, [*Asymptotic Spectra*, Theorem 4.16](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_2025.pdf#page=53). Extension of spectral points.
7. Josh E. Baker, R²D Formal Foundations. [Proof guide](https://github.com/r2dscience/r2d-lean/blob/b6661a5960643a1273def845899b61da5f7afc33/SpectralCompatibility/Guide.md), [theorem index](https://github.com/r2dscience/r2d-lean/blob/b6661a5960643a1273def845899b61da5f7afc33/SpectralCompatibility/Index.md) and [verification record](https://github.com/r2dscience/r2d-lean/blob/b6661a5960643a1273def845899b61da5f7afc33/SpectralCompatibility/Verification.txt).

## Appendix A. A finite witness against a proposed reading

Fix $U$. Before prescribing the binary readings, assume a compact Hausdorff space of ordinary spectral functionals, continuous positive evaluations on nonzero tensors and monotonicity under permitted comparisons.

I also use **strict spectral comparison**. If every such functional gives $P$ a strictly greater value than $Q$, with $Q$ nonzero, there is a fixed positive integer $k$ such that for every positive integer $n$,

$$
\bigoplus_{j=1}^{k} P^{\otimes n}\to Q^{\otimes n}.
\qquad (183.11)
$$

The key is that $k$ stays fixed as $n$ grows.

The joint readings of the tensors and binary indices form a compact set $K$. Let $v$ list the proposal and the required binary readings. If $v$ lies outside $K$, some closed ball with rational center $a$ and rational radius $r$ contains $v$ in its interior and misses $K$. The polynomial

$$
p(z)=\sum_i(z_i-a_i)^2-r^2
\qquad (183.12)
$$

is positive on $K$ and negative at $v$. Clear denominators and separate the positive and negative terms. Adding one to both parts gives two positive expressions $P$ and $Q$ built from products and marked alternatives. Every ordinary functional ranks $P$ above $Q$. The proposal reverses that order.

Equation (183.11) now gives an actual comparison. Eventually $Q(v)^n>kP(v)^n$. The proposed reading fails a finite test. Conversely, any actual spectral functional passes every test by monotonicity.

Assume continuous, consistent restriction to subsets of positive extent, preserving $H$ after rescaling. Any finite list of agreement conditions fits in one enlargement. Restricting a calibrated reading there satisfies the list. These conditions are closed in the product of the compact spaces. Compactness gives a system satisfying all of them.

### Integer multiplicities

For rational maps between integer tables, clearing denominators at every site gives integer matrices $L_i$ and one positive integer $m$ such that

$$
\left(\bigotimes_{i\in U}L_i\right)P=mQ.
\qquad (183.13)
$$

One set of matrices and one multiplier must work for all entries. Dividing one matrix by $m$ restores the rational map. Moving negative terms to the other side of each equality gives balances of nonnegative counts.

Field extension preserves the possible joint readings of rational tables. This separate result concerns the readings. Individual maps may depend on the field.

## Appendix B. Why the two bounds are sharp

Fix $U$. Write $z_i$ for the base-two logarithms of the ordinary readings of the binary indices and $a_i$ for their prescribed logarithms. Calibration requires every $z_i=a_i$ at once. Assume a nonempty finite family of references and a nonempty calibrated space at each stage.

For the upper bound put $f=\log_2 F_U(T)$. For the lower bound put $f=-\log_2 F_U(T)$. In either case choose $r$ strictly above the maximum of $f$ on the calibrated space.

By continuity $f<r$ near that space. On the remaining compact set at least one reference differs from its prescribed value by a uniformly positive amount. Since $f$ is bounded, one positive integer $L$ suffices so that at every point some $i$ satisfies

$$
f<r+L|z_i-a_i|.
\qquad (183.14)
$$

Take both signs $s=1,-1$ for each reference. For a positive integer $n$ the corresponding alternative has logarithmic reading

$$
b_{i,s}(z)=\left\lceil nr-nLs a_i\right\rceil+nLs z_i.
\qquad (183.15)
$$

At every point at least one alternative exceeds $nf$. At calibration every alternative is below $nr+1$. Exponentiating the integer constant gives a power of two. The other term gives a power of a shared binary index. A common product on the opposite side clears all negative exponents. Positive powers of two are furnished by binary labels shared at all sites.

With $p$ references there are $2p$ alternatives. Marking them costs at most $\log_2(2p)$ above the largest logarithmic reading. Rounding and marking together therefore cost at most $(1+\log_2(2p))/n$ per copy in these units.

Write the resulting ratio as $F_U(A)/F_U(B)$. For the upper bound the strict inequality compares $A$ with $T^{\otimes n}\otimes B$. For the lower bound it compares $T^{\otimes n}\otimes A$ with $B$. In both cases the first expression has the larger reading at every ordinary spectral point.

Strict comparison converts the inequality into an allowed map. Taking further powers makes the fixed cost of the $k$ alternatives in (183.11) arbitrarily small per copy. Let $r$ approach the calibrated maximum and multiply by $\delta$ to restore the geometric scale. The two signs of $f$ give the two directions in (183.9) and (183.10).

Enlarging the set of sites can only narrow the possible readings of the original tensor. The compactness argument in Appendix A identifies their intersection with the readings that extend to the whole plane. This gives the two stated extrema.
