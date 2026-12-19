---
r2d_id: "addendum-174"
title: "R²D Addendum 174 — The Distinctions a Count Preserves"
subtitle: "Gödel, Incompleteness and the Arithmetic of Enclosing Possibility"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 174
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

**Two counts and one varying reference distinguish a constant zero, a constant one and a reading that varies.** In arithmetic the same calculation identifies the statements the axioms prove. In each case we count the combinations the enclosing relationship permits.

<a id="what-did-they-agree-on"></a>

## 174.1 A constant signal and a varying reference

A detector that stays on throughout an experiment gives me one distinct reading. A detector that stays off also gives me one. The count tells me that the output was constant. It leaves the value of that constant unresolved.

I can distinguish the two conditions by recording a second output. A reference signal switches on and off during the experiment. The second output is on exactly when the detector and the reference are both on.

| Detector | Distinct detector outputs | Distinct reference values | Distinct joint outputs |
|:-------------------|:-----------:|:-----------:|:-----------:|
| Always off | 1 | 2 | 1 |
| Always on | 1 | 2 | 2 |

With the detector off, the joint output stays off. With the detector on, it follows the reference. The two counts in the middle columns are identical in the two experiments. The last count distinguishes them.

I had to make the comparison while I could still pair each detector reading with its reference. Once I have retained only the two separate counts, I have lost that opportunity.

The same relationship applies in arithmetic. A sentence that the axioms leave undecided can serve as the varying reference. With the appropriate joint counts we can identify every sentence the axioms prove. Gödel’s incompleteness theorems help establish why those counts cannot in general be computed.

<a id="the-information-carried-by-a-disagreement"></a>

## 174.2 Recovery of the individual readings

With just two observations I can recover both values of the detector, even when it varies. Denote its output by $P$ and the reference by $R$. Write 1 for on and 0 for off. Let $A$ be the observation with $R=1$ and $B$ the observation with $R=0$. For any binary output $F$, let $d(F)$ be 1 when the two observations differ and 0 when they agree.

Using $\land$ for “and” and $\neg$ for reversal of a binary value gives

$$
A(P)=d(P\land R),\qquad B(P)=d(P\land\neg R).
\qquad\text{(174.1)}
$$

The first joint output is zero at $B$. Any difference between the two observations is therefore due to the value of $P$ at $A$. The second joint output reverses the roles. The reference identifies the observations by its two values. Recovering their order in time would require a further record.

<a id="the-existence-and-the-resolution-of-a-distinction"></a>

### 174.2.1 Realization and resolution

A count of one head after tossing two coins establishes that the coins show different faces. The same count leaves the face of the left coin unresolved.

In Part I the macrostate *one head* has multiplicity two. The two assignments are formal microstates relative to that count. Recording the face of the left coin makes it a readable macrostate at a different boundary. That observation resolves both faces without changing either coin.

<a id="the-129th-possibility"></a>

## 174.3 The joint record

Addendum 170 compares neighbors along two rows of five marks. Each of the eight comparisons records 0 for agreement and 1 for change. Every change reverses the relationship between the rows once. An even total preserves the relationship between the two left ends at the right ends. An odd total reverses it.

Under either rule, any seven entries can be chosen freely. The eighth is fixed by parity. Choosing the leftmost marks and following the changes realizes each permitted record. The two rules each admit 128 records and have none in common.

Let $D$ be 1 for odd total and $R$ the first entry. Write $m(P)$ for the number of distinct values of $P$ across the permitted records. The third row below adds one odd record, $00000001$, to the even family.

| Family | Any seven entries | All eight | $m(D)$ | $m(R)$ | $m(D\land R)$ |
|:-------------------|:-----------:|:-----------:|:------:|:------:|:-----------:|
| Even | 128 | 128 | 1 | 2 | 1 |
| Odd | 128 | 128 | 1 | 2 | 2 |
| Even plus one | 128 | 129 | 2 | 2 | 1 |

The last column distinguishes the first two rules just as it distinguished the two detector settings. In the third family an odd total and a first entry of 1 are each possible. They never occur together. The single odd record begins with 0.

