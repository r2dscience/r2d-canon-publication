---
r2d_id: "addendum-173"
title: "R²D Addendum 173 — Primes and Enclosing Recurrence"
subtitle: "The Recovery of a Distinction from Larger Counts"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 173
text_status: "authoritative"
review_status: "author_approved"
publication_status: "approved_pending_deployment"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-14"
revision_date: "2026-12-19"
canon_revision: "2026-09-25"
approval_date: "2026-12-19"
promotion_basis: "explicit_author_authorization_2026-12-19"
---

**Josh E. Baker** · Revised December 19, 2026  
**Status** Author-approved for canon publication

**A count greater than one is prime when each of its positions can occur with every joint position of all the smaller counts.** In R²D all these counts refer to one succession of occurrences. That common succession determines which positions can occur together.

<a id="did-two-and-four-agree"></a>

## 173.1 The count of eleven at successive returns through ten

I mark every second occurrence, every third occurrence and so on through every tenth occurrence. All the counts begin at zero. The first time they are all marked again is at 2,520. Every interval of 2,520 brings each count back to the position it occupied at the beginning of the interval.

In the count of eleven, the same interval advances the position by one. There are 229 elevens in 2,520 with one left over. I can therefore observe all eleven positions while returning each time to the same joint position of the counts through ten.

I call each observation a *visit*. **Eleven visits suffice to recover the agreements among the counts through ten from observations of larger counts alone.** Ten visits can leave a difference unresolved for any finite choice of larger counts.

<a id="what-have-we-kept"></a>

## 173.2 The record we recover

At occurrence $u$, the position of a count of length $d$ is the remainder on dividing $u$ by $d$. The count is marked at position zero. Two counts agree when both are marked or both are unmarked. The counts through $N$ return together after

$$
R_N=\mathrm{lcm}(2,3,\ldots,N)
\qquad\text{(173.1)}
$$

occurrences. One visit covers three successive places, $u-1,u,u+1$. Each subsequent visit advances all three by $R_N$. The first observation counts as one visit. Eleven visits span ten returns.

The record to be recovered gives the agreement of every named pair from 2 through $N$ at each of the three places. The three places allow us to recognize a joint return (§173.9). The observations give only the agreements among counts from $N+1$ through a fixed finite limit $M$ at those same places on each visit. The starting position is unknown.

Write $T(N)$ for the least number of consecutive visits that allows recovery at **every starting position** for some fixed choice of $M$.

<a id="why-did-twenty-two-and-forty-four-answer"></a>

## 173.3 The comparison of two and four

The counts of 2 and 4 agree at occurrence 12. Both are marked. At 34 they differ because only 2 is marked. That difference persists at intervals of 2,520. Its effect on the larger counts 22 and 44 becomes readable on the eleventh visit.

| Start | First ten visits to 22 and 44 | Eleventh visit | Marks on that visit |
|:------|:-----------------------------|---------------:|:--------------------|
| 12 | Both unmarked | 25,212 | 22 and 44 |
| 34 | Both unmarked | 25,234 | 22 only |

Both starts leave remainder one on division by eleven. Ten returns bring that remainder to zero. At a multiple of eleven, 22 is marked precisely when 2 is marked, and 44 precisely when 4 is marked. The larger counts then reproduce the original agreement or disagreement.

<a id="can-we-recover-the-whole-relationship-at-once"></a>

## 173.4 One visit carries every pair

Let $P$ be the first prime above $N$. It is the smallest length above $N$ relatively prime to $R_N$. Every intervening length has a prime factor already present in the counts through $N$.

Successive advances by $R_N$ visit all $P$ positions exactly once before repeating. At exactly one of those visits the occurrence is a multiple of $P$. At that visit, for every $a$ from 2 through $N$, the count $aP$ is marked precisely when $a$ is marked. At every other visit all these larger counts are unmarked.

Write $D_{a,b}(u)=1$ when $a$ and $b$ differ at $u$, and zero when they agree. The observations give

$$
\sum_{k=0}^{P-1}D_{aP,bP}(u+kR_N)=D_{a,b}(u).
\qquad\text{(173.2)}
$$

**Every pair at a given place is recovered through the same occurrence.** This is the condition of joint realization developed in Addendum 170. The place immediately before $u$ and the place immediately after it each have their own visit in the same group of $P$. The finite limit $M=NP$ suffices for the entire record.

