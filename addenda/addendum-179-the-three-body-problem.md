---
r2d_id: "addendum-179"
title: "R²D Addendum 179 — The Three-Body Problem"
subtitle: "Multiplicity, Recursive Replacement and the Cost of Prediction"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 179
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

**With two bodies the pair is the entire system. With three bodies every pair leaves one body out.** At three, an exact specification of the pair can leave its next change undetermined.

## 179.1 The definition of a microstate

In Part I the enclosing boundary defines which joint realizations of its peers are compatible. One complete compatible realization is a formal microstate. The boundary classifies realizations it counts together as one macrostate.

Let $N$ count peer bodies. With three peers a formal microstate has three entries,

$$
\mu=(a,b,c).
\qquad\text{(179.1)}
$$

The three entries belong to **one formal microstate**. A pair can be a complete realization at its own boundary. At the boundary of the three it is part of a realization.

Part I, §3.2.2, defines formal transitions $\mu\rightarrow\mu'$. To resolve which peer changed, I move to that peer's boundary. There the change is a readable macrostate transition. After replacement the peer's trajectory remains defined at its own boundary. The enclosing state no longer includes it as an independent coordinate.

## 179.2 The same pair in two enclosures

The multiplicity $W$ belongs to a macrostate $i$ at a specified boundary $B_n$. It counts the compatible realizations that $\pi_n$ assigns to that class.

$$
W_{n,i}=\left|\{\mu\in\mathfrak M_n:\pi_n(\mu)=i\}\right|.
\qquad\text{(179.2)}
$$

Start with all heads. The initial multiplicity is one. Let exactly one coin turn. Count tails at the enclosing boundary and follow the agreement of the same two coins, A and B, in both cases.

| Beginning | Realizations with one tail | $W$ | A and B disagree | A and B agree |
|:---------------|:--------------------------|:-----:|:---------------:|:-------------:|
| HH | TH, HT | 2 | 2 | 0 |
| HHH | THH, HTH, HHT | 3 | 2 | 1 |

In both cases I can predict one tail. In neither can I identify the coin that turns. With two coins either turn breaks the agreement of A and B. With three coins C can turn and leave their agreement intact.

**With two coins, every realization of one tail gives the same answer for the pair. With three coins, the one-tail class admits both answers.**

<a id="one-replacement-at-two-scales"></a><a id="1793-one-replacement-at-two-scales"></a>

## 179.3 Local returns and enclosing parity

Addendum 171 shows how a relationship can return while the marks realizing it change. Take two marks that begin light. They pass through a disagreement and agree again. Both can be light or both can be dark. Either result renews their agreement.

Let each peer complete one such return. I count two ways to renew its agreement, keeping or reversing both original colors. I list only the peers that reversed. I write A for a reversal at A alone, AB for reversals at A and B together, and so on. The word *none* means that every peer has completed its return and all marks have their original colors.

The enclosing boundary now counts even and odd numbers of reversals separately. The odd class includes three reversals together. The one-turn rule of §179.2 excluded that possibility.

| Peers | Even | Odd | Multiplicity of each state |
|:------------|:----------------------|:---------------------|:---------------------------:|
| A, B | None, AB | A, B | 2 |
| A, B, C | None, AB, AC, BC | A, B, C, ABC | 4 |

With two peers, specifying how A and B returned to agreement settles which macrostate is realized. With three, every combination at A and B occurs once in each macrostate.

| Reversals at A and B | Even realization | Odd realization |
|:---------------------------|:-------------------------:|:-------------------------:|
| Neither | None | C |
| A only | AC | A |
| B only | BC | B |
| Both | AB | ABC |

The same table holds for either of the other pairs after exchanging the names. The two macrostates have the same multiplicity. Every pair has exactly the same four possibilities with exactly the same counts. The two macrostates have **no complete realization in common**.

## 179.4 The enclosing occurrence determines compatibility

In the last row A and B have both reversed. In the even class C must return to its original colors. In the odd class C must reverse. The same pair of reversals is compatible with both enclosing classes. The class determines which return at C completes the realization.

In the even state any two peers can reverse together. All three cannot. The reversals AB, BC and CA belong to three different realizations of the even state. Treating the three allowed pairs as independently realizable in the same occurrence would admit ABC, which belongs exclusively to the odd state.

Every peer has returned to agreement in every row. Locally, I can distinguish the ways in which each peer returned. At the enclosing boundary, *none*, AB, AC and BC count as four realizations of one even state. **Recursive replacement occurs in this change of count identity.** The enclosing occurrence determines which combinations of local returns are compatible.

