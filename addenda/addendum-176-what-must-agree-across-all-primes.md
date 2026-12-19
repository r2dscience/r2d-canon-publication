---
r2d_id: "addendum-176"
title: "R²D Addendum 176 — A Common Basis Across All Primes"
subtitle: "Enclosing Compatibility in a Model of Absolute Shtukas"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 176
text_status: "authoritative"
review_status: "author_approved"
publication_status: "approved_pending_deployment"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-17"
revision_date: "2026-12-19"
canon_revision: "2026-09-25"
approval_date: "2026-12-19"
promotion_basis: "explicit_author_authorization_2026-12-19"
---

**Josh E. Baker** · Revised December 19, 2026  
**Status** Author-approved for canon publication

<a id="abstract"></a>

**The enclosing relationship determines which readings can belong to one occurrence.** When I count the same events in pairs and in groups of four, the end of every group of four is also the end of a pair. Taken separately, the two counts allow eight combinations of remainders. Taken together they allow four.

In the normalized arithmetic model developed here, one change of basis must serve every prime. **A common integral change of basis exists exactly when the two orders of grouping give the same assignment for every pair of primes.**

<a id="the-same-succession-under-two-readings"></a><a id="the-visit-that-carries-every-pair"></a>

## 176.1 The common occurrence

I start nine counts together at zero. They mark every second occurrence, every third occurrence and so on through every tenth. All nine return to zero together after 2,520 occurrences. In general the joint period through $N$ is

$$
R_N=\mathrm{lcm}(2,3,\ldots,N)
\qquad\text{(176.1)}
$$

Recording every occurrence gives all 2,520 joint positions. Recording every eleventh occurrence also gives all 2,520, in a different order. Eleven shares no prime factor with 2,520. Once I include the count of eleven, the difference appears in the inventory itself. The first reading visits all eleven positions of the new count. The second visits only zero.

Each advance of 2,520 preserves the original nine readings and moves the count of eleven ahead one place. In eleven visits to any one of the original positions we reach a multiple of eleven exactly once. At that visit the marks of $22,33,\ldots,110$ reproduce the marks of $2,3,\ldots,10$ all at once.

For $N\ge2$, let $P$ be the first prime above $N$. It is the first integer above $N$ relatively prime to $R_N$. Every intervening integer has a prime factor already included. Adding $R_N$ repeatedly therefore visits every remainder modulo $P$ in one cycle.

Write $D_{a,b}(u)=1$ if exactly one of the counts $a,b$ marks occurrence $u$, and zero otherwise. For $2\le a,b\le N$,

$$
\sum_{k=0}^{P-1} D_{aP,bP}(u+kR_N)=D_{a,b}(u).
\qquad\text{(176.2)}
$$

The one visit at a multiple of $P$ carries every pair at that place. At the other visits both larger counts are unmarked. [Addendum 173, §§173.2–173.6](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-173-what-is-a-prime-number.html) proves that for $N\ge8$ these $P$ visits are also the minimum needed to recover the agreements at three consecutive places from a fixed finite set of larger counts, for every starting place.

<a id="the-selection-preserved-by-a-complete-return"></a>

## 176.2 The selection preserved by a return

There are 55 ways to select two of the eleven positions. As the original counts return, both selected positions advance together. The pair goes through eleven distinct arrangements. The 55 pairs therefore form five families.

| Positions selected | Selections | Arrangements per family | Selections divided by 11 |
|---:|---:|---:|---:|
| 1 | 11 | 11 | 1 |
| 2 | 55 | 11 | 5 |
| 3 | 165 | 11 | 15 |
| 10 | 11 | 11 | 1 |
| 11 | 1 | 1 | $1/11$ |

A selection of ten has one missing position. Moving that position gives eleven arrangements. A selection of all eleven has no missing position. Every position moves, and the selection stays the same.

**The complete selection counts once.** The fraction $1/11$ appears when we continue to divide by eleven after the number of arrangements per family has fallen to one.

The argument applies to every prime $P$ above the boundary. Each of the first $P-1$ returns shifts the positions by a nonzero amount modulo $P$. Repeating any such shift traverses the whole cycle. A nonempty selection unchanged by that shift contains every position. Each proper nonempty selection therefore has $P$ distinct translates.

<a id="from-a-complete-block-to-arithmetic-division"></a>

## 176.3 The record of a complete block

In a count of six, two groups of three and three groups of two assign the same six occurrences to different groups. I can retain the position of each occurrence by writing $q^i$ for the occurrence preceded by $i$ steps. The symbol $q$ keeps track of position. The record of a block of length $a$ is

$$
[a]_q=\sum_{i=0}^{a-1}q^i.
\qquad\text{(176.3)}
$$

