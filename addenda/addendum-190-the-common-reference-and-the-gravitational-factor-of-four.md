---
r2d_id: "addendum-190"
title: "R²D Addendum 190 — The Common Reference and the Gravitational Factor of Four"
subtitle: "What the count of compatible pairs determines"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 190
text_status: "authoritative"
review_status: "author_approved"
publication_status: "published"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-23"
revision_date: "2026-12-23"
canon_revision: "2026-09-25"
approval_date: "2026-12-23"
promotion_basis: "explicit_author_authorization_2026-12-23"
---

**Josh E. Baker** · December 23, 2026  
**Status** Author-approved for canon publication

**I can reverse a return without changing what counts as One. Can I still tell which way the return was made by changing the reference?**

In [Addendum 189](addendum-189-entropy-as-squared-length.md) I required a collection of independent returns to preserve the sum of their separate contributions when I retained only their imbalance. That requirement selected a square. Here I obtain a square by counting which positions of a return can meet which settings of a reference.

## 190.1 What counts as the same One?

In [Addendum 182](addendum-182-counting-before-the-shared-index.md) I turned on two of four switches at each of three returns. Every switch had to be on at least once and off at least once. Exactly two switches appeared twice. They identified the enclosing occurrence.

| First return | Second return | Third return | Occurrence |
|:---:|:---:|:---:|:---:|
| 12 | 13 | 24 | 12 |
| 34 | 24 | 13 | 34 |

I reverse each return by interchanging on and off. I leave the order of the returns alone.

At the next boundary, two peers marked 34 and 34 admit the first occurrence and exclude the second. In the comparison of Section 189.3 I combined each direction with its reverse. Under that reading the fifteen realizations of 12 and the fifteen of 34 constitute *One*. Within this class of thirty I have left one bit of direction unresolved.

The thirty realizations are the same in both readings. I have changed the comparison they have to satisfy.

**A distinction can disappear from one reading and reappear in the response to a common change.**

**Lemma.** Let $q(x)$ identify the One to which realization $x$ belongs. Let $R(x,t)$ be its real-valued response to a change $t$ available to every realization under comparison. I can assign the response to One, writing $R(x,t)=F(q(x),t)$, exactly when

$$
q(x)=q(y)\quad\Longrightarrow\quad R(x,t)=R(y,t)\quad\text{for every }t.
$$

**Proof.** Equal arguments give equal values of $F$. Conversely choose any realization of each One and use its response to define $F$. The equality makes the choice immaterial. $\square$

A contribution that stays fixed inside each realization cancels when I take a difference. Two realizations can therefore have the same response while retaining different internal contributions.

## 190.2 One double and four singles

Give 12 the mark $+1$, give 34 the mark $-1$ and give the other four returns the mark zero. Compare each mark with the mean of its two peers. In the first row of Section 190.1 the three marks are $(1,0,0)$. Their three differences are

$$
x_i=m_i-\frac{m_j+m_k}{2},\qquad
X=\left(1,-\frac12,-\frac12\right).
\qquad (190.1)
$$

The second row gives $-X$. Both sums vanish. Give a mark $t$ a score $h(t)$, with $h(-t)=h(t)$, $h(0)=0$ and $h(1)>0$. Every such score gives the two rows the same initial mean.

Use the three magnitudes in (190.1) for the settings of a reference $B=(1,\tfrac12,\tfrac12)$. Hold their orientation fixed. Pair each position of the return with each position of the reference once. Add the two marks in each pair. Read the mean score of all nine sums.

$$
J_\pm=\frac19\sum_{u=1}^3\sum_{v=1}^3 h(\pm x_u+B_v).
$$

| Magnitude of the sum | $0$ | $1/2$ | $1$ | $3/2$ | $2$ |
|:---|---:|---:|---:|---:|---:|
| From $X$ | 4 | 2 | 0 | 2 | 1 |
| From $-X$ | 1 | 2 | 4 | 2 | 0 |
| First count minus second | 3 | 0 | $-4$ | 0 | 1 |

