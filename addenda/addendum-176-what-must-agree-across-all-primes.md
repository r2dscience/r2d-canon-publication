---
r2d_id: "addendum-176"
title: "R²D Addendum 176 — What Must Agree Across All Primes?"
subtitle: "Enclosing Compatibility and a Proposed Theory of Absolute Shtukas"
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
revision_date: "2026-12-17"
canon_revision: "2026-09-25"
approval_date: "2026-12-17"
promotion_basis: "explicit_author_authorization_2026-12-17"
---

**Josh E. Baker** · December 17, 2026  
**Status** Author-approved for canon publication

## Abstract

Read every occurrence in a common succession of counts from two through ten. Then read every eleventh occurrence. Both readings traverse all 2,520 positions of the complete relationship. Include the count of eleven. The first reading visits all eleven positions of the new count. The second returns to the same position at every reading.

Can the comparisons through ten already tell us where a common identification of the two readings must fail?

We construct the arithmetic record of a complete block of occurrences. The same polynomial defines the first division in the multiplicative example of a proposed theory of absolute shtukas. In a rank-one model we require both orders of multiplication to carry the same assignment. We ask when one integral change of basis identifies all the comparisons simultaneously.

Let *P* be the first prime greater than the count boundary *N*. Through degree $P-2$ every normalized family in this model admits a common integral identification with the unit family. Through degree $P-1$ there are exactly *P* inequivalent classes. Only one extends to the boundary *P* at that degree.

**One integer gives the size of the first selection that can reveal this difference, the number of classes at that degree and the minimum number of visits in Addendum 173.** The comparison with the visit theorem holds for $N\ge8$.

We determine the multiplicity at every finite degree. We then allow the two orders of comparison to differ and determine which differences can belong to one family across all primes.

## 176.1 The same succession under two readings

At each occurrence *u*, retain its remainder in every count from 2 through *N*. The enclosing relationship specifies which remainders can occur together. For example, the remainder in a count of four determines the remainder in a count of two. All remainders return together after

$$
R_N=\mathrm{lcm}(2,3,\ldots,N)
\qquad\text{(176.1)}
$$

occurrences. There are $R_N$ permissible joint positions. The two readings in the abstract start at zero and proceed by steps of 1 and 11. Since eleven is relatively prime to 2,520, multiplication by eleven permutes the joint positions through ten. The order in which the positions occur distinguishes the readings even at this boundary. An inventory of the positions alone loses that distinction.

For general $N\ge2$, the first prime $P>N$ is the first integer above *N* relatively prime to $R_N$. Every intervening integer has a prime factor already present. Two operations involving *P* will be important. Advancing by *P* permutes the original joint positions. Advancing by $R_N$ preserves the original position and permutes the *P* positions of the new count in a single cycle.

### The visit that carries every pair

In [Addendum 173, §§173.2–173.6](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-173-what-is-a-prime-number.html), a count is marked at remainder zero. Write $D_{a,b}(u)=1$ if exactly one of the counts $a,b$ is marked at *u*, and zero otherwise. Visit the same original position at intervals of $R_N$. The counts $aP$ and $bP$ give

$$
\sum_{k=0}^{P-1} D_{aP,bP}(u+kR_N)=D_{a,b}(u).
\qquad\text{(176.2)}
$$

Exactly one visit has remainder zero modulo *P*. At that visit the marks of $aP$ and $bP$ reproduce those of *a* and *b*. At every other visit neither larger count is marked. **The visit is the same for every pair at the given place.**

Addendum 173 retains the pair agreements at three consecutive places while concealing the starting place. Let $T(N)$ be the least number of visits sufficient for recovery at every start, using pair agreements among counts in a fixed finite exterior. Equation (176.2) gives the upper bound *P*. The two starting places constructed in §173.5 give the matching lower bound for $N\ge8$. We shall compare that result with a second calculation which uses no visit data.

## 176.2 The selection preserved by a complete return

Through ten, a return of 2,520 occurrences advances the count of eleven by one position. Mark any two of those eleven positions and carry both marks through successive returns. The pair occupies eleven distinct arrangements before it repeats. The 55 pairs divide into five families of translates.

Mark ten positions. The one unmarked position visits all eleven places. The eleven possible selections form one family. Finally mark all eleven. Each return permutes the individual positions, yet the complete selection is unchanged at every return.

| Positions selected | Selections | Distinct translates per selection | Selections divided by 11 |
|-------------------:|----------------:|----------------------------------:|---------------------------:|
| 1 | 11 | 11 | 1 |
| 2 | 55 | 11 | 5 |
| 3 | 165 | 11 | 15 |
| 10 | 11 | 11 | 1 |
| 11 | 1 | 1 | $1/11$ |

**Selecting all eleven positions gives the only nonempty selection unchanged by one return.** It still constitutes one selection. The fraction $1/11$ results from retaining the same divisor that measured all the preceding selections.

For general $N\ge2$, the return acts on the *P* positions by $j\mapsto j+R_N$ modulo *P*. Every nonzero power of this translation short of the full return generates the entire cycle. A nonempty selection fixed by such a translation must contain every position. Thus each nonempty proper selection has exactly *P* distinct translates.

Consequently $\binom{P}{s}/P$ counts whole families of translates for $1\le s<P$. For $s=P$ there is one fixed selection, one family and a normalized reading of $1/P$. This change is a consequence of the very return that carried all the comparisons in (176.2).

## 176.3 From a complete block to arithmetic division

Label an occurrence by the number *i* of steps preceding it. Write $q^i$ for that record, with *q* a formal symbol. Concatenation of advances gives $q^i q^j=q^{i+j}$. A block of *a* consecutive positions beginning at zero has record