**Three is the first number of peers for which two disjoint classes can agree in every labeled pair count.** A calculation given only these counts receives the same input in both cases. It must fail in at least one.

## 179.5 The relationship that survives replacement

In §179.4 the separate pair counts leave the enclosing class undetermined. In §179.2 we know the enclosing class exactly. Even then, a particular pair can admit more than one reading.

Return to the coins. Among $N$ ways to turn exactly one coin from heads to tails, two break the agreement of A and B. The other $N-2$ preserve it. Three is the first number of coins for which both outcomes occur.

Turn the sole tail back to heads. That closes the cycle. At the midpoint of a three-coin cycle, THH, HTH and HHT count as one state of multiplicity three when I count tails. When I count agreement of A and B, the first two assignments count together and the third counts separately. The same three assignments enter two different classifications.

Repeat the cycle $k$ times, allowing every choice again at each return. Read the pair halfway through each cycle.

With two coins the $2^k$ histories give **one record** for the pair. A and B disagree every time. With three coins the $3^k$ histories give **all $2^k$ records** of agreement and disagreement. At any step C can preserve agreement and either A or B can break it. A record with $j$ disagreements has exactly $2^j$ realizations.

Every cycle begins and ends in the same fully specified state. Every midpoint has one tail. I can predict the entire sequence of tail counts while the relationship between A and B can change at every repetition. The number of histories grows while the multiplicity of the initial state remains one.

## 179.6 The relative motion of two bodies

For an isolated pair, let $\mathbf r=\mathbf x_B-\mathbf x_A$ be the position of B relative to A. With the two masses given, the relative position and velocity suffice to determine the Kepler orbit. The motion of the center of mass can be treated separately.

Add a third body C. Write $\mathbf g_C(\mathbf x)$ for the gravitational acceleration due to C at position $\mathbf x$ at the instant of comparison. Subtracting the Newtonian accelerations gives

$$
\ddot{\mathbf r}=-G(m_A+m_B)\frac{\mathbf r}{|\mathbf r|^3}
+\mathbf g_C(\mathbf x_B)-\mathbf g_C(\mathbf x_A).
\qquad\text{(179.2a)}
$$

The first term gives the entire relative acceleration of an isolated pair. Hold the positions and velocities of A and B fixed. Place C midway between them. Its contribution draws A and B together. Now place C beyond B on the same line. C pulls B more strongly than it pulls A. Its contribution to the relative acceleration reverses direction.

**The pair alone no longer determines its own relative motion.** To calculate the separation of A and B I must account for their relationship to C, even when that separation is the only result I want.

The coin rule permits several continuations of the same complete initial state. The two gravitational examples differ in the position of C. Once I specify all three masses, positions and velocities, the Newtonian equations determine a unique motion over a collision-free interval.

Complete initial data select a motion within a description that already defines trajectories. Greater precision in an enclosing count cannot restore a peer trajectory after replacement. Part IV, §4.39, places this boundary problem before the problem of computation.

## 179.7 The meaning of PSPACE-hard

Ilan Doron-Arad and Elchanan Mossel specify three masses, initial positions and velocities, and a prediction time as rational numbers. Until the first collision, the distance between two bodies can be calculated to any prescribed accuracy.

**PSPACE** means *polynomial space*. It is the class of yes-or-no problems solvable with working memory bounded by a polynomial in the number of input bits. A calculation on $m$ bits might use $m^2$ memory cells and reuse them many times. The number of bodies stays at three. The number of digits specifying their masses and motion can grow even at a fixed prediction time.

**PSPACE-hard** here means that any such problem can be translated in polynomial time into a three-body prediction. Comparing even a coarse estimate of the final separation with a specified threshold settles the original problem. An algorithm whose running time is polynomial in input length for all these predictions would imply $\mathrm{P}{=}\mathrm{PSPACE}$. Whether these classes coincide remains open.

## 179.8 Multiplicity and computation

Return to the eight patterns of reversal at A, B and C. Four are even and four are odd. A response to a pattern can be light or dark. Consider two rules for admitting a pattern and a response together.

| Enclosing rule | Responses per even pattern | Responses per odd pattern | Complete realizations |
|:------------------------|:-----------------:|:-----------------:|:-----------------:|
| Even requires light, odd requires dark | 1 | 1 | 8 |
| Even admits either, odd admits neither | 2 | 0 | 8 |