For example, the two entries $-1/2$ in $X$ can each meet either of the two entries $1/2$ in the reference. That gives four zeros. Reversing the return gives four ones in precisely those places.

**Theorem 190.1.** For the nine equally counted pairs,

$$
\boxed{9(J_+-J_-)=h(2)-4h(1).}
\qquad (190.2)
$$

The two initial means agree. The changes in the means therefore agree exactly when the double mark counts four times as much as the single mark.

**Proof.** The half marks and the three-half marks occur equally often in the two rows. The three additional zeros contribute nothing. One double mark remains in the first row and four single marks remain in the second. $\square$

The complete table tells me which direction I was given. Even the presence of a double mark settles the question. I have required only that the **mean score** leave the direction unresolved. That requirement has content precisely because the arrangements inside the mean differ.

## 190.3 Which positions can meet?

The equal counts in Section 190.2 came from a particular permission. I allowed each position on one side to meet each position on the other side once. [Addendum 172](addendum-172-what-does-multiplication-preserve.md) gives an example in which only three of nine candidate pairings are permitted.

Let $M_{uv}$ count the complete realizations in which position $u$ of the return meets position $v$ of the reference. Count each realization once. Suppose each row and each column has the same positive total $r$. The enclosure admits $3r$ records. Hold these counts fixed when I reverse the return.

Place the exceptional mark of magnitude one in row $i$ and the unit reference setting in column $j$. Write $m=M_{ij}$. I can now count the entire comparison from a single entry.

| Magnitudes that meet | Records | Score from $X$ | Score from $-X$ |
|:---|---:|---:|---:|
| $1$ and $1$ | $m$ | $h(2)$ | $0$ |
| $1$ and $1/2$ | $r-m$ | $h(3/2)$ | $h(1/2)$ |
| $1/2$ and $1$ | $r-m$ | $h(1/2)$ | $h(3/2)$ |
| $1/2$ and $1/2$ | $r+m$ | $0$ | $h(1)$ |

Subtracting the row total and the column total from $3r$ removes their intersection twice. Restoring its $m$ records leaves $3r-r-r+m=r+m$ in the last row of the table.

**Theorem 190.2.** Write $D_{ij}=J_+(i,j)-J_-(i,j)$ for the difference of the two means at this placement. Then

$$
3rD_{ij}=m h(2)-(r+m)h(1).
\qquad (190.3)
$$

If the two means agree, the unit marks must meet and

$$
\boxed{\frac{h(2)}{h(1)}=1+\frac{r}{m}.}
\qquad (190.4)
$$

**Proof.** The middle rows cancel. If $m=0$, the difference of the totals is $-rh(1)<0$. Otherwise division of (190.3) at $D_{ij}=0$ gives (190.4). $\square$

For equal means, four therefore has an exact counting condition. Of the records in the exceptional row, **one in three must meet the unit setting of the reference**. I can establish that condition at one position while knowing very little about the other eight entries.

## 190.4 Moving the reference

Keep the exceptional mark in row $i$. Move the unit reference setting through the three columns. The number of records in every cell stays fixed. Relabeling both sides together would preserve every original pairing. Here I change which marks meet.

I can pool the three comparisons, giving each placement the same weight. I can also keep a separate reading for each placement. These experiments answer different questions.

**Theorem 190.3.** Under the hypotheses of Theorem 190.2, let $\overline D_i$ be the mean of the three differences. Then

$$
\boxed{\overline D_i=\frac13\sum_{j=1}^3D_{ij}
=\frac{h(2)-4h(1)}9.}
\qquad (190.5)
$$

The pooled means agree exactly when $h(2)=4h(1)$. The means agree separately in all three placements exactly when

$$
h(2)=4h(1)
\quad\text{and}\quad
3M_{ij}=r\quad\text{for every }j.
\qquad (190.6)
$$

If I can also put the exceptional mark in any row, agreement at every placement requires the entire table to be uniform. Conversely that uniform table and the fourfold score give agreement at every placement.