After a block of length $a$ the next block begins at position $a$, giving $[a+b]_q=[a]_q+q^a[b]_q$. Write $\phi_a$ for the substitution of $q^a$ for $q$. Grouping a block of length $ab$ in the two orders gives

$$
[ab]_q=[a]_q\,\phi_a([b]_q)=[b]_q\,\phi_b([a]_q).
\qquad\text{(176.4)}
$$

For six positions the two products are $(1+q)(1+q^2+q^4)$ and $(1+q+q^2)(1+q^3)$. Each contains every power from $1$ to $q^5$ once. In general the indices $i+aj$ with $0\le i<a$ and $0\le j<b$ account for all $ab$ positions once. This is the multiplication of Addendum 172 with the positions retained.

Writing $q=1+h$ makes the selections of §176.2 readable in the same record. The coefficient of $h^d$ in $(1+h)^i$ counts choices of $d$ earlier positions. Including the occurrence at which we read them gives a selection of $d+1$ positions. Each selection has one last member, so

$$
[h^d][a]_{1+h}=\sum_{i=0}^{a-1}\binom{i}{d}=\binom{a}{d+1}.
\qquad\text{(176.5)}
$$

The coefficient at degree ten counts selections of eleven positions. Retaining more degrees lets us distinguish larger selections.

<a id="one-identification-for-the-complete-family"></a>

## 176.4 One change of basis for the whole record

We can express the same relationship in different units. In this model a change of basis replaces one unit with another. Write $C_a$ for the ratio between two records at count $a$. We use ratios with integer coefficients and constant term one. A change of unit by a series $g$ of this same form accounts for the difference when $C_a=g/\phi_a(g)$ at every count.

For example, if $g=1+xh+\cdots$, the coefficient of $h$ in $C_2$ is $-x$ and in $C_3$ it is $-2x$. A coefficient of $-1$ at two fixes $x=1$. This same choice requires a coefficient of $-2$ at three. Fitting the two records separately would lose that condition.

In the first model the two orders of grouping in (176.4) must carry the same assignment. Under this condition a single series with rational coefficients always accounts for the differences. A common integral unit exists precisely when every coefficient of that series is an integer. Appendix A defines the comparison and its relation to a proposed theory of absolute shtukas.

<a id="the-first-possible-failure-of-integral-identification"></a>

## 176.5 The first difference that a change of basis preserves

For the counts through ten, a single integral change of basis suffices through degree nine. Through degree ten there are eleven inequivalent classes of records. Including the count of eleven leaves just one of those classes.

**Theorem 176.1.** For $N\ge2$, the normalized comparisons that agree in both orders form one class through degree $P-2$. Through degree $P-1$ their classes form a cyclic group of order $P$ under multiplication. Only the identity class extends to the boundary $P$ at that degree.

Two families of records belong to the same class when a single integral change of basis identifies one family with the other. Appendix B establishes the first degree at which such a change can leave a difference.

<a id="the-complete-selection-supplies-the-first-fraction"></a>

## 176.6 The complete selection in the change of basis

Compare the record of consecutive positions with the record of every eleventh position. For a block of two the records are $1+q$ and $1+q^{11}$. Their linear coefficients in $h$ are already different. The series that relates the two readings simultaneously for every count through ten is the complete block of eleven divided by its multiplicity,

$$
\begin{aligned}
B_{11}={}&1+5h+15h^2+30h^3+42h^4+42h^5\\
&+30h^6+15h^7+5h^8+h^9+\frac{h^{10}}{11}.
\end{aligned}
$$

The five families of pairs give the coefficient of $h$. The one family of ten gives the coefficient of $h^9$. The complete selection gives $1/11$ at degree ten. At this degree the change of basis would have to use a fraction. This is the first difference we cannot remove with a common integral unit.

## 176.7 The visit, the selection and the class

For $N\ge8$ the number of visits needed to recover all the pair agreements equals the size of the first selection that requires a fraction. It also equals the number of classes at that degree.

| Counts through $N$ | Visits | First degree | Positions selected | Classes |
|---:|---:|---:|---:|---:|
| 8–10 | 11 | 10 | 11 | 11 |
| 11–12 | 13 | 12 | 13 | 13 |
| 13–16 | 17 | 16 | 17 | 17 |
| 17–18 | 19 | 18 | 19 | 19 |

For the counts through ten, the eleven classes have fractional coefficients $0,1/11,\ldots,10/11$. Each return of 2,520 adds $1/11$ modulo integers. With the correspondence in Appendix C, the visit that carries all the pairs at a given place has coefficient zero.

<a id="multiplicity-at-every-resolution"></a>

## 176.8 Two ways of changing the count

