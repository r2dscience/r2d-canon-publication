---
r2d_id: "addendum-180"
title: "R²D Addendum 180 — Computation and Recursive Replacement"
subtitle: "Computation as a Bottom-Up Reading of Top-Down Recursive Replacement"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 180
text_status: "authoritative"
review_status: "author_approved"
publication_status: "published"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-19"
revision_date: "2026-12-21"
canon_revision: "2026-09-25"
approval_date: "2026-12-21"
promotion_basis: "explicit_author_authorization_2026-12-21"
---

**Josh E. Baker** · Revised December 21, 2026  
**Status** Author-approved for canon publication

I turn on the stair light by moving the downstairs switch up. Someone upstairs turns it off. I turn it on again by moving the downstairs switch down.

I have moved the same switch in opposite directions to accomplish the same thing.

## 180.1 One use of the light

Either switch can turn the light on. Either can turn it off. In the arrangement I use here, the light is off when the two switches point the same way and on when they point in opposite directions.

I begin with both switches down. I turn the light on and then off. If I use the same switch twice, both switches finish down. If I use one switch at each end of the stairs, both finish up.

In both cases I have restored agreement. Either switch is again available to turn the light on.

**The light has returned to its original state even when both switches have changed position.**

The return to *off* closes one use of the light. When I turn it on and off again, the cycle recurs.

As in Addendum 171, the relationship can return while the marks that realize it change. At the switch boundary I distinguish both down from both up. At the boundary of the light the two arrangements count as one state, *off*, with multiplicity two. **This change in what counts as a state is recursive replacement.**

To follow the switches through successive uses, I write $0$ when both return to their previous positions and $1$ when both reverse. The same distinction applies when I begin with both switches up.

## 180.2 A replacement at the next scale

I use the light three times. At the end of each use the light is off. At the end of the three I compare the positions of the switches with their positions at the beginning.

| Result after three uses | Records of the three returns | Multiplicity |
|:------------------------|:-----------------------------|:------------:|
| Both positions restored | $000,\ 011,\ 101,\ 110$ | 4 |
| Both positions reversed | $001,\ 010,\ 100,\ 111$ | 4 |

In $000$ I used the same switch twice on each occasion. In $011$ I used opposite switches on the last two occasions. The first reversal changed both positions. The second restored them.

I can substitute $011$ for $000$ and begin the next group of three uses with the switches in exactly the same positions. I can make the same substitution with $101$ or $110$.

Each three-digit record describes three completed uses of the light. The enclosing comparison distinguishes an even number of reversals from an odd number. I write $0$ for restoration and $1$ for reversal, just as I did for one use.

**The substitution tests whether two records give the same result. Recursive replacement occurs where the four distinct records in each row count as one result of multiplicity four.** The result preserves the parity of the record and leaves open which of the four records occurred.

## 180.3 The origin of a logical operation

I now use the light nine times. I compare the switch positions at the beginning and end of each group of three uses. I call the three results $A$, $B$ and $C$. I begin with both switches down and require that both finish down.

If $A$ and $B$ each reversed the switches, the two reversals have already restored their positions. Group $C$ must preserve them. If only one of the first two groups reversed the switches, group $C$ must reverse them again.

I can change the enclosing requirement and finish with both switches up. The same first two groups now require the opposite result from the third.

| $A$ | $B$ | $C$ to finish with both down | $C$ to finish with both up |
|:---:|:---:|:---------------------------:|:-------------------------:|
| 0 | 0 | 0 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

The third column gives a $1$ when the inputs differ. This is exclusive OR (XOR). The fourth gives a $1$ when they agree. This is its complement (XNOR). The triples $(A,B,C)$ in the two cases are the even and odd classes of Addendum 179.

The same two inputs give opposite answers in the two columns. I have changed the logical operation by changing what I require of the nine uses. The switches, their connections and the operation of the light are unchanged.

**The enclosing requirement determines which triples of group results are compatible. Reading that relationship from $A$ and $B$ to $C$ gives me a computation.**

## 180.4 The direction of the computation

For a return to both switches down, I can write

$$
C=A\oplus B,\qquad B=A\oplus C,\qquad A=B\oplus C,
\qquad\text{(180.1)}
$$