**Proof.** Sum (190.3) over $j$. The three intersections together count the exceptional row once, so $\sum_j M_{ij}=r$. The sum of the three right sides is $rh(2)-4rh(1)$. Dividing by $9r$ proves (190.5).

Separate agreement implies pooled agreement. Substitute $h(2)=4h(1)$ into (190.3). This gives

$$
3rD_{ij}=(3M_{ij}-r)h(1).
$$

The unit score is positive. This proves both directions of (190.6). Apply the same argument to each row. $\square$

A further prediction follows before I choose the numerical values of the score. If $r$ is not divisible by three, some placement must distinguish the two orientations. The mean over all placements can still leave them indistinguishable.

**I need the separate comparisons to recover the correspondence. I need only their equally weighted mean to recover the factor of four.**

## 190.5 The same response with four and six

I give each position on either side thirty records. I permit all nine pairs. I change how many times each pair occurs in the complete count.

$$
M_4=\begin{pmatrix}10&10&10\\10&10&10\\10&10&10\end{pmatrix},
\qquad
M_6=\begin{pmatrix}6&12&12\\12&9&9\\12&9&9\end{pmatrix}.
\qquad (190.7)
$$

Each table counts ninety comparisons. These records count meetings of positions. The ninety triples of Addendum 182 count returns.

Place the unit marks in the first row and the first column. They meet ten times in the first table and six times in the second. Equation (190.4) requires $1+30/10=4$ in the first case and $1+30/6=6$ in the second. Use the following scores.

| Magnitude | $0$ | $1/2$ | $1$ | $3/2$ | $2$ |
|:---|---:|---:|---:|---:|---:|
| $h_4$ with $M_4$ | 0 | $1/4$ | 1 | $9/4$ | 4 |
| $h_6$ with $M_6$ | 0 | $1/4$ | 1 | 2 | 6 |

The increments in each row increase strictly. Both initial means are $1/2$. For the second table I obtain

$$
J_+=\frac{6(6)+24(2)+24(1/4)}{90}=1,\qquad
J_-=\frac{24(1/4)+24(2)+36(1)}{90}=1.
$$

The first table also gives one in both orientations. I have changed both the correspondence and the score. The two changes compensate exactly in this experiment.

Now move the unit reference setting to the second column. Keep the two tables fixed.

| Comparison | $J_+$ | $J_-$ | Difference |
|:---|---:|---:|---:|
| $M_4$ with $h_4$ | 1 | 1 | 0 |
| $M_6$ with $h_6$ | $5/4$ | $11/12$ | $1/3$ |

The second comparison separates the two explanations of the first reading.

I can extend the first experiment to all thirty triples in Section 190.1. Twelve triples in direction 12 give $X$ up to order. Three give $-2X$. Direction 34 reverses these signs. Divide each triple of differences by its largest magnitude. Put its exceptional position first before applying either table, with the unit reference setting in the first column. This additional rule gives the same change of $1/2$ for every realization in both models. Keeping the reference in a fixed column while the exceptional position moves would be a different experiment.

## 190.6 The common zero