Retaining more coefficients distinguishes records at a fixed boundary. Requiring the same identification to work for more counts excludes records at a fixed degree.

| Counts through | Classes through degree 9 | Degree 10 | Degree 12 |
|---:|---:|---:|---:|
| 10 | 1 | 11 | 143 |
| 11 | 1 | 1 | 13 |
| 13 | 1 | 1 | 1 |

At the boundary of ten each of the eleven classes through degree ten has thirteen continuations through degree twelve. At degree twelve including eleven leaves thirteen classes. Including thirteen leaves one. Theorem 176.2 in Appendix D counts the continuations at every degree.

**With all primes included, agreement of the two orders of comparison is necessary and sufficient for one integral change of basis** in the normalized model. Each finite degree needs only the primes through the next integer. All degrees use the same rational series fixed by the count of two.

<a id="when-the-order-of-comparison-remains-readable"></a><a id="a-failed-triple"></a>

## 176.9 Differences between the two orders of comparison

The second model allows the order to matter. At two and three, for example, we divide $C_2\phi_2(C_3)$ by $C_3\phi_3(C_2)$. A common change of basis cancels from the ratio.

Require the two orders to differ by a factor $q$ at the pair $(2,3)$ and to agree at $(2,5)$ and $(3,5)$. Any two requirements are compatible. The following choices of comparison factors $C_p$ realize each pair of requirements.

| Requirements retained | $C_2$ | $C_3$ | $C_5$ |
|:---|:---:|:---:|:---:|
| $(2,3)$ and $(2,5)$ | $1$ | $q$ | $1$ |
| $(2,3)$ and $(3,5)$ | $1$ | $q$ | $q^2$ |
| $(2,5)$ and $(3,5)$ | $1$ | $1$ | $1$ |

Agreement with five in both comparisons requires the ratio at two and three to survive the substitution of $q^5$ for $q$. The prescribed ratio $q$ changes to $q^5$. Thus the three requirements cannot hold together.

Theorem 176.3 in Appendix E proves that with all primes included, checking every triple suffices. Comparing a prime with itself must give one, and reversing a pair must invert its ratio.

<a id="the-comparison-supplied-by-the-next-exterior"></a>

## 176.10 The additional comparison at seven

With only the primes two, three and five, the triple condition can hold at every degree even though no integral family gives the specified ratios.

Appendix E constructs an example in which the comparison of two and three requires the coefficient 9 at degree six. Every integral realization would give a multiple of seven. Including seven would make the triple tests sufficient through that degree. The original table therefore admits no extension to seven that passes those tests.

<a id="what-a-finite-resolution-can-conceal"></a>

## 176.11 The limits of finite agreement

A separate choice of basis for each finite record can conceal the absence of a common choice. For example, require an integer exponent to have remainder one at each power of two and remainder zero at every odd prime power. Through ten the exponent 945 works. Through eleven the exponent 3,465 works. Each finite list of these requirements has a solution.

A single integer satisfying all of them would be divisible by every odd prime. Only zero qualifies, and it fails the requirement at two. The series $q^z=(1+h)^z$ has first coefficient $z$. Agreement at periodic positions tests only the remainders of $z$. An exact first coefficient would require the same integer at every prime.

Appendix F establishes when bounded integer coefficients let the finite choices give one common basis. It also shows how an omitted prime can first become consequential at an arbitrarily high degree, and how retaining only a determinant can erase a difference at every degree.

## 176.12 Area before radius

The end of a group of four and the end of a pair belong to one occurrence. In the calculation through ten, the same visit supplies every comparison at a given place. In the arithmetic model the same change of basis has to identify the comparisons at every prime.

In each case the enclosing relationship defines the permissible joint realizations. Counting them gives the multiplicity. The change from 143 classes to 13 to 1 measures the consequence of requiring the very same comparisons to belong to a larger whole.

**In R²D the requirement that the readings belong together comes first. It determines which differences a change of basis can remove and which differences have to remain readable.**

## Mathematical appendix

<a id="the-arithmetic-division-in-a-proposed-absolute-shtuka"></a><a id="a-common-rational-identification"></a>

### A. A common rational basis

The proposed theory of absolute shtukas over $\mathrm{Spec}(\mathbb Z)$ discussed by Scholze motivates the comparison. In Masullo’s provisional [multiplicative example](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L36042-L36085) one module carries comparisons at successive divisions at every prime. Raising a primitive root of order $p^j$ to the power $p$ takes it to the preceding level. A root of order $p$ goes to 1. In the coordinate $h=q-1$ the first division divisor is the zero locus of

$$
t_p=\frac{\phi_p(h)}{h}=\frac{(1+h)^p-1}{h}=[p]_q.
\qquad\text{(176.6)}
$$