Every seven-entry count misses the additional record. Comparing all eight entries reveals it. The joint comparison shows that its first entry must be 0.

<a id="recovery-from-a-single-reference"></a>

## 174.4 Recovery from one reference

Let $X$ be a nonempty family of permissible realizations. A binary reading $P$ assigns 0 or 1 to each realization. Write $m_X(P)$ for the number of values it takes, abbreviated $m(P)$. A *reference* is any reading $R$ with $m(R)=2$. Each reading has a fixed name and orientation. We can combine readings on the same realization before counting.

**Theorem 174.1.** Given one reference, the counts $m(P)$ and $m(P\land R)$ determine all permissible values of $P$. Applying this rule to finite Boolean combinations determines every permissible finite record.

| Values of $P$ | $m(P)$ | $m(P\land R)$ |
|:------------------|:-------:|:----------------:|
| 0 alone | 1 | 1 |
| 1 alone | 1 | 2 |
| Both | 2 | 1 or 2 |

If $m(P)=2$, both values occur. For a constant $P$, the joint reading is either always zero or identical to $R$. For a specified finite record, combine the readings by “and,” reversing those required to be zero. The record occurs exactly when the resulting value can be 1.

Repeated copies of a record leave these counts unchanged. With only one realization, every count is one and no reference is available. All single records then give identical counts.

<a id="when-does-a-complete-record-follow"></a>

**Infinite records.** All binary sequences together give the same finite records as the sequences with only finitely many ones. Only the larger family admits the sequence of all ones. A family is *closed* if it admits every sequence whose finite restrictions it permits. The finite records determine a closed family completely. In general they determine its closure, the largest family with those finite records.

<a id="the-enclosing-family-in-arithmetic"></a><a id="a-count-of-what-the-axioms-settle"></a>

## 174.5 The family permitted by the axioms

Assume that first-order Peano arithmetic (PA) is consistent. We use classical logic in the countable language of arithmetic. A consistent theory proves no contradiction. A complete theory settles each sentence by proving it or its denial.

A *completion* of a consistent theory $T$ is a consistent, complete, deductively closed extension in the same language. The enclosing family $X_T$ consists of all such completions. A sentence $P$ has value 1 in a completion that contains it and 0 in one that contains its denial. We are determining what the axioms permit. Truth in the intended natural numbers is a separate matter.

A contradiction would use only finitely many axioms. Consequently any set of answers whose finite parts are consistent with $T$ extends to a completion (Appendix A). A sentence holds in every completion exactly when $T$ proves it, written $T\vdash P$.

For any sentence $R$ that $T$ leaves undecided, both values occur. Writing $m_T$ for counts over $X_T$, Theorem 174.1 gives

$$
\boxed{T\vdash P\quad\Longleftrightarrow\quad
m_T(P)=1\ \text{ and }\ m_T(P\land R)=2.}
\qquad\text{(174.2)}
$$

This holds for every consistent incomplete classical theory in this setting. The counts recover all its theorems. They also recover the entire family of completions because that family is closed.

<a id="what-gödelrosser-supplies"></a>

### 174.5.1 The reference supplied by incompleteness

A theory is *effectively axiomatized* if a program can enumerate its axioms. Its proofs can then be enumerated as well. The Gödel–Rosser theorem supplies a sentence $\rho_T$ from an effective presentation of an extension $T$ of PA. If $T$ is consistent, it proves neither $\rho_T$ nor $\neg\rho_T$.

For every sentence $R$, PA proves that exactly one of $R$ and $\neg R$ holds. In each completion exactly one member of the pair receives the value 1. For $R$ equal to $0\ne1$, every completion assigns 1 to $R$. For a Rosser sentence both values of $R$ occur across completions.

**Incompleteness supplies the variation needed for a reference. The reference lets us identify what the axioms settle if we have the counts.**

<a id="when-is-the-129th-record-permissible"></a>

## 174.6 A finite count that depends on arithmetic

