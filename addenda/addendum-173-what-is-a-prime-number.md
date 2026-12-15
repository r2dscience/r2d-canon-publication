---
r2d_id: "addendum-173"
title: "R²D Addendum 173 — What Is a Prime Number?"
subtitle: "The Enclosing Recurrence Required to Recover a Distinction"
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
revision_date: "2026-12-14"
canon_revision: "2026-09-25"
approval_date: "2026-12-14"
promotion_basis: "explicit_author_authorization_2026-12-14"
---

**Josh E. Baker** · December 14, 2026  
**Status** Author-approved for canon publication

## 173.1 Did two and four agree?

You have covered my readings of two and four. You will let me compare twenty-two and forty-four.

“Did two and four agree?”

Begin with one succession of occurrences. Mark every second occurrence, every third, every fourth and so on through every tenth. Begin all the counts together at zero. At any one occurrence two counts agree if both have a mark there or if neither does.

At twelve, two and four agree. Both are marked. At thirty-four, they differ. Only two is marked.

Choose one of those two places without telling me which. Every 2,520 occurrences you will be back at the same place in all the counts through ten. Let the counts of twenty-two and forty-four run with them from the common beginning. Tell me only whether those two larger counts agree each time you revisit the chosen place.

| Where you began | First ten visits | Eleventh visit |
|:------------------------------|:---------------------------------:|:--------------------------------:|
| 12 | Agree every time | Agree |
| 34 | Agree every time | Differ |

On the eleventh visit the two possible readings are at 25,212 and 25,234. Both are multiples of 22. Only the first is a multiple of 44.

I can now answer your question about two and four.

You might reasonably object that I chose twenty-two and forty-four. Give me different counts and perhaps I could have answered sooner.

Now choose any place in the succession. Give me as many larger counts as I like. Let me compare every one with every other. Let me look one occurrence before and one occurrence after the chosen place as well.

> Can I always recover the distinction in fewer than eleven visits?

## 173.2 What have we kept?

Keep one common succession. The enclosing relationship specifies which marks can occur together. Once a place in the succession has been chosen, every count has its place. We cannot move one of the marks to make it agree with another.

Let the original counts run from 2 through $N$. A position in a count of length $d$ is the remainder on division by $d$. A mark appears at position zero. The first positive number of occurrences that returns all the counts together is

$$
R_N=\mathrm{lcm}(2,3,\ldots,N).
\qquad\text{(173.1)}
$$

The least common multiple measures one return of the relationship we have already specified.

At three consecutive places, record which pairs of original counts agree. Three places will let us recognize the arrival at a joint return, as we will see in §173.9. Retain the names of the pairs and the order of the three places. Cover the original record. We keep the interval between visits, $R_N$, but lose our place within it.

Choose any finite larger boundary $M$. At each visit we may ask only which pairs of counts from $N+1$ through $M$ agree at those same three places. We have no readings between visits. All visits belong to one uninterrupted succession.

Write $T(N)$ for the least number of consecutive visits that lets us recover the original agreement record for **every starting place** using one fixed finite exterior. The first observation counts as one visit. Eleven visits span ten returns.

We have defined the experiment without specifying a prime number.

## 173.3 Why did twenty-two and forty-four answer?

At every place that is a multiple of eleven, twenty-two is marked precisely when two is marked. Forty-four is marked precisely when four is marked. At every other place twenty-two and forty-four are both unmarked.

Divide 2,520 by eleven. We have 229 whole groups and one occurrence left over. Each return through ten advances the count of eleven by that one place. In eleven visits we encounter every position in the count of eleven exactly once.

At one of those visits the comparison of twenty-two and forty-four reproduces the comparison of two and four. At the other ten visits the larger counts agree.

**A difference occurs once if the original counts differed. If they agreed, the difference never occurs.**

## 173.4 Can we recover the whole relationship at once?

What did we require of eleven? At successive returns of the smaller relationship, we had to visit every position in the count of eleven before visiting any position twice.

For a count of length $m$, this happens exactly when $m$ and $R_N$ share no factor greater than one. If they share a factor, adding $R_N$ preserves the remainder on division by that factor. Some positions can never be visited.

Which is the first length above $N$ with this freedom? Let $P$ be the first prime above $N$. Every integer strictly between $N$ and $P$ has a prime factor already present in $R_N$. The prime $P$ shares no such factor with $R_N$. Two visits can coincide in the count of $P$ only if the number of returns between them is a multiple of $P$.