The product of $t_p,\phi_p(t_p),\ldots,\phi_p^{j-1}(t_p)$ is $[p^j]_q$ by (176.4). The record of a complete block thus defines the first division, and its successive replacements supply the higher divisions.

Take a free module of rank one over $S=\mathbb Z[[h]]$. An adic comparison at $p$ is an invertible multiplier in $\mathbb Z_p[[h]][1/t_p]$, allowing division by $t_p$. Here $\mathbb Z_p$ records compatible residues modulo the powers of $p$.

For two systems on this line let $C_p$ be the ratio of their multipliers. We first require that these ratios belong to $U=1+h\mathbb Z[[h]]$, so that every comparison has a common integral expansion. With $\phi_a(h)=(1+h)^a-1$, impose the additional condition

$$
C_a\,\phi_a(C_b)=C_b\,\phi_b(C_a).
\qquad\text{(176.7)}
$$

The substitutions commute. Equation (176.7) makes the accompanying assignments agree as well. We impose it here because the two orders describe one record. The provisional definition leaves additional compatibility across primes open.

Use the primes through $N$ and set $C_{ab}=C_a\phi_a(C_b)$ on their products. Equation (176.7) makes this independent of factor order. Two families are equivalent when their quotient at every $a$ equals $\delta_a g=g/\phi_a(g)$ for the same $g\in U$. A constant sign cancels. Equality through degree $k$ means equality modulo $h^{k+1}$.

The equation $G=C_2\phi_2(G)$ with $G(0)=1$ determines a unique series over $\mathbb Q$. The new coefficient at degree $d\ge1$ enters with multiplier $1-2^d$. By (176.7) the series $C_a\phi_a(G)$ solves the same equation with the same constant. Uniqueness gives

$$
C_a=\delta_a G\quad\text{for every available }a.
\qquad\text{(176.8)}
$$

The recursion also works at every finite degree. A family is equivalent to the unit family precisely when its unique normalized rational $G$ is integral.

<a id="a-return-defined-by-multiplication"></a><a id="the-first-nontrivial-cycle"></a>

### B. Proof of Theorem 176.1

Define the largest cycle length on which $d$ repetitions of multiplication by any available $a$ return every position to itself,

$$
g_N(d)=\gcd_{2\le a\le N}(a^d-1).
\qquad\text{(176.9)}
$$

Indeed a cycle of length $m$ has this property exactly when $m$ divides each $a^d-1$. No prime through $N$ divides the gcd, since that prime is itself an available multiplier.

Suppose $G$ is integral through degree $d-1$. Multiplication by an integral unit removes its lower nonconstant coefficients. With $x$ the resulting coefficient at degree $d$, the coefficient in $\delta_a G$ is $(1-a^d)x$. The remaining integral basis changes shift $x$ by integers. The possible fractional parts therefore form the group

$$
\frac{1}{g_N(d)}\mathbb Z\big/\mathbb Z.
\qquad\text{(176.10)}
$$

Every such part occurs by taking $G=1+xh^d$ through degree $d$. Multiplying representatives adds the fractional parts.

A prime divisor $r$ of $g_N(d)$ exceeds $N$. Each integer from 1 to $P-1$ factors over the available primes, so these are distinct roots of $X^d-1$ modulo $r$. Thus $d\ge P-1$. At equality Fermat’s theorem gives the factor $P$. A larger prime divisor would give the additional root $-1$, since $P-1$ is even. A factor $P^2$ would force $(P-1)^{P-1}\equiv1\pmod{P^2}$, whereas the binomial expansion gives $1+P$ modulo $P^2$. Hence

$$
g_N(d)=1\quad(1\le d<P-1),\qquad g_N(P-1)=P.
\qquad\text{(176.11)}
$$

At degree $P-1$ including $a=P$ multiplies $x$ by $1-P^{P-1}$, prime to $P$. Only the zero fractional part survives. The identity family gives its extension. $\square$

### C. The records representing the classes

By (176.5) the normalized complete block is

$$
B_P=\frac{[P]_q}{P}
=\sum_{d=0}^{P-1}\frac{\binom{P}{d+1}}{P}h^d.
\qquad\text{(176.12)}
$$

The coefficients through degree $P-2$ count the families of translates in §176.2. The last is $1/P$. The two assignments of $aP$ positions in (176.4) give

$$
\frac{[a]_q}{[a]_{q^P}}
=\frac{[P]_q}{[P]_{q^a}}
=\delta_a B_P.
\qquad\text{(176.13)}
$$