At a fixed observing boundary, [Part III, Section 9.9](https://github.com/r2dscience/r2d-canon-publication/blob/4bdb0b7178979da668046a3e97c8db4196429492/canon/part-iii.md#L4354-L4374) retains two functions of the background at the gravitational readability horizon. Its recurrence supplies a scale. Its nondirectionality supplies the zero relative to which I can read a directional distinction. The directed enclosing recurrence can remain unreadable.

**The same background that supplies the gravitational ruler supplies the common zero.** The zero alone cannot tell me which reference settings the enclosure allows me to hold fixed.

[Part I, Section 3.10.1](https://github.com/r2dscience/r2d-canon-publication/blob/4bdb0b7178979da668046a3e97c8db4196429492/canon/part-i.md#L2121-L2151) gives a count construction. Within either of two peer boundaries its own background is common to the local macrostates. At their enclosing boundary I can compare the two realized background counts $b_a$ and $b_b$. If the ratios $1,2,4$ are permitted, I obtain

$$
\frac{\Delta\Phi_{a:b}}{\ln 4}
=\frac{\ln(b_a/b_b)}{\ln 4}
=0,\ \frac12,\ 1,
\qquad\text{respectively}.
\qquad (190.8)
$$

Interchanging the two backgrounds reverses the sign. This construction supplies the numerical settings used in Section 190.2. I still have to establish that the settings can meet the returns in the prescribed way. The realized background count $b$ and the multiplicity $W$ of compatible possibilities have different definitions in Part I.

Consider a background that supplies both orientations equally. Write $J(X,B)$ for the mean at one placement. If I combine the two reference orientations in a single reading, evenness gives

$$
\frac{J(X,B)+J(X,-B)}2
=\frac{J(-X,B)+J(-X,-B)}2 .
\qquad (190.9)
$$

Reversing both marks preserves every score. Each term on the left equals the opposite term on the right. Every even score passes this test.

I can go further. Allow any two finite lists $X,Y$ with zero means and count all their ordered pairs equally. Denote each mean by angle brackets. For the fourth power I obtain

$$
\begin{aligned}
\langle(X+Y)^4\rangle-\langle(-X+Y)^4\rangle
&=8\langle X^3\rangle\langle Y\rangle
 +8\langle X\rangle\langle Y^3\rangle\\
&=0 .
\end{aligned}
$$

Doubling a mark now multiplies its score by sixteen. Every such centered comparison leaves the orientation unresolved.

Pooling the three **positions** in Section 190.4 selected four. Pooling the two **orientations** here selects no ratio at all. Which distinction I carry through replacement determines what I can learn from the resulting mean.

## 190.7 When the comparison selects a square

Theorem 190.1 compares two marks at one scale. I can determine an entire function if the enclosing comparison is available at other sizes and scales.

**Theorem 190.4.** Let $h$ be continuous and even, with $h(0)=0$. For each positive integer $n$ and each real $d$, take one mark $nd$ and $n$ marks $-d$. Use one reference setting $nd$ and $n$ settings $d$. Permit every ordered pair once. The mean score of the sum is unchanged by reversing all the marks while holding the reference fixed, for every $n,d$, exactly when

$$
\boxed{h(t)=t^2 h(1)\quad\text{for every real }t.}
\qquad (190.10)
$$

**Proof.** There are $(n+1)^2$ pairs. The two mixed groups have $n$ members apiece. Reversal interchanges their scores. The single pair of large marks gives $h(2nd)$ in one orientation and zero in the other. The $n^2$ pairs of small marks give zero in the first and $h(2d)$ in the second. Equality of means is equivalent to

$$
h(2nd)=n^2h(2d).
$$

Set $t=2d$. Then $h(nt)=n^2h(t)$. Apply this first to the denominator and then to the numerator of a positive rational $p/q$.

$$
q^2 h(p/q)=h(p)=p^2 h(1).
$$

Evenness supplies the negative rationals. Continuity supplies the remaining real marks. Conversely a square with any constant multiplier gives the required equality for every comparison. $\square$

The appearance of $n^2$ is particularly simple. Each of $n$ small marks on one side can meet each of $n$ small reference settings on the other. The enclosing permission gives the multiplication.

For $n=2$ and $d=1/2$, reversing the marks replaces four single marks by one double mark and three zeros after the mixed groups cancel. This one exchange determines the ratio at two marks. The comparisons at every $n,d$ are what determine the function.

In Section 189.5 I used a different requirement. I preserved the sum of separate scores in the mean of the retained imbalance. Here I have preserved equality of two readings under reversal. The two requirements select the same power of the mark. **Neither assigns a value to the unit score.**

## 190.8 What has doubled?

Count each of $W$ realizations once. Give them separate identities in one reading and let them constitute One in another. Theorem 189.1 gives the squared distance $\ln W$. Write its nonnegative length as $t=\sqrt{\ln W}$. I can realize all five magnitudes used in Section 190.2 with integer counts.

| Multiplicity $W$ | $1$ | $2$ | $16$ | $512$ | $65{,}536$ |
|:---|---:|---:|---:|---:|---:|
| $t/\sqrt{\ln 16}$ | $0$ | $1/2$ | $1$ | $3/2$ | $2$ |

The five counts are $2^{k^2}$ for $k=0,1,2,3,4$. Starting with sixteen realizations, I need $16^4=65{,}536$ to double the length. I need thirty-two to double the multiplicity.

The distances supply these magnitudes. Assigning opposite orientations and adding marked values, as in Section 190.2, requires a further comparison. I have made no assumption that I can subtract arbitrary points of the adelic cone.

**Theorem 190.5.** Let $f$ be a real score defined on all positive integer multiplicities. Suppose it is nondecreasing and that unrestricted independent multiplication gives $f(mn)=f(m)+f(n)$. Then

$$
\boxed{f(W)=\gamma\ln W,\qquad \gamma=\frac{f(2)}{\ln 2}\geq 0.}
\qquad (190.11)
$$

Conversely every nonnegative $\gamma$ gives such a score.

**Proof.** The product rule gives $f(1)=0$ and $f(W^p)=p f(W)$. For each positive integer $p$ choose $k$ with $2^k\leq W^p<2^{k+1}$. Monotonicity gives

$$
\frac{k}{p} f(2)\ \leq\ f(W)\ \leq\ \frac{k+1}{p} f(2).
$$

Both bounds tend to $f(2)\ln W/\ln 2$. The logarithm has the two stated properties. $\square$

If $f(W)$ measures an area increment in Planck units, every $\gamma>0$ permits the same pair of descriptions

$$
h_\gamma(t)=\gamma t^2,\qquad
f_\gamma(W)=h_\gamma(\sqrt{\ln W})=\gamma\ln W .
\qquad (190.12)
$$

Every one of these scores quadruples when I double the length. Their area increments on doubling the multiplicity are $\gamma\ell_P^2\ln 2$.

Take the fifteen realizations of direction 12 and admit the fifteen of direction 34. Both $4t^2$ and $6t^2$ pass every reversal test of Theorem 190.4. For this same change from fifteen to thirty, the first assigns $4\ell_P^2\ln 2$ and the second assigns $6\ell_P^2\ln 2$. Here I have changed only the scale. In Section 190.5 I changed the ratio.

**The four in the ratio $h(2)/h(1)$ cannot determine the value of $\gamma$.**

## 190.9 The gravitational comparison

[Addendum 43, Section 10](addendum-043-horizon-multiplicity-occurs-before-planck-area-calibration.md) identifies the physical calibration used in the canon. [Addendum 52, Section 41](addendum-052-count-to-space-calibration-occurs-before-g.md) gives the area unit $\ell_P^2=G\hbar/c^3$ as the product of two complementary length calibrations. I can locate the additional factor of four by comparing two physical readings against the same clock.

Consider an empty four-dimensional de Sitter static patch. Let $A$ be its horizon area and $L=\sqrt{A/(4\pi)}$ its areal radius. Normalize the time reference to the clock at the center. For a regular first-order matter perturbation in Einstein gravity at fixed $\Lambda$, with no additional work or boundary terms, the first law of horizon mechanics gives [1]

$$
\delta A=-\frac{8\pi GL}{c^4}\,\delta E_\xi .
\qquad (190.13)
$$

Here $E_\xi$ is the matter energy referred to that clock. Added positive energy decreases the cosmological horizon area. Independently, a geodesic detector at the center in the Euclidean vacuum gives the thermal energy $k_BT=\hbar c/(2\pi L)$ [2]. Thus

$$
\boxed{\left(-\frac{\delta A}{\delta E_\xi}\right)k_BT
=\frac{8\pi GL}{c^4}\frac{\hbar c}{2\pi L}
=4\ell_P^2.}
\qquad (190.14)
$$

Changing the normalization of the time generator multiplies its energy and its associated thermal energy by the same factor. The normalization cancels in the ratio only when I use the same time reference for the two readings.

To express (190.14) as an area per unit of log multiplicity I need one more identification. Let $W_H$ be the effective semiclassical multiplicity of the same horizon. Assume that in a reversible exchange the horizon contribution satisfies $T\,\delta S_H^{\rm phys}=-\delta E_\xi$ with $S_H^{\rm phys}=k_B\ln W_H$. Then

$$
\delta\ln W_H=-\frac{\delta E_\xi}{k_BT}
=\frac{\delta A}{4\ell_P^2}.
\qquad (190.15)
$$

Equation (190.15) gives a local slope. At fixed $\Lambda$ empty de Sitter has just one area. The perturbation compares that state with nearby states containing matter. If the same slope holds along a smooth family connecting $W_H$ to $2W_H$, integration gives

$$
\Delta A_{\times 2}=4\ell_P^2\ln 2 .
$$

The slope alone leaves an additive constant in the entropy. With the usual leading semiclassical normalization [3], empty de Sitter has $A=12\pi/\Lambda$ and

$$
S_{\rm dS}^{\rm phys}=k_B\ln W_H
=\frac{k_B A}{4\ell_P^2}
=\frac{3\pi k_B}{\Lambda\ell_P^2}.
\qquad (190.16)
$$

## 190.10 Area before radius

In Section 190.2 I counted one pair of large marks and four pairs of small marks. In Section 190.9 I compared an area change per unit of energy with the thermal energy read against the same clock. Each calculation gave me a four.

I can change the first comparison by moving a reference setting. I can change the value assigned to one squared mark without changing a single permitted pair. These are independent tests of what the two calculations determine.

**The enclosing background defines the ruler and the common zero. The enclosing compatibility determines which uses of that ruler are possible.** If the two orientations give equal means at every placement of the unit reference setting, all three entries of the tested row must be equal. Testing every row then forces the uniform table. If the two means agree only after I pool the placements equally, I recover the fourfold score and lose the correspondence that gave it.

In [Addendum 189](addendum-189-entropy-as-squared-length.md) I had to know what could replace what before I could calculate a distance. Here I have to know which marks can meet before I can calculate the response to a change of reference. A gravitational area gives that count a physical measure only after I have identified the comparison to which the measure belongs.

The test of a proposed gravitational interpretation is precise. Specify the changes that the horizon admits. Establish which realizations still constitute One under each change. Then determine the area cost of one unit of log multiplicity independently of the area law being tested. **The square fixes a ratio. The de Sitter quarter fixes a physical scale.**

### Sources and formal verification

1. Batoul Banihashemi, Ted Jacobson, Andrew Svesko and Manus R. Visser, [*The minus sign in the first law of de Sitter horizons*](https://arxiv.org/pdf/2208.11706#page=2), equations (1.2) and (2.4), with the clock normalization in footnote 3. Equation (190.13) restores $c$.
2. Marcus Spradlin, Andrew Strominger and Anastasia Volovich, [*Les Houches Lectures on de Sitter Space*](https://arxiv.org/pdf/hep-th/0110007#page=18), Section 3.2, equations (58) and (62). The detector calculation gives the temperature independently of the area entropy.
3. Batoul Banihashemi and Ted Jacobson, [*Thermodynamic ensembles with cosmological horizons*](https://arxiv.org/pdf/2204.05324#page=42), equation (4.9) and Section 5. The semiclassical entropy normalization uses additional gravitational input.
4. Josh E. Baker, *R²D Formal Foundations*, [Addendum 190](https://github.com/r2dscience/r2d-lean/tree/10b0ef2f7f8da969faf6864f707932d3b412e0e0/Addendum190). The [proof guide](https://github.com/r2dscience/r2d-lean/blob/10b0ef2f7f8da969faf6864f707932d3b412e0e0/Addendum190/Report.md) maps the opening lemma and Theorems 190.1–190.5 to their [Lean proofs](https://github.com/r2dscience/r2d-lean/blob/10b0ef2f7f8da969faf6864f707932d3b412e0e0/Addendum190/Index.md). The switch enumeration, both comparison tables, the fourth-power example and the integer distance grid are checked separately. The physical equations enter the Lean calculation as hypotheses. The proofs do not identify switch positions with physical horizon states.