Take any two original counts $a$ and $b$. At a place $u$, write $D_{a,b}(u)=1$ if they differ and zero if they agree. Compare the two larger counts $aP$ and $bP$ over $P$ visits. Then

$$
\sum_{k=0}^{P-1} D_{aP,bP}(u+kR_N)=D_{a,b}(u).
\qquad\text{(173.2)}
$$

Why? Exactly once, $u+kR_N$ is a multiple of $P$. At that visit, $aP$ is marked if and only if $a$ is marked, and the same holds for $bP$ and $b$. At all the other visits both larger counts are unmarked.

Now keep that one visit. Replace $a$ and $b$ with any other pair of original counts. **It is still the same visit.**

At that place the entire pattern of agreements among

$$
2P,3P,\ldots,NP
$$

is the original pattern among

$$
2,3,\ldots,N.
$$

The three successive places are carried at three different visits within the same group of $P$. A boundary through $NP$ therefore suffices.

Addendum 170 asked whether separately readable distinctions could belong to one realization. Here we have recovered every pair at a given place through a common occurrence. We could have counted all the differences correctly and still missed this fact.

> At each place, every pair is recovered at the same visit.

Could several larger counts, each supplying only part of what we need, answer sooner together?

## 173.5 What if we let every larger count answer?

Return to the counts through ten. We are looking for two possible places where two and four give different relationships. This time we are free to choose the places after the outer limit of the comparison has been specified.

Choose two middle places that leave remainders four and two on division by eight. Both places are even. Only the first is a multiple of four. Their neighbors on either side are odd.

Can we arrange for every larger count to give the same readings in both cases for ten visits? We can. Here is the construction for every $N\ge8$.

Let $q$ be the largest power of two through $N$ and put $d=q/2$. For any finite $M>N$, choose two middle places $u$ and $v$ by the following remainders. Use one condition for each indicated odd prime $r$.

| Divide by | At $u$ | At $v$ |
|:-------------------------------------------------------|:--------------------:|:--------------------:|
| The power of two $q$ | $d$ | $d/2$ |
| Largest power of $r$ through $M$, odd $r\le N$ | 1 | 1 |
| Largest power of $r$ through $M$, $N<r\le M$ | $-(P-1)R_N$ | $-(P-1)R_N$ |

The last row uses a negative representative of the remainder. The divisors in the table are powers of different primes. The Chinese remainder theorem guarantees one simultaneous choice for each column.

At every visit both middle places are marked by 2. Only the first is marked by $d$. At the two neighboring places all even counts are unmarked and all odd counts agree between the two realizations.

At the middle, no old odd prime divides either place. Number the first $P-1$ visits from $k=0$ through $P-2$. At visit $k$ the last row becomes $(k-P+1)R_N$ modulo $r$. A new prime $r$ is at least $P$. It divides neither $R_N$ nor the nonzero factor of magnitude less than $P$. Neither place is a multiple of $q$, so no larger power of two can mark it either.

Every count above $N$ through $M$ is therefore unmarked at the middle for all $P-1$ visits. Even the individual exterior readings are identical throughout the three places. The old agreement of 2 with $d$ differs.

On visit $P$ the last row becomes zero modulo $P$ whenever the exterior includes $P$. If it extends through $dP$, then $2P$ and $dP$ agree in the first realization and differ in the second. Through ten, these are precisely twenty-two and forty-four.

For any finite exterior we can conceal the distinction for $P-1$ visits. By (173.2) we can recover every pair in $P$.

## 173.6 What changed when eleven came inside?

**The next prime is the least number of visits that guarantees recovery of the original three-place relationship from the exterior, wherever we begin.**

For the comparison defined in §173.2,

$$
T(N)=\min\lbrace p>N:p\text{ is prime}\rbrace,\qquad N\ge8.
\qquad\text{(173.3)}
$$

| Original counts through | Occurrences in one return | Visits required for recovery |
|:-----------------------------:|---------------------------------:|----------------------------------:|
| 8 | 840 | 11 |
| 9 | 2,520 | 11 |
| 10 | 2,520 | 11 |
| 11 | 27,720 | 13 |
| 12 | 27,720 | 13 |
| 13 | 360,360 | 17 |

Include eleven among the original counts. The eleven visits that allowed us to read the relationship through ten now occupy eleven different places in one return through eleven.

$$
R_{11}=11R_{10}.
\qquad\text{(173.4)}
$$