The additional record in §174.3 illustrates the difficulty of obtaining an exact count. Pair each even record with every completion of PA. Pair $00000001$ only with completions containing $\neg P$, for a given arithmetic sentence $P$. Count distinct eight-entry records, counting each once regardless of how many completions permit it. Denote the result by $W(P)$.

| Status of $P$ in PA | A completion contains $\neg P$ | $m(D)$ | $W(P)$ |
|:----------------|:----------------------:|:------:|:------:|
| Provable | No | 1 | 128 |
| Refutable | Yes | 2 | 129 |
| Undecided | Yes | 2 | 129 |

**Proposition 174.1.** The extra record supplies a second value of $D$ precisely when PA fails to prove $P$. Thus

$$
W(P)=127+m(D),\qquad
W(P)=128\ \Longleftrightarrow\ \mathrm{PA}\vdash P.
\qquad\text{(174.3)}
$$

No program computes the last binary digit of $W(P)$ for every $P$. That digit would decide provability in PA (Appendix A). There are only 256 candidate records. Counting them from a membership table takes a finite enumeration. The difficulty lies in determining one entry of that table from the enclosing rule.

## 174.7 The multiplicity of continuations

Let $M$ count distinct records of a finite list of binary readings. A further reading extends each record in at least one way. If $B$ records admit both continuations, then

$$
M_{\mathrm{new}}=M+B.
\qquad\text{(174.4)}
$$

In §174.6 only $0000000$ can acquire a second continuation. There is also a systematic way to double the number of records.

**Theorem 174.2.** From any finite list of arithmetic sentences one can effectively construct a single further sentence that splits every record permitted by PA into two. The construction works without first deciding which records are permitted.

Appendix B gives the construction and an example in which all eight readings are arithmetic sentences. We can guarantee a doubling by designing the next reading, yet for an arbitrary reading we cannot always decide whether even one record will split.

<a id="apply-the-criterion-to-one-arithmetic-record"></a>

### 174.7.1 The readability criterion

**Proposition 174.2.** A reading $q$ determines a value $h$ exactly when, for all permissible realizations $x,y$,

$$
\boxed{q(x)=q(y)\quad\Longrightarrow\quad h(x)=h(y).}
\qquad\text{(174.4a)}
$$

Any function of $q$ has this property. Conversely, assign each observed value of $q$ the common value of $h$ on all its realizations. This defines the function. Its computability requires a separate argument.

The coin count determines whether the faces differ. It fails the criterion for the face of the left coin at one head. In arithmetic let $s$ be a permissible finite record and $D_s$ the conjunction of the answers it specifies. The completions giving $s$ are exactly the completions of $\mathrm{PA}+D_s$.

**The record resolves $P$ precisely when the axioms together with that record prove $P$ or prove its denial.** Otherwise both answers extend to completions. Theorem 174.2 supplies one further sentence unresolved on every permissible record of the list.

## 174.8 Computable counts and distinguishable completions

A sequence of sentences is *computable* if a program produces its $i$th sentence from $i$. It *separates* completions if every two distinct completions differ on at least one sentence in the sequence. Let $M(n)$ count the permissible records of its first $n$ answers.

**Theorem 174.3.** If the sequence and $M(n)$ are both computable, every permissible finite record of initial answers extends to a computable infinite answer sequence shared by a continuum of completions. The readings therefore fail to separate all completions.

Repeated use of Theorem 174.2 gives $M(n)=2^n$. Every infinite sequence occurs because every finite part is consistent. Even after specifying zero at every position, a continuum of completions remains. The theorem guarantees such an extension of each finite record. Other infinite sequences may behave differently.

<a id="what-if-the-questions-distinguish-every-completion"></a>

### 174.8.1 Finite recovery in a separating sequence

**Theorem 174.4.** For a computable sequence that separates completions, a program can find, for each sentence $P$, a finite length $n$ and a table giving the value of $P$ on every permissible record of that length. Given $M(n)$ at that one length, the program can also decide whether PA proves $P$. Conversely, decisions about provability in PA suffice to compute every $M(n)$.