<a id="what-if-we-let-every-larger-count-answer"></a>

## 173.5 The limit of a shorter observation

The two starts in §173.3 establish a delay for one pair of larger counts. Other starts can produce the same delay for all pairs together, up to any finite limit chosen in advance.

For $N=10$, take two middle places with remainders 4 and 2 on division by 8. The count of 2 is marked at both. The count of 4 is marked only at the first. Both neighboring places are odd. We can choose the two starts so that, for ten visits, every larger count through the specified limit is unmarked in the middle. At each neighboring place the two records can also agree throughout those visits.

Appendix A constructs these two starts for every $N\ge8$ and every finite $M>N$. Even the individual marks outside the original boundary can agree for $P-1$ visits while an original pair differs.

<a id="what-changed-when-eleven-came-inside"></a>

## 173.6 The minimum number of visits

The recovery in §173.4 and the limit in §173.5 give the exact result

$$
T(N)=\min\{p>N\mid p\text{ is prime}\},\qquad N\ge8.
\qquad\text{(173.3)}
$$

| Counts through | Occurrences per return | Visits required |
|:---------------|-----------------------:|----------------:|
| 8 | 840 | 11 |
| 9 or 10 | 2,520 | 11 |
| 11 or 12 | 27,720 | 13 |
| 13 | 360,360 | 17 |

Including eleven in the original relationship changes the interval between visits.

$$
R_{11}=11R_{10}.
\qquad\text{(173.4)}
$$

At intervals of 27,720 the count of eleven remains fixed. At the two starts in §173.3 the counts of 22 and 44 now remain unmarked indefinitely. The counts of 26 and 52 recover the comparison of 2 and 4 in thirteen visits.

For any prime $p\ge11$,

$$
T(p-1)=p=\frac{R_p}{R_{p-1}}.
\qquad\text{(173.5)}
$$

At the smaller boundary, $p$ counts visits. At the larger boundary, it counts the complete returns of the smaller relationship in one enclosing return. Each visit begins one such interval. Completing the last interval restores the joint position at the first visit. This is the common assignment of a multiplier described in Addendum 172.

<a id="what-is-a-prime-number"></a>

## 173.7 Primality as complete compatibility

The usual definition of a prime concerns its factors. The R²D definition concerns the positions permitted together in one occurrence. These definitions agree for every integer greater than one. With $R_1=1$,

$$
n\text{ is prime}\quad\Longleftrightarrow\quad R_n=nR_{n-1},\qquad n\ge2.
\qquad\text{(173.6)}
$$

At any fixed joint position through $n-1$, each return advances the new count by $R_{n-1}$. The number of positions of $n$ visited before the first repeat is

$$
\frac{R_n}{R_{n-1}}=\frac{n}{\gcd(n,R_{n-1})}.
\qquad\text{(173.7)}
$$

A proper divisor greater than one is already among the preceding counts. Its position restricts the new count to positions with that same remainder. A prime shares no such divisor with the preceding counts, so all its positions occur.

| New count | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|:----------|--:|--:|--:|--:|--:|--:|--:|--:|---:|---:|---:|---:|
| Positions | 2 | 3 | 2 | 5 | 1 | 7 | 2 | 3 | 1 | 11 | 1 | 13 |

The preceding relationship must be complete. Each position of 4 occurs with each position of 3. Including 2 fixes the parity of the occurrence. At each of the six joint positions of 2 and 3 only two positions of 4 remain possible. At the other extreme, 12 divides 27,720. A joint position through eleven fixes the position of twelve completely.

<a id="what-does-a-prime-gap-count"></a>

## 173.8 The meaning of a prime gap

A composite count can introduce a new distinction. The return of 360,360 occurrences through thirteen leaves 14 and 15 fixed. It moves 16 by eight places and 17 by eleven.

| Length | Advance per return | Positions visited | Total positions |
|:-------|-------------------:|------------------:|----------------:|
| 14 | 0 | 1 | 14 |
| 15 | 0 | 1 | 15 |
| 16 | 8 | 2 | 16 |
| 17 | 11 | 17 | 17 |

Including sixteen doubles the period. Fourteen of its positions remain unavailable at any one position through thirteen. Seventeen admits every pairing.