Visit the same place again after 27,720 occurrences. Where is eleven? Exactly where we left it. Begin at twelve or at thirty-four. Twenty-two and forty-four will now agree on every visit. We can wait as long as we like.

To recover the comparison of two and four we can now use twenty-six and fifty-two. The count of thirteen runs through all thirteen of its positions while the counts through eleven keep returning to the same place.

This gives us two readings of one number. For every prime $p\ge11$,

$$
T(p-1)=p=\frac{R_p}{R_{p-1}}.
\qquad\text{(173.5)}
$$

Read from the smaller boundary, $p$ counts visits. Read from the larger boundary, $p$ counts the complete returns of the smaller relationship carried in one return of the larger.

Each visit begins one whole return. Completing the last return brings us back to the first visit. This is the common assignment that Addendum 172 requires of a multiplier.

Equation (173.3) also gives an operational test. For $n\ge9$, $T(n)>T(n-1)$ holds precisely when $n$ is prime.

**Eleven remains prime. What changes is which relationship eleven can make readable.**

## 173.7 What is a prime number?

Can we say what a prime is without first asking how it can be divided?

Hold the entire count through ten at one of its 2,520 positions. Which positions of eleven can occur there?

All eleven. Choose a different position in the count through ten. Again, all eleven. In one return through eleven, each of the 2,520 positions occurs with each of the eleven positions exactly once.

Try twelve. If the count through eleven is at its origin, can twelve be one place beyond its origin? Two would have to be both at its origin and one place beyond it. In fact, twelve divides 27,720. At any given position through eleven, only one position of twelve is permissible.

**Definition of a prime.** A whole count greater than one is prime when every position of that count is compatible with every position of the **complete preceding relationship**.

Here compatibility asks whether the two positions occur together somewhere in the common succession. The preceding relationship includes every length from 2 through $n-1$. At the beginning, take $R_1=1$.

$$
n\text{ is prime}\quad\Longleftrightarrow\quad R_n=nR_{n-1},\qquad n\ge2.
\qquad\text{(173.6)}
$$

Why must we keep the *complete* preceding relationship? Compare four with three alone. Every position of four occurs with every position of three. Restore two. We now distinguish six positions in the preceding relationship. At each of the six, only two positions of four are possible. Four cannot be prime merely because we have forgotten two.

To prove the equivalence, return to any one position of the preceding count. Each return advances the new count by $R_{n-1}$ places. The first repeated pairing is a joint return. The number of different positions visited before that return is

$$
\frac{R_n}{R_{n-1}}=\frac{n}{\gcd(n,R_{n-1})}.
\qquad\text{(173.7)}
$$

If $n$ has a proper divisor greater than one, that divisor is already among the preceding counts. Both positions must agree on the remainder it assigns. If $n$ is prime, no earlier length contains that factor. All $n$ positions are visited before any repeats. This proves (173.6), including the small primes.

| New count | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|:---------------------------|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|
| Positions permitted | 2 | 3 | 2 | 5 | 1 | 7 | 2 | 3 | 1 | 11 | 1 | 13 |

> Read inward, a prime admits no decomposition into two smaller whole factors. Read across the boundary, it admits every pairing with the preceding relationship.

## 173.8 What does a prime gap count?

Thirteen is followed by seventeen. What happened at fourteen, fifteen and sixteen?

Keep the complete relationship through thirteen fixed. It returns after 360,360 occurrences. At each return, record which positions we can visit in each of the next four counts.

| Count examined | Advance on each return | Positions visited | Total positions |
|:-------------------:|----------------------------:|------------------------:|------------------------:|
| 14 | 0 | 1 | 14 |
| 15 | 0 | 1 | 15 |
| 16 | 8 | 2 | 16 |
| 17 | 11 | 17 | 17 |

Fourteen and fifteen return to the same place. Sixteen alternates between two places eight apart. Seventeen visits every one of its places.

**There is a new distinction at sixteen.** The composite count doubles the period when it is included. Yet at any one place in the preceding relationship, fourteen of its sixteen positions remain unavailable.

Let $p$ be a prime and let $g(p)$ be the distance to the following prime. Begin with the count through $p$. How far must we go before every position of a larger count can again occur with every position through $p$?

$$
g(p)=\min\lbrace k\ge1:\gcd(p+k,R_p)=1\rbrace.
\qquad\text{(173.8)}
$$

The first such length must be prime. If it were composite, one of its prime factors would itself be greater than $p$ and would have met the condition sooner. Conversely, the next prime shares no factor with $R_p$. This gives a count of the gap for every prime.