$$
[a]_q=\sum_{i=0}^{a-1}q^i.
\qquad\text{(176.3)}
$$

Starting the second block after the first gives $[a+b]_q=[a]_q+q^a[b]_q$. Let $\phi_a$ replace *q* by $q^a$. The two assignments of a block of $ab$ occurrences then give

$$
[ab]_q=[a]_q\,\phi_a([b]_q)=[b]_q\,\phi_b([a]_q).
\qquad\text{(176.4)}
$$

Every index of the block has a unique expression $i+aj$, with $0\le i<a$ and $0\le j<b$. Reversing the divisions indexes the same occurrences in another way. For instance, $[2]_q[3]_{q^2}$ and $[3]_q[2]_{q^3}$ contain the same six terms from $1$ to $q^5$, each once. This is the assignment of Addendum 172 with the position of each completion retained.

Put $q=1+h$. The coefficient of $h^d$ in $(1+h)^i$ counts the choices of *d* earlier positions. Include the occurrence at which the choice is read. Each selection of $d+1$ positions has a unique last member, so

$$
[h^d][a]_{1+h}=\sum_{i=0}^{a-1}\binom{i}{d}=\binom{a}{d+1}.
\qquad\text{(176.5)}
$$

The shift by one has a counting origin. Degree ten describes ten preceding positions together with the occurrence at which they are read. Equation (176.5) applies to ordinary blocks. Signed series comparing two blocks need not themselves be counts of selections.

### The arithmetic division in a proposed absolute shtuka

The expression *absolute shtuka* refers here to the proposed arithmetic object over $\mathrm{Spec}(\mathbb Z)$ discussed by Scholze. A concrete candidate gives a setting in which to test what it means to identify all the comparisons at once. We use the multiplicative example in Alessandro Maria Masullo’s *Arithmetic Deformations of Crystalline Cohomology*, Part IV. The definition is provisional. It specifies one underlying module together with comparisons at successive divisions at every prime.

In the [multiplicative example](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L36042-L36085), raising a primitive root of unity of order $p^j$ to the power *p* takes it to the preceding level. A root of order *p* goes to 1. In the coordinate $h=q-1$ the polynomial defining the first division divisor is

$$
t_p=\frac{\phi_p(h)}{h}=\frac{(1+h)^p-1}{h}=[p]_q.
\qquad\text{(176.6)}
$$

The product of $t_p,\phi_p(t_p),\ldots,\phi_p^{j-1}(t_p)$ is $[p^j]_q$. Here the divisor is the locus where $t_p$ vanishes. The polynomial recording a complete block thus defines the first arithmetic division in this example. Its successive replacements supply the higher divisions.

The block identity is elementary. The choice of the multiplicative formal group, the expansion at $q=1$ and the comparison of integral bases specify the arithmetic model in which we now use it.

## 176.4 One identification for the complete family

Take a free line over $S=\mathbb Z[[h]]$. This is a module with one basis element and formal series with integer coefficients as scalars. In Masullo’s adic version a comparison at *p* is an invertible multiplier over $\mathbb Z_p[[h]][1/t_p]$. The ring $\mathbb Z_p$ records compatible residues at every power of *p*. The notation $[1/t_p]$ means that division by $t_p$ is allowed.

For two such systems on a line, divide their multipliers at each prime. The ratio $C_p$ records how the two comparisons differ. One isomorphism of the underlying lines must intertwine the comparisons at every prime.

We restrict the first experiment to families whose comparison ratios $C_a$ lie in $U=1+h\mathbb Z[[h]]$. Elements of *U* have constant term one and integral coefficients, and their reciprocals have the same properties. This gives us a common ring in which to evaluate both orders of comparison.

A change of basis by $g\in U$ multiplies the ratio at *a* by

$$
\delta_a g=\frac{g}{\phi_a(g)}.
$$

A possible constant sign cancels. Two families of ratios represent the same class if their quotient at every *a* is $\delta_a g$ for **one** *g*. In particular $C_a=\delta_a g$ identifies a family with the one whose ratios are all 1. Through degree *k* we require exact equality modulo $h^{k+1}$.

For example, let $g=1+xh+\cdots$. The coefficient of *h* in $\delta_a g$ is $(1-a)x$. A change of basis giving coefficient $-1$ at two must give coefficient $-2$ at three. Separate choices of *x* could give $-1$ at two and zero at three. Even the first coefficient can distinguish the two demands.

When the two orders of multiplication describe the same assignment of occurrences, we require

$$
C_a\,\phi_a(C_b)=C_b\,\phi_b(C_a).
\qquad\text{(176.7)}
$$

The substitutions commute automatically. Equation (176.7) requires agreement of the comparisons carried with them. Masullo’s definition leaves open the question of further compatibility across primes. Here (176.7) is an additional condition on the readings under investigation. Section 176.9 allows the order of the comparisons to remain distinguishable.

Specify the comparisons at primes through *N* and set $C_{ab}=C_a\phi_a(C_b)$ on their products. Equation (176.7) makes this independent of factor order. Equivalently, one may use every $2\le a\le N$ with that product rule. A restricted assignment need not extend to a larger boundary.

### A common rational identification

For any available $a>1$, the equation $G=C_a\phi_a(G)$ with $G(0)=1$ has a unique solution over $\mathbb Q[[h]]$. At degree $d\ge1$ the new coefficient $G_d$ occurs with factor $1-a^d$. All other terms are already known. Fix $a=2$. By (176.7), $C_b\phi_b(G)$ satisfies this same equation with constant 1, hence equals *G*. It follows that