where $\oplus$ denotes XOR. Any two results determine the third.

If I have recorded the first two groups, I can calculate what the third must accomplish. If I have lost the record of the first group but know the other two and know that the switches returned, I can reconstruct the missing result. The order of the nine uses is the same in both calculations. What I take as input and what I calculate as output have changed.

The table tells me which returns are compatible. To complete a particular return I have to operate the switches.

On each of the first eight occasions I can turn the light off with either switch and still meet the requirement. After I turn the light on for the ninth time, one switch points up and one points down. **I move the switch that points up.**

I have completed the return without keeping a record of the first eight uses.

**Either switch completes the ninth use of the light. Only one restores the positions from which I began the first use.** This is the top-down determination of compatibility in R²D.

## 180.5 What a computer must preserve

A computer can determine the required result of the third group from a record of the first six uses. It can calculate the parity of the first three entries, do the same for the next three and compare the two results.

The first group can be $001$ or $111$. One contains a single reversal and the other contains three. I can substitute either for the other in every calculation of the required third result. Both reverse the switches.

I could also keep just the first entry of each group. This divides the eight records into two classes of four, exactly as parity does. But $000$ and $001$ now fall in the same class. With the second group unchanged, substituting one for the other reverses the required result of the third.

**Parity preserves the distinction the next calculation requires.** Equal multiplicities alone cannot establish that relationship.

In a physical computer, the construction of the device determines which conditions I can set, which changes follow and where I can read the result. A second device can take the place of the first in a larger calculation if it preserves everything the next operation requires. This includes delivering the result in time for that operation.

## 180.6 The cost of prediction

There are 256 different nine-entry records that return both switches to their initial positions. For any number of uses I can test a record for a return by keeping track of whether the number of reversals so far is even or odd.

The number of records grows exponentially. The work of checking one record grows linearly with its length. Recovering the particular record from the final switch positions is impossible. Predicting the final positions from the record is easy.

In the three-body construction of Doron-Arad and Mossel, a gravitational deflection changes the conditions of later encounters. The authors arrange successive encounters so that some effects cancel and others persist. A final deflection separates the cases in which a logical statement is true from those in which it is false. The distance between two bodies gives the answer.

For the light I supplied a record of every use. In the three-body problem I supply the masses, initial positions and velocities, and the prediction time. A short specification can determine an exponentially long sequence of encounters. The task is to predict the final separation from that specification.

The authors establish that this prediction is PSPACE-hard by translating logical problems into three-body predictions. A polynomial-time method for predicting the distance to the specified accuracy in all their instances would give a polynomial-time solution to every decision problem solvable with polynomial working space.

Luke Hutchison distinguishes the reversible motion of the three bodies from the many histories that can leave the same captured pair when the rest of the system is left out of the description. The PSPACE-hard prediction occurs in the reversible case. The difficulty of predicting a separation and the inability to recover a history from a partial observation are separate results.

Addendum 179, Appendix D, gives a family of logical problems in which the number of entries fixes the total multiplicity and all pair counts. The decision remains PSPACE-complete. It depends on which continuations are compatible at each stage and on whether one or both alternatives must admit completion.

## 180.7 The direction of explanation

In his comparison of reversible circuits with physical time evolution, Hutchison writes that “computation is the associative flow of physical time.”

In his construction, circuits with the same number of steps can be described by the same clock rotation. The change of coordinates he uses contains the gates of each circuit in the order in which they act. The rotation alone leaves open which calculation I am reading.

On the stairs, I can watch the light go on and off nine times and still be unable to say whether the switches have returned to their starting positions. Every one of the 512 records gives me the same nine cycles of light. The distinction between restoration and reversal survives in the positions of the switches. It disappears from a record of the light alone.

I can describe the switches as keeping track of parity. I can explain how they do so by tracing the two ways of restoring agreement. To invoke a calculation of parity to explain why the switches return to agreement would reverse that explanation. This is the epiphenomenological (EP) projection error described in Addendum 105.

In Addendum 178 I described information as our reading of the distinctions that survive recursive replacement. Here I have used one of those distinctions in a second comparison. Four different records can give me the same value of $A$. That one result can serve as an input to the next calculation because the enclosing requirement gives all four records the same consequence for $C$ at a given $B$.