For $a$ prime to $P$, taking the $a$th power permutes the primitive roots of order $P$. Thus $[P]_q$ divides $[P]_{q^a}$ in $\mathbb Z[q]$. The quotient equals one at $q=1$, giving $\delta_a B_P\in U$. At an observed prime $p$ the block $[p]_q=t_p$ is invertible after inverting $t_p$, and its ratio to the second block is a unit. At $a=P$, evaluation at a primitive root of order $P^2$ in a $P$-adic field gives $[P]_{q^P}=0$ and $t_P\ne0$. Inverting $t_P$ leaves the second block noninvertible there.

Take $P-1$ independently labeled blocks, reading $j$ of them consecutively and the others in steps of $P$. Their joint record is

$$
L_{a,j}=[a]_q^j[a]_{q^P}^{P-1-j},\qquad 0\le j<P.
$$

Every coefficient in $q$ counts choices, with total $a^{P-1}$. The ratio to $L_{a,0}$ is $\delta_a(B_P^j)$. Only one factor at a time can contribute the last coefficient of $B_P$ to degree $P-1$. The fractional part is $j/P$, realizing every class by a pair of records with nonnegative coefficients. The ratios themselves may have signed coefficients.

Write $T(N)$ for the minimum visits of §176.1 and $D(N)=\min\{d\ge1:g_N(d)>1\}$. By (173.3), (176.5) and (176.11),

$$
\boxed{T(N)=D(N)+1=g_N(D(N))=P,\qquad N\ge8.}
\qquad\text{(176.14)}
$$

With the orientation of (176.13), position $j$ modulo $P$ corresponds to the class of $(\delta_a B_P^j)_a$. This identifies the cyclic groups after a generator is chosen. At visit $k$ take $j=u+kR_N$ modulo $P$. Each return adds $R_N/P$ modulo integers. The visit carrying every pair is assigned to the identity. The agreements can still conceal the starting place, as the 32 possibilities in §173.9 illustrate.

For consecutive primes $p,p'$ with $p\ge3$ the gap is

$$
g(p)=p'-p=D(p)-D(p-1).
\qquad\text{(176.15)}
$$

For $p\ge11$ it is also the change in visits in (173.9). Including thirteen moves the first possible failure from degree twelve to sixteen.

<a id="proof-of-the-lifting-assertion"></a>

### D. Counting the continuations

**Theorem 176.2.** For $N\ge2$ every class of normalized commuting comparisons through degree $d-1$ has exactly $g_N(d)$ extensions through degree $d\ge1$. Each lifts to a full series at that boundary. The number of classes through degree $k$ is

$$
\boxed{A_N(k)=\prod_{d=1}^{k}\gcd_{2\le a\le N}(a^d-1).}
\qquad\text{(176.16)}
$$

**Proof.** Choose the unique representative $G$ with all nonconstant coefficients in $[0,1)$. An integral unit shifts each successive coefficient by any integer while preserving the preceding ones. Given the coefficients through degree $d-1$, temporarily set the next one to zero and write $B(a)=[h^d]\delta_a G$. The desired coefficient $x$ must satisfy

$$
B(a)+(1-a^d)x\in\mathbb Z\qquad(2\le a\le N).
\qquad\text{(176.17)}
$$

Two solutions differ by a multiple of $1/g_N(d)$ by Bézout’s identity, and each such difference is allowed. Existence requires a simultaneous choice. We first work at a single prime $r$. The binomial expansion makes $B(a)$ a rational polynomial in $a$. All lower coefficients stay integral on products of available multipliers because

$$
\delta_{ab}G=(\delta_aG)\,\phi_a(\delta_bG).
\qquad\text{(176.18)}
$$

**For $r\le N$**, choose $x$ to make the coefficient at $a=r$ vanish. Comparing (176.18) for $ra$ and $ar$ gives an integral expression at $r$ for $(1-r^d)$ times the required coefficient at $a$. Since $1-r^d$ is an $r$-adic unit, this coefficient is integral at $r$.

**For $r>N$**, the prime $r$ is odd. Write $v_r$ for the exponent of $r$ in a rational number, taking $v_r(0)=+\infty$. Choose $e\ge0$ so $r^eB(X)$ has coefficients integral at $r$. Put $t=v_r(2^d-1)$ and $m=e+t+1$. Products of available multipliers modulo $r^m$ form a subgroup of the cyclic unit group. Choose an actual product $u>1$ representing a generator. Some power represents 2. Therefore $v_r(u^d-1)\le t$, since a higher valuation would force $2^d\equiv1\pmod{r^{t+1}}$.

Take $x=B(u)/(u^d-1)$. Then $F(X)=B(X)+(1-X^d)x$ vanishes at $u$ and $r^{e+t}F(X)$ has integral coefficients at $r$. By (176.18), $F(u^j)$ is integral there for every positive $j$. Each available $a$ is congruent to some $u^j$ modulo $r^m$. Thus $F(a)-F(u^j)$ is divisible at $r$ by $r^{m-e-t}=r$.