$$
C_a=\delta_a G\quad\text{for every available }a.
\qquad\text{(176.8)}
$$

This proof works unchanged at a finite degree. Multiplying *G* by a member of *U* changes the representative of the class. The original family admits a common integral identification with the unit family precisely when this rational *G* has integer coefficients.

## 176.5 The first possible failure of integral identification

**Theorem 176.1.** Let $N\ge2$ and let *P* be the first prime greater than *N*. For the normalized commuting comparisons of §176.4, there is one class through degree $P-2$. Through degree $P-1$ the classes form a cyclic group of order *P* under multiplication. Only the identity class at this degree extends to the enlarged boundary *P*.

### A return defined by multiplication

For $d\ge1$ put

$$
g_N(d)=\gcd_{2\le a\le N}(a^d-1).
\qquad\text{(176.9)}
$$

This number has a direct interpretation. On a cycle of length *m*, replace the reading *i* by $ai$ modulo *m*. Repeat the same replacement *d* times. Every position returns, for every available choice of *a*, exactly when *m* divides every $a^d-1$. The largest such length is $g_N(d)$. It is relatively prime to $R_N$. A prime common to both would occur among the available multipliers and would fail its own return condition.

Suppose *G* is integral through degree $d-1$. Multiply by an integral unit to remove the lower nonconstant terms and write *x* for the resulting coefficient at degree *d*. The coefficient at degree *d* in $\delta_a G$ is now $(1-a^d)x$. The remaining freedom in an integral basis adds any integer to *x*. Thus the first possible fractional part belongs to the group

$$
\frac{1}{g_N(d)}\mathbb Z\big/\mathbb Z.
\qquad\text{(176.10)}
$$

Every such value works at that degree, by taking $G=1+xh^d$ modulo $h^{d+1}$. Multiplication adds the fractional parts. The same multiplier $a^d$ appears in the cycle and in the coefficient calculation because $\phi_a(h)=ah+\cdots$.

### The first nontrivial cycle

If a prime *r* divides $g_N(d)$, then $r>N$. Otherwise the comparison $a=r$ excludes it. Every positive integer below *P* factors over the available primes. Consequently $1,\ldots,P-1$ are distinct roots of $X^d-1$ modulo *r*. This requires $d\ge P-1$.

At $d=P-1$, multiplication by any *a* from 2 through *N* permutes the nonzero residues modulo *P*. Multiplying those residues together and cancelling their product gives $a^{P-1}\equiv1\pmod P$. Thus *P* divides $g_N(P-1)$. A larger prime divisor *r* would supply the additional root $-1$ distinct from the preceding $P-1$ residues, since $P-1$ is even. This exceeds the degree. The factor $P^2$ is excluded as well. Multiplicativity would require $(P-1)^{P-1}$ to equal 1 modulo $P^2$, whereas

$$
(P-1)^{P-1}=(1-P)^{P-1}\equiv 1+P\pmod{P^2}.
$$

We have proved

$$
g_N(d)=1\quad(1\le d<P-1),\qquad g_N(P-1)=P.
\qquad\text{(176.11)}
$$

Equation (176.10) now gives the class count. When the comparison $a=P$ is admitted, $1-P^{P-1}$ is a unit modulo *P*. Only the zero fractional part survives. The identity family supplies its extension. This proves Theorem 176.1 at the stated resolution.

## 176.6 The complete selection supplies the first fraction

Compare the ordinary block with the block obtained by advancing *P* occurrences at a time. Their respective records are

$$
[a]_q=1+q+\cdots+q^{a-1},\qquad
[a]_{q^P}=1+q^P+\cdots+q^{(a-1)P}.
$$

For every $a\le N$ the second ordering visits every residue of the first. At the new count $a=P$ its positions coincide modulo *P*.

Consider the complete block of length *P* in the unit of its total multiplicity,

$$
B_P=\frac{[P]_q}{P}
=\sum_{d=0}^{P-1}\frac{\binom{P}{d+1}}{P}h^d.
\qquad\text{(176.12)}
$$

The division by *P* makes the constant term 1. Section 176.2 explains the resulting coefficients. Up to degree $P-2$ each counts the families of translates of a nonempty proper selection. The complete selection contributes $1/P$ at degree $P-1$. Both ways of assigning the $aP$ positions in (176.4) give

$$
\frac{[a]_q}{[a]_{q^P}}
=\frac{[P]_q}{[P]_{q^a}}
=\delta_a B_P.
\qquad\text{(176.13)}
$$

Since *a* and *P* are coprime, raising to the power *a* permutes the primitive roots of order *P*. Consequently $[P]_q$ divides $[P]_{q^a}$ in $\mathbb Z[q]$. The quotient has value 1 at $q=1$, so its reciprocal in (176.13) is in *U*. At an observed prime *p*, the ordinary block $[p]_q=t_p$ is invertible in the adic ring with $t_p$ inverted. Its ratio to the other block is an integral unit. Both blocks therefore give admissible comparisons there.

For $P=11$ the forced common rational change of basis is

$$
B_{11}=1+5h+15h^2+30h^3+42h^4+42h^5+
30h^6+15h^7+5h^8+h^9+\frac{h^{10}}{11}.
$$

The coefficient 5 counts the five families of pairs under the common return. The coefficient of $h^9$ counts the one family of selections missing a single position. The coefficient of $h^{10}$ records what happens when no position is missing.

The raw records differ much earlier. For $a=2$, the linear coefficients of $1+q$ and $1+q^{11}$ are 1 and 11. Through degree nine one integral change of basis identifies the two readings simultaneously for every *a* from two through ten. At degree ten the required coefficient of that change of basis is fractional. This is what fails for the first time.