Both rules give the same multiplicity and the same counts for every pair of entries. Only the first provides *a response for every pattern*. Neither provides *one response that works for all patterns*. This is the distinction in Addendum 178.

At each step I count how many of the two next choices satisfy the remaining requirements. Some steps require both to work. Others require only one. Given a formula for the permitted completions and an unrestricted sequence of these tests, the decision is PSPACE-complete. It belongs to PSPACE and remains PSPACE-hard even at prescribed total multiplicity and pair counts for each number of steps (Appendix D).

## 179.9 Information as an EP projection

In §179.4 I can read the enclosing class from the ways the three peers returned to agreement. To say the peers required that reading to complete their returns would reverse the direction of explanation.

Doron-Arad and Mossel arrange successive gravitational encounters so that the final separation tells me whether a logical statement is true. The alternatives belong to the logical comparison. Each Newtonian instance has one motion. Attributing its organization to information carried by the bodies would be the epiphenomenological (EP) projection error.

**R²D does not define information.** Information is a bottom-up read of top-down replacement.

## Mathematical appendix

### A. The first distinction absent from all pair counts

For a macrostate $i$ let $D_i=\pi_n^{-1}(i)$ be its set of complete formal microstates. For each labeled pair of peers $a,b$ define the count

$$
C^i_{ab}(u,v)=
\left|\{\mu\in D_i:\mu_a=u,\ \mu_b=v\}\right|.
\qquad\text{(179.3)}
$$

Each count is taken within the same enclosing class. These are possible counts. No occurrence frequencies or probabilities enter.

**Proposition 179.1.** For $N\ge 2$, three is the first peer count at which disjoint nonempty classes can have identical counts for every labeled pair.

**Proof.** With two peers the only pair is the full tuple. Its count at $(u,v)$ is one if $(u,v)$ belongs to $D_i$ and zero otherwise. With three binary peers the even and odd classes in §179.3 have count one for every assignment to every pair. Their intersection is empty. $\square$

If the AB and BC assignments belong to the same occurrence, they specify the triple. Separate counts over all possible realizations supply no such pairing.

### B. Uniqueness for three binary peers

**Proposition 179.2.** With three labeled binary peers and one formal realization per admitted triple, the even and odd classes are the only two different sets of realizations with identical counts for all three pairs, up to exchanging the classes.

**Proof.** Write 0 for the original colors and 1 for reversed colors. For sets $D,E\subseteq\{0,1\}^3$ define the difference of their membership functions,

$$
f(a,b,c)=\mathbf 1_D(a,b,c)-\mathbf 1_E(a,b,c).
\qquad\text{(179.4)}
$$

Equality of the AB counts requires $f(a,b,0)+f(a,b,1)=0$. The other two pairs impose the same condition on the other two entries. Changing any one entry therefore reverses the sign of $f$. It follows that

$$
f(a,b,c)=(-1)^{a+b+c}f(0,0,0).
\qquad\text{(179.5)}
$$

If the sets differ, $f(0,0,0)$ must be $1$ or $-1$. Every even triple then belongs to one set alone and every odd triple to the other alone. $\square$

### C. The recursive count of compatible continuations

A Boolean formula $F$ admits or excludes each assignment of $n$ binary choices. Each step has a requirement $Q_j$. Both alternatives must succeed at $\forall$ and at least one must succeed at $\exists$. A choice may depend on earlier choices. Set $V(x)=F(x)$ for a complete assignment $x$. For a beginning $u$ of length $j<n$, define

$$
c(u)=V(u0)+V(u1),\qquad
V(u)=
\begin{cases}
1 & Q_{j+1}=\exists\ \text{and }c(u)\ge1,\\
1 & Q_{j+1}=\forall\ \text{and }c(u)=2,\\
0 & \text{otherwise}.
\end{cases}
\qquad\text{(179.6)}
$$

For example, in §179.8 fix the first two marks. Under the first rule either value of the third mark works with one response. Under the second rule one value works with both responses. Each gives two complete assignments, yet only the first serves both values of the third mark.

The total $W=\sum_x F(x)$ counts all admitted assignments. The count $c(u)$ gives the number of next choices satisfying the remaining requirements, including zero when no continuation works. Induction from the last choice to the first gives the truth of the quantified formula at the empty beginning.

### D. Computational difficulty at equal multiplicity

**Proposition 179.3.** Deciding the result of (179.6) for a Boolean formula and an unrestricted list of quantifiers is PSPACE-complete. This remains true for the following family in which the number of entries fixes both $W$ and all the labeled pair counts.