For a prime $p$, the gap to the next prime is the distance to the first length that again permits every pairing with the counts through $p$.

$$
g(p)=\min\{k\ge1\mid\gcd(p+k,R_p)=1\}.
\qquad\text{(173.8)}
$$

A composite length meeting this condition would have a smaller prime factor above $p$ already meeting it. The first such length is therefore prime. For $p\ge11$ the same gap measures the increase in visits,

$$
g(p)=T(p)-p=T(p)-T(p-1).
\qquad\text{(173.9)}
$$

Including thirteen raises the requirement from thirteen visits to seventeen. The four boundaries from thirteen through sixteen all require seventeen visits.

<a id="do-we-know-where-we-were"></a>

## 173.9 A recovered record with 32 possible positions

The agreement of every pair at three consecutive places can be known while the distance to the next joint return remains uncertain. Two examples through ten give identical marks.

| Three places | First | Second | Third | Steps from third to return |
|:-------------|:------|:-------|:------|---------------------------:|
| 501, 502, 503 | 3 | 2 | None | 2,017 |
| 2,517, 2,518, 2,519 | 3 | 2 | None | 1 |

Pair agreements suffice to identify the marks here. The count of 2 alternates. Of its two starting assignments, only one gives 3 exactly one mark in three places. Once 2 is assigned, its agreement with every other count fixes all the marks.

There are exactly 32 positions for this record in one return through ten. The respective numbers of choices modulo 8, 9, 5 and 7 give

$$
2\cdot2\cdot2\cdot4=32.
\qquad\text{(173.10)}
$$

Each position has a different distance to the next joint return. That return is recognizable from agreement alone. Two successive unanimous places include an even place where 2 is marked, so every count is marked there. Both neighbors of a joint return are unmarked. Two places before it, 2 and 3 differ. A divided reading followed by two unanimous readings therefore locates the return at the third place.

**The record identifies 32 possible continuations without identifying the one we occupy.** All 32 can give identical observations at every visit, even if we extend the observations to any fixed finite limit. Appendix B gives the count and the reason for this remaining uncertainty.

<a id="what-does-the-riemann-hypothesis-measure"></a><a id="proof-of-what"></a>

## 173.10 The distribution of changes in the recovery count

For $n\ge9$, the required number of visits increases at $n$ exactly when $n$ is prime. Let $J(x)$ count the increases from the boundary 8 through $x$. The four primes through 8 give

$$
J(x)+4=\pi(x),\qquad x\ge8,
\qquad\text{(173.11)}
$$

where $\pi(x)$ counts the primes through $x$. The six increases through 30 occur at 11, 13, 17, 19, 23 and 29. Together with the first four primes these give ten.

The Riemann hypothesis places every nontrivial zero of the zeta function on the line with real part one half. By von Koch’s equivalence, in the present count the hypothesis takes the form

$$
J(x)=\int_2^x\frac{dt}{\log t}-4+O(\sqrt{x}\log x).
\qquad\text{(173.12)}
$$

This estimate concerns the accumulated number of increases. The exact recovery theorem identifies the events being counted. Establishing the stated bound on their distribution remains a separate problem.

<a id="where-did-the-geometry-come-from"></a>

## 173.11 Geometry of the permitted pairs

The counts of 2 and 3 have six joint positions. Including 4 gives twelve occurrences in one return. Both tables locate each occurrence by its position in six and its position in four. The entries are occurrence numbers, beginning at zero.

| Six / Four | 0 | 1 | 2 | 3 |  | Six / Four | 0 | 2 | 1 | 3 |
|:----------:|:-:|:-:|:-:|:-:|:-:|:----------:|:-:|:-:|:-:|:-:|
| 0 | 0 | | 6 | | | 0 | 0 | 6 | | |
| 1 | | 1 | | 7 | | 2 | 8 | 2 | | |
| 2 | 8 | | 2 | | | 4 | 4 | 10 | | |
| 3 | | 9 | | 3 | | 1 | | | 1 | 7 |
| 4 | 4 | | 10 | | | 3 | | | 9 | 3 |
| 5 | | 5 | | 11 | | 5 | | | 5 | 11 |

Position 1 in six requires an odd occurrence. Position 0 in four requires an even one. Their common cell is empty because both readings refer to the same occurrence.