**Combining the choices.** Outside the finitely many primes dividing denominators of the $B(a)$ we can take zero locally. At the exceptional primes prescribe the local $x$ modulo $\mathbb Z_r$. Clear their denominators with a product of powers of those primes and apply the Chinese remainder theorem to the numerator. The resulting rational $x$ makes (176.17) integral at every prime, hence integral over $\mathbb Z$. There are exactly $g_N(d)$ choices in $[0,1)$. Iterating gives (176.16) and full lifts. $\square$

<a id="seven-continuations-of-one-class"></a>

The product counts choices at consecutive degrees without assuming a direct product of groups. For example, at $N=2$ take $G=1+h^2/3+xh^3$ through degree three. Then

$$
\delta_2G\equiv1-h^2-\left(\frac43+7x\right)h^3\pmod{h^4}.
$$

The seven choices are $x=2/21+j/7$ for $0\le j\le6$. The earlier coefficient fixes the offset and the return fixes the spacing.

<a id="what-a-larger-enclosure-excludes"></a>

Restriction from $M>N$ to $N$ is injective on classes. If one integral change identifies the restrictions, apply it to the larger families. Agreement at two fixes their common rational identification by (176.8). Exactly $A_M(k)$ of the $A_N(k)$ classes extend. For $N=10$ through degree twelve, only $g_{10}(10)=11$ and $g_{10}(12)=13$ exceed one.

**Corollary.** Over all primes, (176.7) is necessary and sufficient for one common integral identification in the normalized model. Necessity follows by substitution. For every $k$, taking $N\ge k+1$ excludes all fractions through degree $k$ by (176.11). The solution fixed at two works at all degrees.

### E. Realization of the differences between orders

Allow $C_p=t_p^{s_p}V_p$ for prescribed integers $s_p$ and $V_p\in U$. Here $s_p$ is the order along the first division divisor. The global integral expansion of $V_p$ restricts the adic data. Form the ratio of the two paths over $\mathbb Q[[h]]$,

$$
E_{p,b}=\frac{C_p\,\phi_p(C_b)}{C_b\,\phi_b(C_p)}
=\frac{\delta_b C_p}{\delta_p C_b}.
\qquad\text{(176.19)}
$$

The factors from a common basis cancel. For distinct primes $p,b$, the identity $t_p(q^b)=t_p(q)\Phi_{pb}(q)$ gives a contribution $\Phi_{pb}(q)^{s_b-s_p}$ from the bare powers. The cyclotomic polynomial $\Phi_{pb}$ equals one at $q=1$, so $E_{p,b}\in U$ even for negative orders.

**Theorem 176.3.** A table in $U$ indexed by all prime pairs arises from one family with these orders exactly when $E_{p,p}=1$, $E_{b,p}=E_{p,b}^{-1}$ and every triple satisfies

$$
\boxed{\delta_r E_{p,b}\,\delta_p E_{b,r}\,\delta_b E_{r,p}=1.}
\qquad\text{(176.20)}
$$

The family is then unique up to one common integral change of basis.

**Proof.** The operators $\delta$ commute on series with nonzero constant, so the factors in (176.20) cancel in pairs. Divide the target table by the table of bare powers. It suffices to construct the units $V_p$.

After matching through degree $d-1$, divide the target by the current table. Let $e_{p,b}$ be the remaining coefficients at degree $d$ and put $a_p=1-p^d$. Equation (176.20) gives

$$
a_r e_{p,b}+a_p e_{b,r}+a_b e_{r,p}=0.
$$

Choose finitely supported integers $v_r$ with $\sum_r v_r a_r=1$. The root count in Appendix B shows that primes through $d+1$ suffice. With $u_p=\sum_r v_r e_{p,r}$ the triple equation gives $a_bu_p-a_pu_b=e_{p,b}$. Multiplying $V_p$ by $1+u_ph^d$ supplies all the missing coefficients at once. Iteration constructs the series. The ratio of two solutions satisfies (176.7) in $U$, so the corollary in Appendix D proves uniqueness up to a common basis. $\square$

For bare powers alone, agreement of the paths requires equal orders. With the units present, the table $E_{p,b}=1$ is realizable for every prescribed order vector.

**The example in §176.10.** Use only the primes 2, 3 and 5 with orders zero. Set $A=B_7-h^6/7$ and $H=B_7/A$. Then $A\in U$ and $H$ begins with $1+h^6/7$. The rational choices $C_2=C_5=1$, $C_3=H$ give

$$
E_{2,3}=(\delta_2H)^{-1},\qquad E_{2,5}=1,\qquad E_{3,5}=\delta_5H.
$$