R²D takes neither information nor computation as primitive.

**Information is a bottom-up reading of top-down replacement. Computation is a bottom-up reading of top-down recursive replacement.**

## Mathematical appendix

### A. The count at two scales

Count records of restoration and reversal. A record leaves open which switch was used to turn the light on. For a group $u=(u_1,u_2,u_3)$, write

$$
p(u)=(u_1+u_2+u_3)\bmod 2 .
\qquad\text{(180.2)}
$$

Let $u,v,w$ denote the three groups. The prescribed final result $r$ is $0$ for restoration and $1$ for reversal. The compatible records satisfy

$$
p(u)\oplus p(v)\oplus p(w)=r .
\qquad\text{(180.3)}
$$

For each of the four choices of $A=p(u)$ and $B=p(v)$, there are $4\times4=16$ records of the first six uses. Each admits four records of the last three uses, all with $C=r\oplus A\oplus B$. Each row of the table in §180.3 therefore contributes 64 complete records for the specified result, giving $W_r=256$.

For $n\geq1$ uses, changing the last entry pairs each even record with exactly one odd record. Each class has multiplicity $2^{n-1}$. A single running parity suffices to classify every record.

**Finite verification.** With both switches initially down, each of the 512 records occurs 512 times among the $2^{18}=262{,}144$ possible sequences of switch movements. For every choice of the first 17 moves, moving the switch pointing up on the last move restores both starting positions.

<a id="b.-when-one-result-can-replace-a-set-of-realizations"></a><a id="b-when-one-result-can-replace-a-set-of-realizations"></a>

### B. When the input determines the result

Let $D$ be the set of complete realizations admitted by an enclosing condition. Let $i(d)$ be the input reading and $o(d)$ the output reading of a realization $d\in D$. There is a single-valued calculation $f$ on the attained inputs with $o(d)=f(i(d))$ exactly when

$$
i(d)=i(d')\quad\Longrightarrow\quad o(d)=o(d')
\qquad(d,d'\in D).
\qquad\text{(180.4)}
$$

A function gives the same result for the same input. Conversely, if (180.4) holds, choose any realization giving the requested input and take its output. Every other choice gives the same value. To cover a prescribed set of inputs, each must also have an admitted realization.

In (180.3) fix $r$, take $i=(p(u),p(v))$ and $o=p(w)$. All 16 realizations of each input pair give the same required output class. Replacing $p(u)$ by $u_1$ fails (180.4), as the substitution in §180.5 shows.

The criterion establishes a definite result. The procedure for finding it and the work that procedure requires are separate matters.

## Sources and canonical connections

1. R²D Addenda [105, *The Observational Inversion*](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md) and [171, §§171.1–2](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-171-what-counts-as-one-replacement.html). The direction of explanation and the return of agreement.
2. R²D Addenda [178, §§178.1–3 and Appendix A](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-178-information-and-recursive-replacement.html) and [179, §§179.3–4, 179.7–9 and Appendix D](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-179-the-three-body-problem.html). Information, compatibility and the cost of prediction.
3. C. E. Mungan, [*Two Circuits of Switches and Lightbulbs*](https://www.usna.edu/Users/physics/mungan/_files/documents/Scholarship/SwitchBulbCircuits.pdf), U.S. Naval Academy, 2019, circuit 1. Operation of a light from either of two switches.
4. Ilan Doron-Arad and Elchanan Mossel, [*The Three-Body Problem is Computationally Hard*](https://arxiv.org/pdf/2612.22767#page=3), arXiv:2612.22767, Theorem 1 and pp. 3–6. The prediction problem and the construction by successive gravitational encounters.
5. Luke Hutchison, *Octonionic reality* (Paper VI), [reversible circuits and physical time](https://github.com/lukehutch/gr-qc/blob/18acaccbf4967376cb0cff48cd6caa9a60da83c4/06_octonionic_reality/octonionic_reality_full.tex#L330-L372) and [comparison of three-body motion and capture](https://github.com/lukehutch/gr-qc/blob/18acaccbf4967376cb0cff48cd6caa9a60da83c4/06_octonionic_reality/octonionic_reality_full.tex#L1752-L1760). The quotation in §180.7 follows the proof of the circuit equivalence theorem.