Listing every arithmetic sentence in turn gives one such separating sequence. Its exact counts cannot be computable. A table can tell us the answer on a given permissible record while leaving unresolved which records are permissible. Appendix C proves both theorems.

<a id="can-arithmetic-certify-its-own-disagreement"></a>

## 174.9 The limit of internal certification

For a Rosser sentence $R$, PA proves the joint reading rule

$$
((0\ne 1)\land R)\quad\Longleftrightarrow\quad R.
\qquad\text{(174.5)}
$$

Certifying that both values occur requires a further assertion. Write $\mathrm{Pr}(P)$ for the usual arithmetic assertion that a code exists for a PA proof of $P$. The proof predicate takes the code of the sentence as its argument. Independence of $R$ is expressed by

$$
\neg\mathrm{Pr}(R)\land\neg\mathrm{Pr}(\neg R).
$$

**Proposition 174.3.** If PA is consistent, it cannot prove $\neg\mathrm{Pr}(P)$ for any specified sentence $P$ with this proof predicate. In particular it cannot certify the displayed independence assertion.

From a proof of $0=1$ one can construct a proof of $P$. PA verifies this transformation of proof codes. Thus PA proves that $\neg\mathrm{Pr}(P)$ implies $\neg\mathrm{Pr}(0=1)$, its own consistency. Gödel’s second incompleteness theorem excludes a proof of that consistency in PA.

<a id="where-does-the-count-change-status"></a>

In §174.6 take $P$ to be $0=1$. Remove the 129th candidate if a proof of $0=1$ appears. For each given standard bound PA can verify that no proof code through that bound removes the candidate. Its survival through *every* bound is precisely the consistency assertion used in §174.5.

<a id="how-many-ways-are-there-to-be-one"></a><a id="have-we-been-counting-backward"></a>

## 174.10 The enclosing relationship preserved in the count

One number can preserve both channels of an experiment. With the reference on at the first observation and off at the second, write each detector value followed by its reference value. Prefix a 1 to preserve the length. An always-on detector gives the binary numeral $11110$. An always-off detector gives $10100$. The ordering and the rule for reading the number preserve all four values. Counting the distinct detector values alone gives one in both cases.

<a id="how-long-can-a-distinction-remain-unreadable"></a>

A further comparison can recover a distinction when the relationship needed to make it survives. In Addendum 177 the record retains which additions of energy to individual molecules belong to each distribution. With $n$ molecules, total energy $E$ and largest initial energy $L$, the original distribution can be recovered from the nested multiplicities by depth $nL-E$, the first possible equality of all energies. Even for seven molecules no fixed depth suffices over all totals.

In arithmetic a separating sequence likewise resolves each specified sentence after finitely many readings. Determining all permissible record counts would decide provability. Even complete knowledge of the family in (174.2) leaves the reference undecided by the axioms. Adding either permissible answer settles that sentence. Every consistent, effectively axiomatized extension of PA admits a further undecided sentence.

The comparison with physics concerns the criterion for reading a distinction. Any undecided sentence serves as a reference. The arithmetic selects no outermost reference and supplies no physical direction for the open path at the largest enclosure described in Addendum 53.

The detector and the reference had to be compared at the same observation. The arithmetic sentences had to be evaluated in the same completion. In each case the enclosing relationship was already present in the operation that produced the count.

<a id="the-smallest-distinction-and-the-largest-enclosure"></a>

**This is the order R²D calls *area before radius*. The enclosing relationship defines which readings belong together. A count that preserves their pairing can make that relationship readable.**

## Mathematical appendix

<a id="why-finite-compatibility-suffices-here"></a>

### A. Completions and the count in (174.3)

**Extension of finite records.** Any contradiction in a set of sentences uses a finite subset. A proposed set of answers with every finite part consistent with $T$ is therefore consistent with $T$. Enumerate the sentences. At each step include the next sentence or its denial while preserving consistency. Failure of both choices would imply a contradiction already. The union is consistent by the same finite argument. Its deductive closure is a completion. This is the Lindenbaum extension argument. It establishes existence without requiring a program to identify the consistent choice.