By (176.13) these entries belong to $U$. They satisfy (176.20) exactly and are one through degree five. For an integral realization Theorem 176.1 at $N=5$ allows all lower coefficients to be removed simultaneously. With $u_2,u_3$ the resulting degree-six coefficients, the required coefficient of $E_{2,3}$ would be

$$
(1-3^6)u_2-(1-2^6)u_3=-728u_2+63u_3.
$$

This is divisible by seven, whereas $(2^6-1)/7=9$ is the actual coefficient. A table extending to seven and satisfying the triples through degree six would provide all the primes required by the construction through that degree. It would give the impossible integral realization.

### F. The limits of finite tests

<a id="a-distinction-first-visible-at-a-higher-degree"></a>

**An omitted prime.** For any omitted prime $P$ and $j\ge1$, define

$$
F_j(h)=\frac{\Phi_{P^j}(1+h)}{P},\qquad d_j=P^{j-1}(P-1).
$$

The geometric sum for $\Phi_{P^j}$ gives a monic numerator of degree $d_j$ with constant $P$, reducing modulo $P$ to $h^{d_j}$. The first fraction in $F_j$ is $1/P$ at degree $d_j$. Equation (176.13) uses a divisibility argument that applies equally to primitive roots of order $P^j$, giving $\delta_a F_j\in U$ for every $a$ prime to $P$. At $a=P$ the factor $1-P^{d_j}$ leaves the fraction at degree $d_j$. For $P=3$ the orders 3, 9 and 27 first show it at degrees 2, 6 and 18.

Among nonempty sets of prime comparisons, every normalized commuting family admits an integral identification through degree $k$ exactly when the set includes all primes through $k+1$. Sufficiency follows from Appendix B and necessity from $F_1$ for an omitted prime. Increasing $j$ postpones the failure beyond any prescribed finite degree. Even the order of a class depends on the resolution. The class represented by $B_P$ has order $P$ at degree $P-1$, but infinite order for full series because the leading coefficient of the polynomial $B_P^m$ is $P^{-m}$ for every $m>0$.

<a id="a-different-identification-at-each-finite-test"></a>

**Separate local coefficients.** Allow normalized ratios $C_p\in1+h\mathbb Z_p[[h]]$ on one global line. Each equation $G_p=C_p\phi_p(G_p)$ has a unique normalized local solution since $1-p^d$ is a unit at $p$. A global identification requires the coefficients at each degree to be images of a single integer.

In §176.11 the example is $C_2=q^{-1}$ and $C_p=1$ for odd $p$. Thus $G_2=q$ and $G_p=1$ elsewhere. The exact linear coefficient would have to be both one and zero. Here global expansions of the given multipliers also allow (176.19), which gives $E_{2,3}=q^2$.

At a root of order $p^j$, the value $q^z$ depends only on the residue of $z$ modulo $p^j$. For a finite set of primes and depths $J_p$, the Chinese remainder theorem supplies $z$ congruent to one modulo $2^{J_2}$ and zero modulo each odd $p^{J_p}$. The table gives least absolute representatives when all prime powers through $N$ are retained.

| $N$ | Period $R_N$ | Odd part of $R_N$ | Exponent $z$ |
|---:|---:|---:|---:|
| 4 | 12 | 3 | $-3$ |
| 5 | 60 | 15 | $-15$ |
| 7 | 420 | 105 | 105 |
| 10 | 2,520 | 315 | 945 |
| 11 | 27,720 | 3,465 | 3,465 |
| 13 | 360,360 | 45,045 | $-135{,}135$ |

Every solution is a nonzero multiple of the odd part of $R_N$, which grows without bound. These compatible residues define an idempotent in $\widehat{\mathbb Z}=\prod_p\mathbb Z_p$, one at two and zero elsewhere. The only ordinary integers satisfying $z^2=z$ are zero and one.

**Finite expansions at division divisors.** For a finite collection of primes take depths $J_p\ge1$ and precisions $e_p\ge1$. Put

$$
W_p=\frac{(1+h)^{p^{J_p}}-1}{h}
=\prod_{j=1}^{J_p}\Phi_{p^j}(1+h).
$$

For any normalized local family we can find $g\in U$ and $b_p\in\mathbb Z_p[[h]]$ with

$$
g-C_p\phi_p(g)=hW_p^{e_p}b_p.
\qquad\text{(176.21)}
$$

At degree $d\ge1$ the new entries $g_d$ and $[h^{d-1}]b_p$ have multipliers $1-p^d$ and $p^{J_pe_p}$. The former is a unit at $p$. Choose $g_d$ by simultaneous congruences modulo $p^{J_pe_p}$, then divide to obtain the local coefficients of $b_p$. Iteration gives exact agreement to the specified finite orders in the regular rings before inverting the divisors.