**All classes occur.** Take $P-1$ independent labeled copies of an *a*-position block. Give the first *j* copies the ordinary reading and the others the stride-*P* reading. The record with additive exponents is

$$
L_{a,j}=[a]_q^j[a]_{q^P}^{P-1-j},\qquad 0\le j<P.
$$

Both readings obey the multiplication rule (176.4). Every coefficient in *q* counts choices with nonnegative integer multiplicity. Every total is $a^{P-1}$. The ratio to $L_{a,0}$ is $\delta_a(B_P^j)$. Its rational identification is $B_P^j$. At degree $P-1$ one factor can contribute its last coefficient and all others their constants. All other contributions are integral. The fractional part is therefore $j/P$. Thus every class of Theorem 176.1 is realized by a pair of positive records. The comparison ratios may have signed coefficients.

At $a=P$ evaluate at a primitive root of unity of order $P^2$ in a *P*-adic field containing that root. Then $[P]_{q^P}=0$ while $t_P=[P]_q$ is nonzero. Inverting $t_P$ therefore leaves $[P]_{q^P}$ noninvertible. The extension statement in Theorem 176.1 concerns the normalized classes at the specified degree.

## 176.7 The visit, the selection and the class

Define the first degree permitting more than one class by

$$
D(N)=\min\{d\ge1:g_N(d)>1\}.
$$

The definition uses only successive multiplications of the available counts. Combining the visit theorem of Addendum 173, equation (173.3), with (176.5) and (176.11) gives

$$
\boxed{T(N)=D(N)+1=g_N(D(N))=P,\qquad N\ge8.}
\qquad\text{(176.14)}
$$

| Counts through $N$ | Visits $T(N)$ | First degree $D(N)$ | Positions selected | Classes at that degree |
|------------------:|---------------:|-------------------:|-------------------:|------------------------:|
| 8–10 | 11 | 10 | 11 | 11 |
| 11–12 | 13 | 12 | 13 | 13 |
| 13–16 | 17 | 16 | 17 | 17 |
| 17–18 | 19 | 18 | 19 | 19 |

We can now specify how visits correspond to classes. With the orientation of (176.13), assign position *j* modulo *P* to the class represented by the family $(\delta_a B_P^j)_a$. Its fractional coefficient in the rational identification is $j/P$ modulo integers. This is an isomorphism of cyclic groups once the generator is chosen.

At visit *k*, use the position $j=u+kR_N$ modulo *P*. The visit carrying every pair in (176.2) is precisely the one assigned to the identity class. One return adds $R_N/P$ modulo integers to the fractional coefficient. Since $R_N$ is prime to *P*, the return visits every class exactly once before repeating. This correspondence uses the specified generator. Agreement data alone can still conceal the starting place, as the 32 continuations in Addendum 173, §173.9, demonstrate.

The prime gap acquires a further reading. For consecutive primes $p,p'$ with $p\ge3$,

$$
g(p)=p'-p=D(p)-D(p-1).
\qquad\text{(176.15)}
$$

For $p\ge11$ this is also the change in the number of visits in Addendum 173, equation (173.9). For example, admitting thirteen moves the first possible failure of integral identification from degree twelve to degree sixteen. The difference is the prime gap $17-13=4$.

## 176.8 Multiplicity at every resolution

**Theorem 176.2.** Write $A_N(k)$ for the number of commuting normalized integral families through degree *k*, up to one common integral change of basis, with the comparisons through *N*. For every $N\ge2$ and $d\ge1$, each class through degree $d-1$ admits exactly $g_N(d)$ classes above it at degree *d*. Consequently

$$
\boxed{A_N(k)=\prod_{d=1}^{k}\gcd_{2\le a\le N}(a^d-1).}
\qquad\text{(176.16)}
$$

Every such class lifts to full series at the same cutoff. This product counts the successive choices without assuming a decomposition of the group as a direct product.

### Proof of the lifting assertion

Represent each class by the unique rational *G* in (176.8) whose nonconstant coefficients lie in $[0,1)$. Multiplication by an integral unit adds an arbitrary integer to the next coefficient after lower coefficients have been fixed. This gives existence and uniqueness of the representative by induction.

Given a representative through degree $d-1$, set its temporarily unknown coefficient of degree *d* to zero and write $B(a)=[h^d]\delta_a G$. The new coefficient *x* must satisfy

$$
B(a)+(1-a^d)x\in\mathbb Z\qquad(2\le a\le N).
\qquad\text{(176.17)}
$$

Any two solutions differ by an element of $\frac{1}{g_N(d)}\mathbb Z$, by Bézout’s identity. Conversely every such difference preserves (176.17). We must prove the simultaneous existence of *x*. Solving one congruence at a time without that proof would leave the product unjustified.

Work first at one prime *r*, requiring the left side to lie in $\mathbb Z_r$. The functions of *a* appearing at every fixed degree are rational polynomials in *a*, by the binomial expansion of $(1+h)^a$. For the multiplicative semigroup generated by $2,\ldots,N$, lower coefficients remain integral because

$$
\delta_{ab}G=(\delta_aG)\,\phi_a(\delta_bG).
\qquad\text{(176.18)}
$$

**When $r\le N$**, choose *x* to make the degree-*d* coefficient at $a=r$ zero. For any *a*, compare the degree-*d* coefficients of (176.18) for $ra$ and $ar$. All lower terms are integral at *r*. The possibly nonintegral coefficient at *a* is multiplied in the difference by $1-r^d$, an *r*-adic unit. It must therefore be integral at *r*.