If $T$ fails to prove $P$, adjoining $\neg P$ is consistent and gives a completion containing $\neg P$. Conversely every proof in $T$ holds in every completion. This gives the equivalence used in §174.5 and the membership rule in (174.3).

**Undecidability in Proposition 174.1.** A program deciding provability in PA could make the extension choices effectively. Let $A$ be the conjunction of the answers chosen so far, initially a tautology. For the next sentence $Q$, choose its denial if PA proves $\neg(A\land Q)$ and choose $Q$ otherwise. Each step preserves consistency. The program would enumerate axioms for a consistent complete extension of PA, contrary to Gödel–Rosser. The argument also applies to any fixed consistent effectively axiomatized extension of PA.

### B. Simultaneous splitting

**Proof of Theorem 174.2.** Given $Q_1,\ldots,Q_n$, form $D_s$ for every binary string $s$ of length $n$. Use $Q_i$ for 1 and $\neg Q_i$ for 0. The empty conjunction is true. Apply the uniform Rosser construction to each presentation $\mathrm{PA}+D_s$, obtaining $\rho_s$. Set

$$
Q_{n+1}=\bigvee_{s\in\{0,1\}^n}(D_s\land\rho_s).
$$

Each completion satisfies exactly one $D_s$. On its record $Q_{n+1}$ agrees with $\rho_s$. Each permissible $s$ gives a consistent theory, so both answers extend to completions. An inconsistent case occurs in no completion. Thus $B=M$ in (174.4).

<a id="eight-arithmetic-questions"></a>

**Eight arithmetic readings.** Starting with the empty list, repeat the construction seven times. Every seven-entry record occurs. Let $D_0$ specify seven zeros, $S=\mathrm{PA}+D_0$ and $O$ assert an odd total among the first seven entries. For an arbitrary $P$ construct a Rosser sentence $\rho$ for $S+\neg P$ and set

$$
Q_8=O\lor(D_0\land\neg P\land\rho).
$$

Away from seven zeros, the eighth answer makes the total even. At seven zeros it must be zero if $S\vdash P$. Otherwise $S+\neg P$ is consistent and permits both values of $\rho$. There are 128 or 129 records. Here the count tests provability in the fixed theory $S$. Equation (174.3) tests provability in PA itself.

### C. Infinite answer sequences

**Proof of Theorem 174.3.** For a given length $n$, list all binary strings of that length. Enumerate PA proofs and remove $s$ when a proof of $\neg D_s$ appears. Exactly the impossible records have such proofs. Stop when $M(n)$ strings remain. This determines the permissible records.

Starting from a given permissible prefix, append 0 if that extension survives the next test and 1 otherwise. Every prefix has an extension. The resulting sequence is computable. Add its answers to PA as axioms. The resulting theory is effectively axiomatized and consistent since a contradiction would already use a finite prefix.

Construct a Rosser sentence for this theory and extend the theory separately by each answer. Continue at each finite stage with the resulting consistent effective extensions. Every infinite branch extends to a completion by Appendix A. Distinct branches disagree at their first fork. This gives at least $2^{\aleph_0}$ completions sharing the original sequence of answers. There are at most that many sets of arithmetic sentences. The same argument applies to any computable permissible sequence, including the all-zero sequence in §174.8.

**Proof of Theorem 174.4.** Call a prefix ambiguous if it permits both answers to $P$. Its shorter prefixes are also ambiguous. If arbitrarily long ambiguous prefixes exist, choose at each step a child with arbitrarily long ambiguous extensions. At least one of the two children must have this property. The resulting sequence is consistent both with $P$ and with $\neg P$ at every finite length. Appendix A gives two completions agreeing on all the readings and differing on $P$, contrary to separation.

At some finite length every permissible string therefore settles $P$. For each string $s$ at a given length search for a proof of $P$ or $\neg P$ from $\mathrm{PA}+D_s$. Enter the first answer proved. On an impossible string both are provable. Run the searches for all lengths in parallel, giving each a turn. Eventually one table fills. Its entries are correct on every permissible string.