Placing the even positions first on both axes turns the checkerboard into two rectangles. Occurrence 7 still has position 1 in six and position 3 in four. The succession alternates between the rectangles in one cycle of twelve. When we include 5, each of the twelve positions occurs with all five positions of the new count. The resulting table has sixty occupied cells and no blanks.

<a id="have-we-been-counting-backward"></a>

## 173.12 Area before radius

Two independently adjustable dials with six and four positions admit twenty-four pairings. When both start at zero and advance one place at each occurrence, twelve pairings remain possible. The shape of each dial is unchanged. The common advance supplies the relationship that accounts for every occupied cell.

In R²D the enclosing relationship defines the permissible count. We can then represent the count geometrically and measure how it changes as we enlarge the boundary.

**Through ten, eleven measures the visits required to recover the relationship. Through eleven, it measures the complete returns of that same relationship in one enclosing recurrence.**

## Mathematical appendix

### A. Identical observations at two starting positions

Fix $N\ge8$ and any finite $M>N$. Write $q$ for the largest power of 2 through $N$ and $d=q/2$. For each odd prime $r\le M$, write $Q_r$ for its largest power through $M$. Choose the middle places $u$ and $v$ by the following remainders.

| Modulus | At $u$ | At $v$ |
|:--------|:------:|:------:|
| $q$ | $d$ | $d/2$ |
| $Q_r$ for odd $r\le N$ | 1 | 1 |
| $Q_r$ for $N<r\le M$ | $-(P-1)R_N$ | $-(P-1)R_N$ |

The moduli are pairwise coprime, so the Chinese remainder theorem supplies both starts. Since $q\ge8$, both middle places are even and only the first is divisible by $d$. The counts of 2 and $d$ agree at the first place and differ at the second. At both neighboring places all even counts are unmarked. All odd counts through $M$ have identical remainders in the two realizations at corresponding places on every visit.

In the middle, neither position is divisible by $q$ or by any odd prime through $N$. These exclusions persist because $q$ and the old primes divide $R_N$. At visit $k$, numbered from zero, the middle remainder modulo each new prime $r$ is $(k-P+1)R_N$. For $0\le k\le P-2$, the first factor has magnitude between 1 and $P-1$, and $r\ge P$ divides neither factor. Among counts of length at least 2, only powers of 2 below $q$ can be marked in the middle. Every count from $N+1$ through $M$ is therefore unmarked there.

The full exterior records coincide for $P-1$ visits. On visit $P$, if $M\ge dP$, the pair $2P,dP$ distinguishes the starts. Equation (173.2) guarantees recovery of every pair for $M=NP$.

### B. The 32 continuations through ten

For the record in §173.9 the middle place is even and misses 4, leaving two positions modulo 8. The first is divisible by 3 and misses 9, leaving two positions modulo 9. The three places miss both 5 and 7, leaving two and four choices respectively. The marks of 6 and 10 are already determined. The four moduli are pairwise coprime, giving (173.10).

The highest powers 8, 9, 5 and 7 all miss the three places. Every higher power of these primes also misses them at every visit. For a given finite exterior, fix the starting remainder modulo the highest power of each new prime through $M$. These choices are compatible with every one of the 32 original positions by the Chinese remainder theorem. A composite count is marked exactly when each of its prime power factors is marked. Consequently all exterior marks can coincide for all 32 positions throughout the observation.

<a id="references-and-canonical-connections"></a>

## Sources and canonical connections

1. R²D, [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.7–3.8 and Axiom 4. Recursive replacement and the continuations a boundary must preserve.
2. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md) and [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md). Enclosing priority and one common realization.
3. Addenda [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§170.5–170.8, [171](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md), §§171.7–171.9, and [172](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-172-what-does-multiplication-preserve.md), §§172.5–172.8. Readability, recurrence and multiplication across count boundaries.
4. Addendum [167](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md), §§167.6–167.10. Multiplicity before geometry and the direction of explanation.
5. Bernhard Riemann, [On the Number of Primes Less Than a Given Magnitude](https://www.claymath.org/collections/riemanns-1859-manuscript/), 1859. Manuscript and translation, Clay Mathematics Institute.
6. Paul Pollack, [Revisiting Gauss’s analogue of the prime number theorem for polynomials over a finite field](https://www.pollack-math.net/gauss.pdf), introduction, Theorem A. The classical equivalence used in (173.12).