In the recovery experiment we can read the same gap a second way. By (173.3) and (173.5), for every prime $p\ge11$,

$$
g(p)=T(p)-p=T(p)-T(p-1).
\qquad\text{(173.9)}
$$

We needed thirteen visits through twelve. Include thirteen and we need seventeen visits. Thus $g(13)=17-13=4$. Seventeen remains the required count through thirteen, fourteen, fifteen and sixteen. The gap also counts those four consecutive boundaries.

> A gap counts how far we must go to recover complete freedom of pairing. A new distinction can become permissible within that gap.

## 173.9 Do we know where we were?

Recover all the agreements through ten at three successive places. How soon will the entire relationship return to its origin? The table lists every count marked at each place.

| Places observed | First mark | Second | Third | Steps to joint return |
|:----------------------------|:--------------:|:------------:|:-----------:|---------------------------:|
| 501, 502, 503 | 3 | 2 | None | 2,017 |
| 2,517, 2,518, 2,519 | 3 | 2 | None | 1 |

The marks themselves can be recovered. The count of 2 alternates. Of its two possible starting assignments only one gives the count of 3 exactly one mark in three places. This fixes which side of every agreement pattern carries a mark.

The very next occurrence returns the second realization to its origin. In the first, 504 is divisible by every length through ten except 5 and 10.

This record occurs exactly 32 times in one return through ten. The middle place is even and misses four, leaving two positions in eight. The first place is a multiple of three and misses nine, leaving two positions in nine. Five and seven miss all three places, leaving two positions in five and four in seven. The requirements on six and ten are already satisfied. Since 8, 9, 5 and 7 are pairwise coprime, the choices can be made together.

$$
2\cdot2\cdot2\cdot4=32.
\qquad\text{(173.10)}
$$

Each of the 32 places has a different distance to the next joint return. That return is readable from agreements alone. On two successive occasions of unanimous agreement, one place must be even. At that place 2 is marked, so every count is marked. Immediately before and after a joint return all counts are unmarked. Two places before it, 2 and 3 differ. The sequence *divided, unanimous, unanimous* therefore identifies the arrival at the joint return.

The three-place record admits 32 distinguishable continuations to that return.

Could we identify the original place by reading a still larger exterior at these same visits? The largest powers of the four primes through ten are 8, 9, 5 and 7. All four miss all three places. So do all their higher powers. Those absences persist at every visit.

For any finite exterior, keep the positions of all newly introduced primes and their powers fixed while choosing any of the 32 old positions. The Chinese remainder theorem permits every choice. All composite marks follow from simultaneous marks of their prime power factors. The entire exterior record can therefore be the same for all 32.

> We have recovered the relationship that admits all thirty-two continuations. We can count them without knowing which one we occupy.

## 173.10 What does the Riemann hypothesis measure?

Suppose I give you only the sequence of minimum recovery counts. You have no table of primes. Can you count the primes through thirty?

Begin at eight. Each time the number of visits required for recovery increases, count one. When the requirement goes from thirteen to seventeen, count one. The size of the increase gives the gap. The increase itself tells us we crossed one prime.

Let $J(x)$ count these increases as the original boundary advances from 8 through $x$. Add the four primes already passed, 2, 3, 5 and 7. If $\pi(x)$ counts primes through $x$, we have, for $x\ge8$,

$$
J(x)+4=\pi(x).
\qquad\text{(173.11)}
$$

Through thirty we see six increases, at 11, 13, 17, 19, 23 and 29. Six plus four gives ten primes.

Riemann related the count of primes to the zeros of the zeta function. His hypothesis states that every nontrivial zero has real part one half. Von Koch established an equivalent statement about the error in approximating the count of primes by a smooth integral. In the terms of our experiment that statement is

$$
J(x)=\int_2^x\frac{dt}{\log t}-4+O(\sqrt{x}\log x).
\qquad\text{(173.12)}
$$

The estimate concerns the accumulated number of changes in the recovery requirement. It allows an error bounded, for sufficiently large $x$, by a fixed multiple of the square root of $x$ times its logarithm.

### Proof of what?

We could establish (173.12) and still ask why eleven had anything to do with recovering the agreement of two and four. We can also answer that question completely before making any estimate of the distribution of primes.

In what sense is the R²D account more fundamental? In the order of explanation. We first establish what constitutes one distinction at the boundary. We can then count how often that distinction occurs and ask how far the accumulated count departs from a smooth estimate.