Given $M(n)$ at that length, remove impossible strings by the procedure of Theorem 174.3. PA proves $P$ exactly when all remaining entries are 1. Conversely, given decisions about provability, count the length-$n$ strings for which PA fails to prove $\neg D_s$. This yields $M(n)$.

<a id="verification-and-sources"></a><a id="what-was-checked"></a><a id="two-checks-on-the-totals"></a>

### D. Finite verification

Three binary places admit eight records, 255 nonempty families and 256 binary readings specified by their truth tables. Combinations are evaluated on each record before distinct outputs are counted.

| Calculation | Result |
|:------------------------------------------|:--------------------------------------|
| Two records and a separating reference | 917,504 recoveries by (174.1) |
| Four coin arrangements, 15 partitions, 16 readings | 94 readable, 146 unresolved |
| Two rows of five marks | 1,024 inputs, four per change record |
| Projections of the three families in §174.3 | Equal on all 255 proper subsets |
| Subset parity with either labeling | Equal counts in all 512 tests |
| Families of three-entry records | 247 identified, eight singletons indistinguishable |
| Family, varying reference and reading | 13,483,520 tests of Theorem 174.1 |
| Projection followed by another reading | 522,240 tests of (174.4) |

For every proper nonempty subset of the eight entries, flipping one selected and one unselected entry preserves total parity and reverses the subset parity. The empty and full subsets give one value each within either parity family.

Grouping the four coin arrangements into $k$ classes makes exactly $2^k$ readings possible as functions of those classes. For $k=1,2,3,4$ there are respectively $1,7,6,1$ partitions. The total is $2+28+48+16=94$.

A family of $k$ three-entry records admits $256-2\cdot 2^{8-k}$ varying references. The excluded readings are constant on the family and arbitrary outside it. Summing over all nonempty families gives 52,670 choices of family and reference. Testing all 256 readings gives 13,483,520 comparisons.

<a id="mathematical-sources"></a><a id="r²d-sources"></a>

## Sources and canonical connections

1. Kurt Gödel, [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692), *Monatshefte für Mathematik und Physik* 38 (1931), 173–198.
2. J. Barkley Rosser, [Extensions of some theorems of Gödel and Church](https://doi.org/10.2307/2269028), *Journal of Symbolic Logic* 1 (1936), 87–91. The consistency hypothesis used in §174.5.1.
3. Andrzej Mostowski, [A generalization of the incompleteness theorem](https://doi.org/10.4064/fm-49-2-205-232), *Fundamenta Mathematicae* 49 (1961), 205–232. Independent arithmetic sentences.
4. [Gödel’s Incompleteness Theorems](https://plato.stanford.edu/entries/goedel-incompleteness/), §§2–3, and [Classical Logic](https://plato.stanford.edu/entries/logic-classical/), Theorem 13, *Stanford Encyclopedia of Philosophy*. The ordinary proof predicate, the second theorem and the Lindenbaum extension lemma.
5. [We’ve been counting backward](https://r2dscience.github.io/r2d-canon-publication/introduction/) and [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.2.1–3.2.3. Formal microstates, occurrence and resolution.
6. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), Theorems 1–2, [120](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-120-boundary-owned-identity-and-the-algebra-of-recursive-replacement.md), §120.3, Theorem 2, [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), §122.7, and [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md), §153.9. Enclosing priority and the information needed to recover a response.
7. Addenda [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§170.1–170.2, [171](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md), §171.7, [172](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-172-what-does-multiplication-preserve.md), §172.5, and [173](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-173-what-is-a-prime-number.md), §§173.1–173.5. The eighth answer, continuity of identity and recovery by a further comparison.
8. Addendum [53](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-053-terminal-nonclosure-occurs-before-cosmological-direction.md), §25. The terminal postulate of R²D.
9. [Addendum 177](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-177-what-did-boltzmann-count.html), §§177.5–177.9. Theorem 177.1 gives finite recovery. Theorem 177.2 establishes the delay before a difference appears.