**Boundedness criterion.** Along nested tests exhausting all primes and depths, a common exact $g$ exists if and only if witnesses in (176.21) can be chosen with each fixed coefficient bounded in ordinary absolute value independently of the test. An exact $g$ supplies the bounds. Conversely, bounded integer coefficients allow a subsequence eventually constant in each degree by successive extraction. For fixed $i$, the coefficient $\binom{p^J}{i+1}$ of $h^i$ in $W_p$ is divisible by $p^{J-v_p(i+1)}$ for sufficiently large $J$. Each fixed coefficient on the right of (176.21) therefore tends to zero $p$-adically. The limiting series solves every comparison exactly.

As in [Addendum 174, §174.4](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html), realization of each finite record and realization of the complete succession have different requirements. Here boundedness in a chosen basis supplies the additional condition. The argument concerns integer coefficients and congruences. It makes no claim about logical undecidability.

<a id="the-determinant-can-erase-the-entire-difference"></a>

**Matrix comparisons.** For square matrices $C_p$ over $\mathbb Z[[h]]$ with $C_p(0)=I$, require (176.7) in the displayed order. The recursion $G=C_p\phi_p(G)$ uses $1-p^d$ on each new entry. As in Appendix A, uniqueness gives one rational matrix $G$. Recursion at each prime gives integrality there, hence global integrality, with constant $I$.

The determinant alone can miss a failure of (176.7). Let $E$ be the two by two matrix with just one nonzero entry, a one in the upper right. For $k\ge1$ put

$$
C_2=I+\big(h^k-\phi_2(h)^k\big)E,\qquad C_p=I\quad(p\ne2).
$$

All determinants equal one. The paths at two and three differ at degree $k$ in the upper right entry by $(1-2^k)(1-3^k)$. The classification in Theorem 176.3 applies to the scalar model with the specified integral expansions. General local coefficients and arbitrary matrices lie outside that classification. The arithmetic space envisaged by Scholze and its differentials remain open.

<a id="finite-verification"></a>

### G. Finite verification

For $N=10$ the recovery calculation used 27,720 starting residues, three adjacent places and 36 pairs per place. It recovered all 2,993,760 readings and found the 32 possible locations of the record in §173.9.

For $N=8$ through 13 the six translation calculations covered 153,594 nonempty selections. They gave 9,528 orbits of full length and six fixed selections.

For $2\le N\le200$ the first nontrivial common factor was located before comparison with the next prime. The calculations also checked 253 polynomial divisions and 279 classes at the first possible failure over the tested prime boundaries. Further checks enumerated the classes at six cutoffs, constructed tables on six primes through degree twelve and tested the failure of extension to seven in §176.10 through the same degree.

<a id="sources-and-scope"></a>

## Sources and canonical connections

1. R²D, [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.7–3.8 and Axiom 4. Recursive replacement and the continuations a boundary must preserve.
2. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md) and [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md). Enclosing priority and one common realization.
3. Addenda [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§170.5–170.8, [171](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md), §§171.7–171.9, and [172](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-172-what-does-multiplication-preserve.md), §§172.5–172.8. Readability, recurrence and multiplication across count boundaries.
4. Addendum [167](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md), §§167.6–167.10. Multiplicity before geometry and the direction of explanation.
5. Josh E. Baker, R²D [Addendum 173](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-173-what-is-a-prime-number.html), §§173.2–173.9. Recovery from the next exterior, the prime gap and the unreadable starting place.
6. Addendum [174](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html), §174.4. A permissible realization for each finite record and a common realization for the whole succession.
7. Josh E. Baker, R²D [Addendum 175](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-175-can-a-count-have-a-height.html), §175.4. The effect of retaining an average in place of the complete set of comparisons.
8. Peter Scholze, [*p-adic geometry*, §9](https://www.math.uni-bonn.de/people/scholze/Rio.pdf) and [discussion of shtukas over the integers](https://mathoverflow.net/questions/518553), December 2026.
9. Alessandro Maria Masullo, [*Arithmetic Deformations of Crystalline Cohomology*](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L32853-L32901), revised December 13, 2026. See [the two types of restriction](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L36130-L36216), [definitions and the limitation of adic extension](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L36218-L36283) and [action of a common basis](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L36428-L36466). Equation (176.7) is an additional condition introduced in this addendum.
10. Keith Conrad, [*Prime Powers Units and Finite Subgroups of $\mathrm{GL}_n(\mathbb Q)$*](https://kconrad.math.uconn.edu/blurbs/gradnumthy/primepowerunitsandGLnQ.pdf), Theorem 1.1 and Appendix A, for cyclicity of the unit groups used in Appendix D.