Equations (173.3), (173.6) and (173.9) are exact consequences of the common succession and the specified comparisons. They require no assumption about the zeros of the zeta function. Equation (173.12) expresses the Riemann hypothesis in those counts. The recovery argument alone supplies no bound of that size.

> Before we can understand the significance of a distribution, we must be able to say what is distributed.

## 173.11 Where did the geometry come from?

Take the counts of two and three. They return together in six occurrences. Include four. We now have twelve occurrences in one complete return.

Give each position in six a row and each position in four a column. Enter the number of the occurrence that permits the two positions to be read together. Begin at zero. A blank means that the pairing never occurs.

| Six / Four | 0 | 1 | 2 | 3 |
|:--------------------------:|:----------------:|:----------------:|:----------------:|:----------------:|
| 0 | 0 | | 6 | |
| 1 | | 1 | | 7 |
| 2 | 8 | | 2 | |
| 3 | | 9 | | 3 |
| 4 | 4 | | 10 | |
| 5 | | 5 | | 11 |

A checkerboard. Now put the even positions first along both edges. Follow occurrence seven. In both tables it belongs to position one in six and position three in four.

| Six / Four | 0 | 2 | 1 | 3 |
|:--------------------------:|:----------------:|:----------------:|:----------------:|:----------------:|
| 0 | 0 | 6 | | |
| 2 | 8 | 2 | | |
| 4 | 4 | 10 | | |
| 1 | | | 1 | 7 |
| 3 | | | 9 | 3 |
| 5 | | | 5 | 11 |

Two rectangles. Follow the occurrences in order from zero through eleven and back to zero. The succession passes from one rectangle to the other at every step. It makes one cycle.

Why is the cell for position one in six and position zero in four empty in both tables?

Position one in six requires an odd occurrence. Position zero in four requires an even occurrence. Both counts refer to the **same occurrence**.

Now include five in the complete relationship through four. Each of the twelve positions can occur with each of the five. The next table has sixty entries and no blanks.

**The difference between a prime and a composite count was already present in which places we could fill.**

## 173.12 Have we been counting backward?

A machine can produce a proof we can verify and still leave us wondering what we have learned.

Perhaps the mathematics we can read is a projection of some larger, mysterious geometry. If we could see the whole geometry, would we understand why the smaller relationships take the forms they do?

Return to the blank in the table.

If I give you the checkerboard first, you can search for a larger geometry that explains its alternating pattern. Wrap the six positions around one circle and the four around another. Allow the circles to turn independently and all twenty-four pairings are possible. Start both at zero and advance them one place together at each occurrence. Now you recover exactly the twelve occupied places.

The circles are the same in both constructions. Where did you require them to turn together?

**That is where you put the enclosing relationship back in.**

Geometry can make a relationship visible. The two rectangles let us see the common count of two at a glance. The occurrence numbers preserve the succession even when we rearrange the rows and columns.

**We have been counting backward when we begin with the form taken by the permitted occurrences and ask that form to supply the compatibility that permitted them.**

Area before radius places the complete enclosing relationship first. In this example we can follow the construction in that order all the way from one common succession to the geometry of the count. What appeared mysterious in the geometry follows from the requirement that two readings belong to one occurrence.

Through ten, eleven tells us how many times we must look to be sure we can recover the relationship. Through eleven, it tells us how many complete returns of that relationship belong to one enclosing recurrence.

> We asked whether two and four agreed. Twenty-two and forty-four answered. Eleven tells us what made their answer possible.

## References and canonical connections

1. R²D, [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.7–3.8 and Axiom 4. Recursive replacement and the continuations a boundary must preserve.
2. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md) and [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md). Enclosing priority and one common realization.
3. Addenda [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§170.5–170.8, [171](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md), §§171.7–171.9, and [172](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-172-what-does-multiplication-preserve.md), §§172.5–172.8. Readability, recurrence and multiplication across count boundaries.
4. Addendum [167](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-167-multiplicity-before-geometry.md), §§167.6–167.10. Multiplicity before geometry and the direction of explanation.
5. Bernhard Riemann, [On the Number of Primes Less Than a Given Magnitude](https://www.claymath.org/collections/riemanns-1859-manuscript/), 1859. Manuscript and translation, Clay Mathematics Institute.
6. Paul Pollack, [Revisiting Gauss’s analogue of the prime number theorem for polynomials over a finite field](https://www.pollack-math.net/gauss.pdf), introduction, Theorem A. The classical equivalence used in (173.12).