**When $r>N$**, the prime *r* is odd. We can work with a single finite modulus. Write $v_r$ for the exponent of *r* in a rational number, with $v_r(0)=+\infty$. Choose $e\ge0$ such that $r^e B(X)$ has coefficients integral at *r*. Set

$$
t=v_r(2^d-1),\qquad m=e+t+1.
$$

The products of the available multipliers modulo $r^m$ form a subgroup of the finite cyclic group of units. Choose an actual product $u>1$ representing a generator. Some positive power of *u* represents 2. If $u^d$ were 1 modulo $r^{t+1}$, then $2^d$ would be 1 there as well. Thus $v_r(u^d-1)\le t$.

Set $x=B(u)/(u^d-1)$. The polynomial $F(X)=B(X)+(1-X^d)x$ vanishes at *u*, and $r^{e+t}F(X)$ has coefficients integral at *r*. The product identity (176.18) and the integrality of the lower degrees imply that $F(u^j)$ is integral at *r* for every positive *j*.

Every available *a* is congruent to some $u^j$ modulo $r^m$. Consequently $F(a)-F(u^j)$ is divisible at *r* by $r^{m-e-t}=r$. This single choice of *x* makes every required coefficient integral at *r*.

**One rational choice.** Only finitely many primes occur in the denominators of the $B(a)$ in (176.17). At the others one may choose zero locally. At the exceptional primes prescribe the local *x* modulo $\mathbb Z_r$. Multiply by a common denominator supported on those primes and apply the ordinary Chinese remainder theorem to the numerator. This gives one rational *x* satisfying every local requirement. A rational number integral at every prime is an integer, so (176.17) holds.

There are exactly $g_N(d)$ representatives in $[0,1)$. Induction proves (176.16) and produces a full series along every successive choice of lifts.

### Seven continuations of one class

At $N=2$ choose the degree-two class represented by $G=1+h^2/3$. To retain one more degree, write $G=1+h^2/3+xh^3$ modulo $h^4$. Substitution of $\phi_2(h)=2h+h^2$ gives

$$
\delta_2 G\equiv 1-h^2-\left(\frac43+7x\right)h^3\pmod{h^4}.
$$

There are seven permissible values in the chosen interval,

$$
x=\frac{2}{21}+\frac{j}{7},\qquad j=0,1,\ldots,6.
$$

The earlier coefficient determines the offset $2/21$. The return at degree three determines the spacing $1/7$. Even here the number of continuations alone would leave their positions undetermined.

### What a larger enclosure excludes

If $M>N$, restriction from *M* to *N* is injective on classes. If two restrictions agree after an integral change of basis, apply that same change at every larger count. Their ratios at 2 now agree. Uniqueness in (176.8) forces their rational identifications, and hence every comparison through *M*, to agree. Thus exactly $A_M(k)$ of the $A_N(k)$ classes extend at that resolution.

| Count boundary | Classes through degree 9 | Through degree 10 | Through degree 12 |
|-------------------:|-----------------------------:|------------------------:|------------------------:|
| 10 | 1 | 11 | 143 |
| 11 | 1 | 1 | 13 |
| 13 | 1 | 1 | 1 |

Through degree twelve at $N=10$, the only factors of (176.16) exceeding one are $g_{10}(10)=11$ and $g_{10}(12)=13$. Thus there are $11\cdot13=143$ classes. Including eleven removes the first factor. Including thirteen removes the second.

**Corollary.** In the normalized model over all primes, agreement of the two orders of comparison is necessary and sufficient for one common integral identification with the unit family.

Necessity follows by substituting $\delta_a g$ into (176.7). For sufficiency fix a degree *k* and take $N\ge k+1$. Equation (176.11) excludes every fractional coefficient through degree *k*. All these finite calculations use the same rational solution determined at two. Every coefficient of that one solution is therefore integral.

## 176.9 When the order of comparison remains readable

Suppose the two orders need not agree. Can their disagreements be freely assigned?

Retain all primes and allow comparisons

$$
C_p=t_p^{s_p}V_p,\qquad s_p\in\mathbb Z,\quad V_p\in U.
$$

Here $s_p$ prescribes the order along the first division divisor. The series $V_p$ has global integer coefficients. This is a restriction on the adic data. For distinct primes $p,b$ form the ratio of the two paths in $\mathbb Q[[h]]$,

$$
E_{p,b}=\frac{C_p\,\phi_p(C_b)}{C_b\,\phi_b(C_p)}
=\frac{\delta_b C_p}{\delta_p C_b}.
\qquad\text{(176.19)}
$$

One common change of basis cancels from the ratio. Since $t_p(q^b)=t_p(q)\Phi_{pb}(q)$, where $\Phi_{pb}$ is the cyclotomic polynomial for primitive roots of order $pb$, the bare powers alone contribute $\Phi_{pb}(q)^{s_b-s_p}$. Its value at $q=1$ is 1. Thus $E_{p,b}\in U$ even when some orders are negative.

**Theorem 176.3.** Prescribe the integer orders $s_p$. A table in *U* indexed by all pairs of primes arises from one family in (176.19) if and only if $E_{p,p}=1$, $E_{b,p}=E_{p,b}^{-1}$ and every triple satisfies

$$
\boxed{\delta_r E_{p,b}\,\delta_p E_{b,r}\,\delta_b E_{r,p}=1.}
\qquad\text{(176.20)}
$$

For the prescribed orders the family is then unique up to one common integral change of basis.

**Proof.** The operators $\delta$ commute on the multiplicative group of series with nonzero constant. Their contributions in (176.20) cancel in pairs. Divide the proposed table by the table of the bare powers $t_p^{s_p}$. It suffices to construct the unit factors $V_p$.