**Proof.** The true quantified Boolean formula problem is PSPACE-complete. Take any instance $Q_1x_1\cdots Q_nx_n\,F(x)$. Append four binary entries $a,b,c,r$, with $r=0$ for light and $r=1$ for dark in §179.8. Define the new admission rule by

$$
a\oplus b\oplus c=r F(x),
\qquad\text{(179.7)}
$$

where $\oplus$ denotes addition modulo two. Append the requirements $\forall a\,\forall b\,\forall c\,\exists r$ after the original list.

For fixed $x$ with $F(x)=1$, the response must equal the parity of the three marks. Every triple admits a response. For $F(x)=0$, both responses work for even triples and neither works for odd triples. The four appended requirements therefore return exactly $F(x)$. All preceding decisions are preserved. The translation takes polynomial time.

For every $x,r,a,b$, equation (179.7) fixes exactly one $c$. Fix any two entries and their values among the $n+4$ entries. At least one of $a,b,c$ remains free. Set that entry aside. Each assignment to the other $n+1$ free entries fixes the last one uniquely. Thus

$$
W=2^{n+3},\qquad C_{ij}(u,v)=2^{n+1}
\qquad\text{(179.8)}
$$

for every distinct pair $i,j$ and every binary assignment $(u,v)$, independently of $F$.

The calculation uses polynomial space. Evaluate one continuation at a time and reuse its workspace for the next, keeping the current beginning and a partial result at each level. This proves membership in PSPACE. The translation proves hardness. $\square$

**Scope.** The input gives a formula and the ordered requirements. If the complete table were supplied instead, (179.6) could be evaluated in time linear in its number of entries. If only the separate pair counts were supplied, the answer could be undetermined.

Doron-Arad and Mossel give a polynomial-time translation from quantified formulas to gravitational predictions. Applying their translation to (179.7) preserves the decision. The counts in (179.8) belong to the logical construction. The gravitational theorem establishes PSPACE-hardness for prediction.

## Sources and canonical connections

1. Josh E. Baker, R²D, [Part I, §§3.2.1–3, 3.8, 4.8, 5.1–4 and Appendix A, Definitions 1–8, 13 and 17](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md). [Addendum 6, §§5–7](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-006-closure-complete-subordinate-dynamics-occur-before-biological-function.md). Boundary-relative trajectories and replacement.
2. [Part III, §§8.2–3](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iii.md) and [Part IV, §§4.2–3, 4.39–40, 9.32 and 10.64](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iv.md). Orbital recurrence, the many-body problem and the status of information.
3. Addenda [40, §26](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-040-keplerian-closure-occurs-before-gravitational-force.md), [54, §§55–57](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-054-cosmological-state-classification-occurs-before-gravitational-projection.md) and [55, §§28–35](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-055-peer-compatibility-occurs-before-gravitational-interaction.md). Shared gravitational calibration, multiplicity and the Newtonian projection.
4. Addenda [122, §§122.4–5](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), [170, §170.2](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html), [171, §171.1](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-171-what-counts-as-one-replacement.html), [174, §§174.2.1 and 174.7](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-174-what-makes-a-distinction-readable.html) and [178, §§178.2–3 and Appendix A](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-178-information-and-recursive-replacement.html). Compatibility, parity, replacement and the direction of explanation.
5. Ilan Doron-Arad and Elchanan Mossel, [*The Three-Body Problem is Computationally Hard*](https://arxiv.org/abs/2612.22767), arXiv:2612.22767v1, December 14, 2026. See [Theorem 1 and the construction, pp. 3–6](https://arxiv.org/pdf/2612.22767#page=3), the discussion on p. 7, [equation (5), Lemma 1.1 and Figure 4, pp. 9–10](https://arxiv.org/pdf/2612.22767#page=9) and [Corollary F.3, p. 140](https://arxiv.org/pdf/2612.22767#page=140).
6. Eshan Chattopadhyay, [*True Quantified Boolean Formula*](https://www.cs.cornell.edu/courses/cs6810/2026sp/lec7.pdf), Cornell CS 6810, Lecture 7, February 12, 2026, §§1–2. PSPACE-completeness of quantified Boolean formulas.
7. Bryan Weber, [*Relative Motion in the Two-Body Problem*](https://orbital-mechanics.space/the-n-body-problem/two-body-relative-motion/), and Tudat, [*Third-body accelerations*](https://docs.tudat.space/en/stable/user-guide/state-propagation/propagation-setup/translational/third-body-acceleration.html). Relative acceleration in (179.2a).