Assume the construction agrees through degree $d-1$. Divide the target table by the current table. Write $e_{p,b}$ for the degree-*d* coefficients of the remaining ratios and put $a_p=1-p^d$. At that degree (176.20) gives

$$
a_r e_{p,b}+a_p e_{b,r}+a_b e_{r,p}=0.
$$

Choose finitely supported integers $v_r$ with $\sum_r v_r a_r=1$. They exist because any prime dividing all $1-p^d$ would fail at its own comparison. In fact primes through $d+1$ suffice by the root count in §176.5. Put $u_p=\sum_r v_r e_{p,r}$. Then

$$
a_bu_p-a_pu_b=e_{p,b}.
$$

Multiplying each $V_p$ by $1+u_ph^d$ gives precisely the missing coefficients simultaneously. The previous degrees are unchanged. Iterating constructs every series. The ratio of two solutions with the same orders belongs to *U* at each prime and satisfies (176.7). The all-prime conclusion of §176.8 supplies a common integral basis change. This proves the theorem.

### A failed triple

Prescribe $E_{2,3}=q$, $E_{2,5}=E_{3,5}=1$. Any two requirements can be met.

| Requirements kept | $C_2$ | $C_3$ | $C_5$ |
|:---------------------------------------|:------------------:|:------------------:|:------------------:|
| (2, 3) and (2, 5) | $1$ | $q$ | $1$ |
| (2, 3) and (3, 5) | $1$ | $q$ | $q^2$ |
| (2, 5) and (3, 5) | $1$ | $1$ | $1$ |

The full prescription would require $\delta_5q=q^{-4}=1$. The third comparison excludes what separate pairs admit. Conversely, in this sector (176.20) settles the question for the entire table. With the complete set of primes present, these triple conditions suffice at every degree.

There is also a useful control on the role of the orders. For bare powers, equality of the two paths requires all the orders to agree. With the unit factors retained, the table $E_{p,b}=1$ is realizable for **every** prescribed order vector. Removing the unit factors can impose a false restriction on the multiplicities.

## 176.10 The comparison supplied by the next exterior

The sufficiency proof at degree *d* uses the availability of enough primes to obtain the integer combination $\sum_r v_ra_r=1$. The following example isolates that requirement.

Retain only the primes 2, 3 and 5, with all prescribed orders zero. Use the normalized block $B_7$ of (176.12) and set

$$
A=B_7-\frac{h^6}{7},\qquad H=\frac{B_7}{A}.
$$

Here $A\in U$ and *H* begins with $1+h^6/7$. Consider the **rational** comparisons $C_2=1$, $C_3=H$, $C_5=1$. They produce the table

$$
E_{2,3}=(\delta_2H)^{-1},\qquad E_{2,5}=1,\qquad E_{3,5}=\delta_5H.
$$

Every entry belongs to *U* by (176.13) and the integrality of *A* and its inverse. The table satisfies the triple condition exactly. Does any family of **integral** comparisons produce it?

All three ratios agree with 1 through degree five. If an integral realization existed, Theorem 176.1 at $N=5$ would let us remove all its lower coefficients with one integral change of basis. Write $u_2,u_3$ for its resulting degree-six coefficients. The coefficient of $h^6$ in $E_{2,3}$ would have to be

$$
(1-3^6)u_2-(1-2^6)u_3=-728u_2+63u_3.
$$

Every such value is divisible by seven. The actual coefficient in $(\delta_2 H)^{-1}$ is $(2^6-1)/7=9$. The integral realization is impossible.

The comparison with seven detects the failure directly. If a table extending these entries satisfied the triples through degree six, the construction in Theorem 176.3 would produce an integral realization through that degree. All primes through $6+1$ would be present. This contradicts the coefficient 9.

**The original triple satisfies its compatibility equation at every degree. No assignment of its comparisons with seven can satisfy the enlarged set of triple conditions through degree six.**

## 176.11 What a finite resolution can conceal

### A distinction first visible at a higher degree

The first possible failure need not be the first actual failure of a particular pair. Let *P* be an omitted prime and $j\ge1$. Put

$$
F_j(h)=\frac{\Phi_{P^j}(1+h)}{P},\qquad d_j=P^{j-1}(P-1).
$$

The numerator is monic of degree $d_j$ and reduces modulo *P* to $h^{d_j}$, by the geometric sum for $\Phi_{P^j}$. Its value at $h=0$ is *P*. Thus $F_j$ has its first fractional coefficient at degree $d_j$. For every *a* relatively prime to *P*, the same divisibility argument as in (176.13) gives $\delta_a F_j\in U$. The additional comparison at *P* fails integrality at degree $d_j$ because $1-P^{d_j}$ is prime to *P*.

This shows that **every prime is necessary** for the conclusion of §176.8. Even if all the other primes are retained, $F_1$ still gives a counterexample at degree $P-1$. More precisely, among nonempty sets of prime comparisons, the guarantee of one integral identification through degree *k* holds for every commuting normalized family exactly when all primes through $k+1$ are present. Sufficiency follows from the root count in §176.5 applied at each degree. Necessity follows by omitting any such prime and using $F_1$.

No fixed finite degree certifies extension of a full family to the missing prime. Even the order *P* of the first class in §176.5 is a statement about the truncated calculation. The polynomial $B_P^m$ has top coefficient $P^{-m}$ for every $m>0$. Its full class therefore has infinite order.

For a fixed omitted prime, the first visible difference can therefore be postponed arbitrarily far. For example, at $P=3$ the following three normalized polynomials all give integral comparison ratios away from three.

| Division order | Degree of first fraction | First fractional coefficient |
|---------------------:|------------------------------------:|----------------------------------------:|
| 3 | 2 | $1/3$ |
| 9 | 6 | $1/3$ |
| 27 | 18 | $1/3$ |

The last example passes the test through degree seventeen even at three. At degree eighteen the coefficient in the additional comparison has fractional part $1/3$.

### A different identification at each finite test

We now allow coefficients in separate local rings, while retaining regular normalized units. Each family already defines an object on one global line. We ask whether it can be identified with the unit object. Let $U_p=1+h\mathbb Z_p[[h]]$. For a family $C_p\in U_p$, (176.8) has a unique normalized solution $G_p\in U_p$ at each prime, since $1-p^d$ is a unit there. A single global identification exists precisely when, for every degree, all these local coefficients are the images of one integer.

Take $C_2=q^{-1}$ and $C_p=1$ for odd primes. The local solutions are $G_2=q$ and $G_p=1$ at odd primes. One global series would have to give its linear coefficient both values 1 and 0. In this example the multipliers also have global expansions, so (176.19) is available and gives $E_{2,3}=q^2$.

Yet at any finite set of prime-power roots, there is one change of basis $q^z$ fitting all the values in that set. At a root of order $p^j$, the value of $q^z$ depends only on *z* modulo $p^j$. For depths $J_p$ it suffices to choose

$$
z\equiv 1\pmod{2^{J_2}},\qquad
z\equiv 0\pmod{p^{J_p}}\quad(p\text{ odd}).
$$

The Chinese remainder theorem always supplies such an integer. Take all prime powers through *N*. Through ten, $z=945$ works modulo 2,520. Through eleven the least absolute value is 3,465. More generally any solution through *N* is a nonzero multiple of the odd part of $R_N$, which grows without bound. The compatible residues define an idempotent in $\widehat{\mathbb Z}=\prod_p\mathbb Z_p$, equal to 1 at two and 0 elsewhere. They satisfy $z^2=z$ at every finite resolution. The only ordinary integers with that property at all resolutions are 0 and 1, and neither satisfies the prescribed residues.

The table gives the least absolute representatives for the exponent in this example. The odd part of $R_N$ requires the same exponent to vanish at all the indicated odd prime powers. Its residue at the largest power of two must remain one.

| Counts through $N$ | Joint period $R_N$ | Odd part of $R_N$ | Exponent $z$ |
|------------------------:|-------------------------:|------------------------:|-----------------------:|
| 4 | 12 | 3 | $-3$ |
| 5 | 60 | 15 | $-15$ |
| 7 | 420 | 105 | 105 |
| 10 | 2,520 | 315 | 945 |
| 11 | 27,720 | 3,465 | 3,465 |
| 13 | 360,360 | 45,045 | $-135{,}135$ |

The witnesses can differ as integers while agreeing on every earlier periodic reading. The next test asks whether keeping more than the values at the roots repairs this failure.

**Finite orders of expansion at the division divisors.** For each selected prime take depth $J_p$ and precision $e_p$ and put

$$
W_p=\frac{(1+h)^{p^{J_p}}-1}{h}
=\prod_{j=1}^{J_p}\Phi_{p^j}(1+h).
$$

For any finite collection of primes and any normalized local family, seek one $g\in U$ and local series $b_p\in\mathbb Z_p[[h]]$ satisfying

$$
g-C_p\phi_p(g)=hW_p^{e_p}b_p.
\qquad\text{(176.21)}
$$

For $J_p,e_p\ge1$ the two new entries at degree $d\ge1$ are $g_d$ and the coefficient of $h^{d-1}$ in $b_p$. Their multipliers are $1-p^d$ and $p^{J_pe_p}$. Choose the integer $g_d$ by simultaneous congruences modulo $p^{J_pe_p}$, since the first multiplier is a unit at *p*. Division determines the next coefficient of each $b_p$. Iteration solves (176.21). This proves exact agreement to every requested finite order at the selected divisors, in the regular rings before puncturing.

A complete germ, an exact coefficient at the origin and a finite reading at a division divisor are different questions. For instance, the two exact linear coefficients at the origin already refute a global identification in the example. The finite tests here concern different data from the truncations at $h=0$ in Theorem 176.1.

**A boundedness criterion.** Along nested finite tests exhausting the primes and depths, one common *g* exists if and only if witnesses to (176.21) can be chosen with each fixed coefficient bounded in ordinary absolute value independently of the test. Sufficiency follows by selecting a subsequence constant successively in each integer coefficient. For fixed *i*, the coefficient $\binom{p^J}{i+1}$ of $W_p$ is divisible by at least $p^{J-v_p(i+1)}$ for sufficiently large *J*, where $v_p$ counts the powers of *p* in an integer. Hence every fixed coefficient of the right side of (176.21) tends to zero *p*-adically. The limiting coefficients give exact equality at every prime. Necessity follows by using the exact *g* throughout. Bounds may depend on degree.

This illustrates the distinction in [Addendum 174, §174.4](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html) between every finite record having a realization and one realization carrying the whole record. Here a bound is a further condition in the chosen basis. The proof uses congruences and bounded integer coefficients. It makes no inference about logical undecidability.

### The determinant can erase the entire difference

The test of agreement with the unit family has a matrix version. Take square matrices $C_p$ with entries in $\mathbb Z[[h]]$ and $C_p(0)=I$. Require the ordered equality in (176.7). The recursion for $G=C_p\phi_p(G)$ uses the scalar $1-p^d$ on each new matrix entry. The uniqueness argument of §176.4 gives one rational matrix *G*, and integrality at its own prime follows at every *p*. Thus *G* is integral, with invertible constant *I*.

Let *E* be the $2\times2$ matrix whose only nonzero entry is 1 in row one, column two. For any $k\ge1$ take

$$
C_2=I+\big(h^k-\phi_2(h)^k\big)E,\qquad
C_p=I\quad(p\ne2).
$$

Every determinant equals 1. The difference of the paths at 2 and 3 first appears in the upper right entry at degree *k*, with coefficient $(1-2^k)(1-3^k)$. Reducing each comparison to a determinant erases the distinction at every degree. The classification by the scalar ratios (176.19) has not been assumed for arbitrary matrices.

## 176.12 Area before radius

Each of the eleven visits in §176.1 preserves the relationship through ten. The visits differ in their positions within the next count. For each original place, one visit carries every pair at that place. Choosing a separate visit for each pair would discard the fact that they belong to a common occurrence.

The same distinction enters arithmetic through the choice of basis. One may ask whether each comparison admits an identification, whether every finite collection of readings admits one, or whether one identification carries the complete family. In §176.11 the family with $C_2=q^{-1}$ passes every finite periodic test. Its first coefficient already excludes a single identification across all primes.

The order of construction is the one used in Addenda 105, 122 and 153. The enclosing relationship specifies which comparisons belong to a single realization. Its multiplicity can then be counted. In Addendum 175, retaining only an average removes a contribution to the height of a reading. Here a common return moves each selected position while leaving the selection of all positions unchanged. The coefficient $1/P$ records the one fixed selection in the unit used for the families of translates.

Increasing the degree and enlarging the enclosure therefore answer different questions. Increasing the degree can distinguish assignments previously identified. Enlarging the enclosure can exclude assignments previously distinguishable. At degree twelve the number of classes falls from 143 to 13 to 1 as the boundary moves from ten to eleven to thirteen.

The arithmetic construction uses a specified multiplicative rule, expansion at $q=1$ and integral changes of basis. General local coefficients at different primes carry no prescribed common rational expansion. The results leave open the construction of the general arithmetic space envisaged by Scholze and its differentials.

**What must agree across all primes is the identification of the underlying relationship.** When the two orders of comparison represent the same assignment, their agreement suffices in the normalized model. When the orders remain distinguishable, the differences themselves must be jointly realizable. For the rank-one families of Theorem 176.3, the condition on every triple is both necessary and sufficient when all primes are included.

## Finite verification

The proofs above apply to the stated ranges. The following independent counts and coefficient calculations test their constructions.

- For $N=10$ the recovery check used all 27,720 starting residues of the joint cycle, three adjacent places and 36 pairs per place. All 2,993,760 pair readings were recovered. The program also found the 32 possible locations of the three-place record in Addendum 173, §173.9.
- For $N=8$ through $13$ the translation check classified 153,594 nonempty selections, counted across the six experiments. It found 9,528 orbits of full length and six fixed selections, one complete selection per experiment.
- For each *N* from 2 through 200 the coefficient calculation located the first nontrivial common factor before testing the next-prime prediction. It also verified 253 polynomial divisions and 279 classes at the first possible failure over the tested prime boundaries.
- The program enumerated the integral comparison classes at six cutoffs. It tested the construction of comparison tables on six primes through degree twelve and checked the failure of extension to seven in §176.10 through the same degree.

## Sources and scope

1. R²D, [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.7–3.8 and Axiom 4. Recursive replacement and the continuations a boundary must preserve.
2. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md) and [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md). Enclosing priority and one common realization.
3. Addenda [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§170.5–170.8, [171](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md), §§171.7–171.9, and [172](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-172-what-does-multiplication-preserve.md), §§172.5–172.8. Readability, recurrence and multiplication across count boundaries.
4. Addendum [167](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md), §§167.6–167.10. Multiplicity before geometry and the direction of explanation.
5. Josh E. Baker, R²D [Addendum 173](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-173-what-is-a-prime-number.html), §§173.2–173.9. Recovery from the next exterior, the prime gap and the unreadable starting place.
6. Addendum [174](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html), §174.4. A permissible realization for each finite record and a common realization for the whole succession.
7. Josh E. Baker, R²D [Addendum 175](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-175-can-a-count-have-a-height.html), *Can a Count Have a Height?*, §175.4. The effect of retaining an average in place of the complete set of comparisons.
8. Peter Scholze, [*p-adic geometry*, §9](https://www.math.uni-bonn.de/people/scholze/Rio.pdf) and [discussion of shtukas over the integers](https://mathoverflow.net/questions/518553), December 2026.
9. Alessandro Maria Masullo, [*Arithmetic Deformations of Crystalline Cohomology*](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L32853-L32901), revised December 13, 2026. See [the two types of restriction](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L36130-L36216), [definitions and the limitation of adic extension](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L36218-L36283) and [action of a common basis](https://github.com/mccorvie/arithmetic-deformations-masullo/blob/faee0894aefb0ac451ca8024b1d67115aa345af6/paper/Arithmetic-Deformations-Complete.tex#L36428-L36466). Equation (176.7) is an additional condition introduced in this addendum.
10. Keith Conrad, [*Prime Powers Units and Finite Subgroups of $\mathrm{GL}_n(\mathbb Q)$*](https://kconrad.math.uconn.edu/blurbs/gradnumthy/primepowerunitsandGLnQ.pdf), Theorem 1.1 and Appendix A, for cyclicity of the unit groups used in §176.8.

Masullo’s provisional construction supplies the distinction between adic and punctured comparisons. The common integral expansion and the requirement in (176.7) specify the first experiment in this addendum. Theorem 176.3 addresses the case in which (176.7) is relaxed.
