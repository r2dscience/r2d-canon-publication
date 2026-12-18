---
r2d_id: "addendum-174"
title: "R²D Addendum 174 — What Makes a Distinction Readable?"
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
revision_date: "2026-12-17"
canon_revision: "2026-09-25"
approval_date: "2026-12-17"
promotion_basis: "explicit_author_authorization_2026-12-17"
---

**Josh E. Baker** · December 17, 2026  
**Status** Author-approved for canon publication

## 174.1 What did they agree on?

Everyone agreed.

I asked a roomful of people a question. Each person wrote yes or no on a slip of paper. You collected the slips and told me how many different answers you received.

One.

I know that everyone agreed. What did they agree on?

Reverse every answer and count again. There is still one answer. Repeat the count as often as you please. A room in which everyone said yes and a room in which everyone said no will give you the same number.

Now ask a question on which the people disagree. Keep each person’s two answers on the same slip. Draw a circle on a slip if both answers are yes. Leave it blank otherwise. Count the different kinds of slips, distinguishing only circles from blanks.

| First answer | Different first answers | Kinds of slips after marking |
|:------------------------------|:------------------------------:|:-----------------------------------:|
| Everyone said no | 1 | 1 |
| Everyone said yes | 1 | 2 |

If everyone said no, every slip is blank. If everyone said yes, the circles and blanks preserve the disagreement on the second question.

**The question they disagreed on made their agreement readable.**

R²D assumes that a distinction exists. What follows from that assumption about our ability to resolve a particular distinction?

The slips give us a way to ask this question of arithmetic. Suppose the axioms leave a sentence undecided. Can the disagreement that arithmetic permits on this one sentence make it possible to identify everything the axioms settle? If it can, what prevents a program from performing the count?

## 174.2 The information carried by a disagreement

Consider two people who have answered a hundred questions. For any question $P$, let $d(P)$ equal 1 if their answers differ and 0 if they agree. We can also ask for the disagreement on combinations evaluated separately on each person’s record. Write $\land$ for “and” and $\neg$ for denial.

Choose a question $R$ for which $d(R)=1$. Let A denote the person who answered yes to $R$ and B the person who answered no. Write $A(P)$ and $B(P)$ for their answers, with yes recorded as 1 and no as 0. Then

$$
A(P)=d(P\land R),\qquad B(P)=d(P\land\neg R).
\qquad\text{(174.1)}
$$

B always answers no to the first combination. A disagreement there records A’s yes to $P$. In the second combination the roles reverse. Thus a single separating question allows the recovery of both records, up to the assignment of their owners’ names.

A list of the original hundred disagreements would be insufficient. The two combinations require access to the relationship between answers on the same slip. This is the same requirement that allowed one visit to carry every pair at a given place in Addendum 173.

### 174.2.1 The existence and the resolution of a distinction

Place two coins under separate covers. All four arrangements are possible. The only reading supplied is the number of heads. Suppose the answer is one.

| Left | Right | Heads counted | Do the coins differ? | Is the left coin heads? |
|:----------:|:----------:|:----------------:|:--------------------------:|:----------------------------:|
| Heads | Tails | 1 | Yes | Yes |
| Tails | Heads | 1 | Yes | No |

The count resolves whether the coins differ. It leaves the assignment of heads to left or right unresolved. Any rule that gives one answer about the left coin on input 1 must fail for one of the two arrangements.

At the boundary that counts heads, *one head* is a macrostate. Its multiplicity is two. Part I defines both arrangements as formal microstates relative to that boundary. Neither arrangement has a separate identity in the macrostate reading. Lift the left cover. The face of that coin is now a readable macrostate at a different boundary.

**The coins had already landed. Realizing an arrangement and resolving which arrangement was realized are different events.**

## 174.3 The 129th possibility

Take the two rows of five marks in Addendum 170. Each mark is light or dark. Along each row, compare every mark with its neighbor. Record 0 for agreement and 1 for change. Together the two rows give eight answers.

Require the relationship between the rows at their left ends to be preserved at their right ends. Each change reverses that relationship once. The total number of changes must therefore be even. Requiring reversal instead admits precisely the records of odd total. To realize any such record, choose the two leftmost marks and follow the changes across each row.

Either rule permits every assignment to any seven places. The eighth answer is then fixed. Each rule permits 128 complete records, and the two families have no complete record in common.

Now admit all the even records and one exception, 00000001. Every pattern on seven places was already available. The additional record changes none of those sets of patterns.

Let $D$ ask whether the total is odd, and let $R$ ask whether the first entry is 1. For any question $P$, let $m(P)$ count the distinct answers it receives across the permitted records.

| Permitted records | Any seven places | All eight | $m(D)$ | $m(R)$ | $m(D\land R)$ |
|:-------------------------------|--------------:|-----------:|-----------:|-----------:|----------------:|
| Even | 128 | 128 | 1 | 2 | 1 |
| Odd | 128 | 128 | 1 | 2 | 2 |
| Even plus the exception | 128 | 129 | 2 | 2 | 1 |

The first two families agree in every column of counts except the last. The joint question distinguishes preservation from reversal.

The third family admits an odd total. It also admits a change at the first place. It admits no record with both properties. The single odd record begins with zero. Replacing $R$ by its denial gives a joint yes on precisely the exceptional record.

There are two separate losses of information here. A restriction to seven places conceals the extra possibility. Replacing the joint answers by two individual counts conceals which possibilities can occur together.

## 174.4 Recovery from a single reference

**Definition.** Let $X$ be a nonempty family of permissible realizations. A question $P$ assigns 0 or 1 to each $x\in X$. Write $m_X(P)$ for the number of distinct values of $P$ on $X$. A *reference* is a question $R$ with $m_X(R)=2$.

Assume the questions are identified by name, their yes and no orientations are fixed and their finite Boolean combinations can be evaluated on the same realization before counting. We use $m$ when the family is understood.

**Theorem 174.1.** Given one reference $R$, the two counts $m(P)$ and $m(P\land R)$ determine exactly which answers to $P$ are permissible. Consequently these counts for named questions and their finite combinations determine every permitted finite answer record.

| Status of $P$ on $X$ | $m(P)$ | $m(P\land R)$ |
|:-------------------------------------------|:--------------------:|:--------------------------------:|
| Always no | 1 | 1 |
| Always yes | 1 | 2 |
| Both answers possible | 2 | 1 or 2 |

**Proof.** If $m(P)=2$, both answers occur. If $P$ is constant, its conjunction with $R$ is either constantly false or identical to $R$. That proves the table. For a proposed finite record take $P$ to be the conjunction of its required answers, negating the questions answered no. The record is permitted precisely when yes is possible for $P$.

Repeated copies of a record leave every count unchanged. At the other extreme, every question on a single realization has count one. Without a reference, two entirely different single records give the same counts.

### When does a complete record follow?

One rule admits every infinite binary sequence. Another admits only sequences with finitely many ones. Every finite pattern occurs under both rules. The sequence consisting entirely of ones satisfies every finite test and belongs to only the first family.

Call a family *closed* if it admits a complete record whenever each finite restriction of that record has a permitted realization. Among closed families the finite records determine the whole family. Without this assumption the same procedure gives the largest family with those finite records, the closure of the original family. In neither case does it select a particular member.

## 174.5 The enclosing family in arithmetic

From this point assume the consistency of first-order Peano arithmetic, written PA. Work in classical logic in the countable language of arithmetic. A theory is *consistent* if it proves no contradiction. It is *complete* if it settles every sentence of its language. Write $T\vdash P$ when $P$ has a proof in $T$.

A *completion* of a consistent theory $T$ is a consistent, complete, deductively closed extension in the same language. We take all such completions as our family $X_T$. A sentence receives yes in a completion when it belongs to that completion. This records what the axioms permit. Truth in the intended natural numbers is a separate question.

### Why finite compatibility suffices here

If every finite part of a proposed set of answers is consistent with $T$, the whole set is consistent with $T$. A proof of contradiction would use only finitely many of the answers.

Every such set extends to a completion. List the sentences. At each step include a sentence or its denial while preserving consistency. At least one choice is possible, since failure of both would give a contradiction already. The union is consistent by the finite character of proof. Taking its deductive closure gives a completion. This is the Lindenbaum extension argument. It establishes existence without supplying a program for choosing the consistent side.

Consequently $P$ holds in every completion exactly when $T\vdash P$. If $T$ fails to prove $P$, adjoining $\neg P$ is consistent, and the extension argument gives a completion containing it. The same applies with the two answers reversed.

### A count of what the axioms settle

Write $m_T$ for the answer count on $X_T$. Suppose $R$ is undecided in $T$, meaning that $T$ proves neither $R$ nor $\neg R$. Both answers occur in $X_T$. Applying Theorem 174.1 gives

$$
\boxed{T\vdash P\quad\Longleftrightarrow\quad
m_T(P)=1\ \text{ and }\ m_T(P\land R)=2.}
\qquad\text{(174.2)}
$$

Equation (174.2) applies to every consistent incomplete classical theory in this setting. With $T$ fixed, exact counts would identify all its theorems. The equation leaves open whether we can obtain those counts. In the experiment of §174.1, $m_T(P)$ counts the different first answers and $m_T(P\land R)$ counts the kinds of marks. The completions play the role of the people in the room.

### 174.5.1 What Gödel–Rosser supplies

A theory is *effectively axiomatized* here if a program can enumerate its axioms. For such theories proofs can be enumerated. A proof may include the stage at which each listed axiom appeared, so that a finite proof certificate can be checked.

**Gödel–Rosser theorem, in the form used here.** Given an effective presentation of a consistent extension $T$ of PA in the language of arithmetic, one can construct a sentence $\rho_T$ such that $T$ proves neither $\rho_T$ nor its denial.

The construction produces a sentence from the presentation. Its guarantee of independence uses consistency. In §174.7 we will need precisely this distinction.

Place a sentence $R$ in the left column of a table and $\neg R$ in the right. Count the number of yeses in each row. Classical logic settles the count before we have chosen $R$. PA proves $R\lor\neg R$ and $\neg(R\land\neg R)$ for every sentence $R$.

| Completion of PA | $R$ | $\neg R$ | Yeses in this row | Do the answers differ? |
|:------------------------|:----------:|:----------:|:-------------------:|:----------------------------:|
| Contains $R$ | Yes | No | 1 | Yes |
| Contains $\neg R$ | No | Yes | 1 | Yes |

If $R$ says that zero differs from one, PA proves it. Only the first row occurs. Now let $R$ be a Rosser sentence for PA. Gödel–Rosser and the extension argument give completions of both kinds.

The count **within** each row is one yes. Looking **down** the left column, we now count two distinct answers. The first count is a consequence of classical logic. The second uses the incompleteness of PA.

We have reproduced the two rows of the coin experiment. There the coins had landed one way, and the retained observation concealed which way. Here the family consists of all completions compatible with the axioms. No particular completion has been selected. Each completion gives a definite answer.

**PA proves that the answers to $R$ and $\neg R$ differ. For this $R$, PA settles neither answer separately.**

Incompleteness supplies the reference in (174.2). Who supplies the counts?

## 174.6 When is the 129th record permissible?

Let $P$ be any arithmetic sentence. Return to the eight comparisons of §174.3. This time a complete realization consists of a binary record and a completion of PA.

Every even record is permissible with every completion. The record 00000001 is permissible with a completion if and only if that completion contains $\neg P$. These are all the permissions. We now conceal the completion and count distinct eight-place records. A record supported by many completions counts once.

Write $W(P)$ for the result. Let $D$ ask whether the eight entries have odd total. Count the distinct answers to $D$ over this family.

| Status of $P$ in PA | Is a no possible? | $m(D)$ | $W(P)$ |
|:----------------------------------|:------------------------:|:----------------:|--------------------:|
| Provable | No | 1 | 128 |
| Refutable | Yes | 2 | 129 |
| Undecided | Yes | 2 | 129 |

**Proposition 174.1.** The integer $W(P)$ satisfies

$$
W(P)=127+m(D),\qquad
W(P)=128\ \Longleftrightarrow\ \mathrm{PA}\vdash P.
\qquad\text{(174.3)}
$$

No program computes even its last binary digit for every input sentence $P$.

**Proof.** The 128 even records are always present. The exception occurs exactly when $\mathrm{PA}+\neg P$ is consistent, by §174.5. It contributes one additional record and one additional answer to $D$. This proves (174.3). The last binary digit distinguishes the two possible counts.

If we could compute that digit, we could decide provability in PA. Enumerate the arithmetic sentences. Let $A$ be the conjunction of the answers chosen so far, initially a tautology. For the next sentence $Q$, test whether PA proves $\neg(A\land Q)$. If it does, choose no. Otherwise choose yes. Each choice preserves consistency. The resulting program would enumerate the axioms of a consistent complete extension of PA, contrary to Gödel–Rosser.

There are only 256 candidate records. Given their membership table, counting them takes a finite enumeration. Given the rule above, one membership question requires deciding whether an answer belongs to any complete arithmetic realization.

## 174.7 The multiplicity of continuations

Ask a finite list of questions and let $M$ be the number of distinct permitted records. Ask one further question of the same family. Every old record extends in at least one way. If $B$ of the old records admit both answers, then

$$
M_{\mathrm{new}}=M+B.
\qquad\text{(174.4)}
$$

For the first seven places of §174.6, $M=128$. The only record that can acquire a second continuation is 0000000. We now construct arithmetic questions for which every permitted record acquires a second continuation.

**Theorem 174.2.** Given a finite list $Q_1,\ldots,Q_n$ of arithmetic sentences, one can effectively construct a single further sentence that splits every record permitted by PA into two. The construction requires no prior decision about which records are permitted.

**Proof.** For each candidate string $s$ of length $n$, let $D_s$ be the conjunction of its answers. At position $i$ use $Q_i$ for 1 and $\neg Q_i$ for 0. Take the empty conjunction to be true. Apply the Rosser construction to the presentation of $\mathrm{PA}+D_s$ in every case. Call its output $\rho_s$. Take the disjunction

$$
Q_{n+1}=\bigvee_{s\in\{0,1\}^n}(D_s\land\rho_s).
$$

Each completion satisfies exactly one $D_s$. On that record the new question agrees with $\rho_s$. Whenever the record is permitted, $\mathrm{PA}+D_s$ is consistent, so both answers extend to completions. An inconsistent case occurs in no completion. The new count is $2M$.

### Eight arithmetic questions

Start with the empty list and repeat the construction seven times. Every seven-bit string now occurs. Let $D_0$ denote the conjunction of seven negative answers and set $S=\mathrm{PA}+D_0$. Let $O$ say that the first seven answers have odd total.

For an arbitrary $P$ use the following eighth question, where $\rho$ is constructed for $S+\neg P$.

$$
Q_8=O\lor(D_0\land\neg P\land\rho).
$$

Away from seven zeros, parity fixes the answer. At seven zeros the answer must be no if $S\vdash P$. Otherwise $S+\neg P$ is consistent, and both answers to $\rho$ are possible there. The resulting 128 or 129 records now test provability in the fixed theory $S$. In (174.3) the theory tested was PA itself.

**We can construct a question guaranteed to double the count. We cannot always decide whether a given question increases it by one.**

### 174.7.1 The readability criterion

The two coins and the arithmetic completions have a common mathematical description. Let $q(x)$ be the reading retained from a permissible realization $x$, and let $h(x)$ be the answer sought. Call $h$ *readable from* $q$ when a single function of the reading gives the correct answer on every permissible realization.

**Proposition 174.2.** The answer is readable from $q$ if and only if, for all permissible $x,y$,

$$
\boxed{q(x)=q(y)\quad\Longrightarrow\quad h(x)=h(y).}
\qquad\text{(174.4a)}
$$

**Proof.** If $h=f\circ q$, equal inputs to $f$ give equal answers. Conversely, for a reading $u$ in the image of $q$, set $f(u)$ equal to $h(x)$ for any $x$ giving $u$. Condition (174.4a) makes the value independent of that choice. The argument establishes determination of the answer. Computing the function is a further question.

For the coins, $q$ counts heads. Asking whether the coins differ satisfies (174.4a). Asking whether the left coin is heads fails the criterion at the reading one. This is the obstruction in Addendum 105, expressed by the factorization criterion of Addendum 120.

### Apply the criterion to one arithmetic record

Let $q$ retain the answers to $Q_1,\ldots,Q_n$ in a completion of PA. Fix a permitted record $s$. Let $h$ ask whether the completion contains $P$. The completions giving $s$ are exactly those extending $T_s=\mathrm{PA}+D_s$.

If $T_s$ proves $P$ or proves its denial, every such completion gives the same answer. If $T_s$ proves neither, both extensions are consistent and each has a completion. Those two completions witness failure of (174.4a) at $s$.

**A permitted record resolves $P$ exactly when the axioms together with that record settle $P$.**

For the coins, uncovering the left one resolves both faces once we know there is one head. In arithmetic, adopting one permissible answer as an axiom settles that question in the enlarged theory. Gödel–Rosser gives a further undecided sentence after every consistent, effectively axiomatized extension of PA. Theorem 174.2 gives one further question that works simultaneously for all the records at a given finite stage.

## 174.8 Computable counts and distinguishable completions

Consider an infinite row of independent binary switches. Reading the first $n$ switches gives $2^n$ possible records. Reading the entire sequence determines the setting of every switch.

Now apply Theorem 174.2 indefinitely. Again every binary string of length $n$ is possible. Every infinite answer sequence has a completion because all its finite parts are consistent. Does the sequence determine the completion?

**Definition.** A sequence $Q_1,Q_2,\ldots$ is computable if a program produces $Q_i$ from $i$. Let $M(n)$ count the distinct length-$n$ answer strings realized by completions of PA. The sequence *separates* the completions if any two distinct completions disagree on at least one question in it.

**Theorem 174.3.** Suppose both the sequence of questions and the function $M(n)$ are computable. Every permitted finite prefix extends to a computable infinite answer sequence shared by as many distinct completions of PA as there are infinite binary sequences. In particular, the questions cannot separate all completions.

**Proof.** At any length $n$, list all binary strings of that length. Enumerate PA proofs and remove $s$ as soon as a proof of $\neg D_s$ appears. Every impossible record has such a proof. No permitted record does. Stop when $M(n)$ strings remain. The survivors are exactly the permitted records.

Begin with any permitted prefix. Append 0 if that extension occurs among the survivors at the next length. Otherwise append 1. At least one choice is always possible. Repeating gives a computable answer sequence. Let $T$ consist of PA together with these answers as additional axioms. A contradiction in $T$ would already follow from PA and a finite prefix. Thus $T$ is consistent and effectively axiomatized.

Construct a Rosser sentence for $T$. Each choice of answer gives a consistent effective extension. Repeat at every finite stage, constructing the next sentence for the extension reached along that branch. Every infinite branch is consistent by finite use of axioms and extends to a completion. Two distinct branches disagree at their first fork.

This gives at least $2^{\aleph_0}$ completions sharing the chosen answer sequence. There are at most that many sets of arithmetic sentences. This proves the theorem.

For the repeated doubling construction take the answer no at every step. We know all the counts, $M(n)=2^n$, and have specified every answer. A continuum of completions still agree on that entire sequence. The theorem guarantees such a sequence above each permitted prefix. It makes no assertion about every infinite sequence.

### 174.8.1 What if the questions distinguish every completion?

We can list every arithmetic sentence in a computable order. That list certainly separates the completions. Theorem 174.3 tells us that its exact record counts cannot be computable. There is a more precise answer, independent of the order and of whether every sentence appears explicitly.

**Theorem 174.4.** Let a computable sequence of questions separate the completions of PA. For each sentence $P$, a program can find a finite length and a table that reads the answer to $P$ from every permitted record of that length. Given the exact count at that one length, it can also decide whether PA proves $P$. Conversely, access to decisions about provability in PA suffices to compute every prefix count.

**Proof of finite readability.** Fix a sentence $P$. Call a prefix ambiguous if it permits both answers to $P$. Every initial segment of an ambiguous prefix is ambiguous. Suppose ambiguous prefixes occur at arbitrarily great lengths. At each step choose a child having arbitrarily long ambiguous extensions. At least one of the two children must have that property.

This gives a sequence along which every prefix permits both $P$ and $\neg P$. Adjoin $P$ to all the answers on the sequence. Every finite part is consistent, so there is a completion. Repeat with $\neg P$. The two completions agree on the entire sequence of questions and disagree on $P$, contradicting separation.

Thus a finite length suffices for $P$. That length may vary with the sentence.

**Constructing the table.** At length $n$, search for a proof of $P$ or of $\neg P$ from $\mathrm{PA}+D_s$ for each of the $2^n$ candidate strings $s$. Keep the first answer proved in each case. The search also ends on impossible strings, since an inconsistent theory proves both answers.

Run the searches for all lengths in parallel, giving each a turn. At some length a whole table will be filled. On every permitted string its entry is correct. We have found a length and a table without deciding which strings are permitted.

**From the count to a decision.** Now supply $M(n)$ for that length. Delete refuted strings as in Theorem 174.3 until precisely $M(n)$ remain. PA proves $P$ exactly when the remaining entries are all yes.

**From decisions to counts.** Given decisions about provability in PA, test $\neg D_s$ for each length-$n$ string $s$. Count the strings for which PA does not prove $\neg D_s$. This is $M(n)$.

**Reading the answer on a given permissible record and determining whether all permissible records give that answer are different operations.**

## 174.9 Can arithmetic certify its own disagreement?

Let the first question on the slip be whether zero differs from one. PA proves that it does. Let the second be a Rosser sentence $R$ for PA. The rule for drawing the circle is a conjunction. PA proves

$$
((0\ne 1)\land R)\quad\Longleftrightarrow\quad R.
\qquad\text{(174.5)}
$$

Can PA also prove that the comparison gives both circles and blanks?

To ask this question within arithmetic we need an arithmetic description of the two permissions. Write $\mathrm{Pr}(P)$ for the usual assertion that there exists a code of a PA proof of the sentence $P$. The argument of the proof predicate is the code of the sentence. Write $\mathrm{Con}(\mathrm{PA})$ for $\neg\mathrm{Pr}(0=1)$.

By §174.5, the existence of completions giving opposite answers to $R$ is equivalent, in our reasoning about PA, to the absence of a PA proof on either side. Its arithmetic expression is

$$
\neg\mathrm{Pr}(R)\land\neg\mathrm{Pr}(\neg R).
$$

**Proposition 174.3.** If PA is consistent, then for no specified sentence $P$ does PA prove $\neg\mathrm{Pr}(P)$ with this proof predicate. In particular PA cannot prove the displayed assertion of independence for $R$.

**Proof.** From a proof of $0=1$ one can construct a proof of the specified $P$. PA verifies the transformation of finite proof codes, so PA proves

$$
\neg\mathrm{Pr}(P)\quad\Longrightarrow\quad\mathrm{Con}(\mathrm{PA}).
$$

A PA proof of the antecedent would therefore give a PA proof of its own consistency. Gödel’s second incompleteness theorem excludes this for consistent PA with its usual proof predicate.

### Where does the count change status?

In §174.6 take $P$ to be $0=1$. Begin with 129 candidates. Strike the exception when a proof of $0=1$ appears.

For each particular standard bound on proof codes, PA can verify the finite calculation that no code through that bound proves $0=1$. There are still 129 candidates. The single assertion that the exception survives *every* bound is precisely $\mathrm{Con}(\mathrm{PA})$.

We assumed consistency in §174.5. From outside PA we used this assumption to establish that both kinds of slips occur. PA can prove the rule for marking every slip in (174.5). It cannot certify the disagreement on which the reading depends.

## 174.10 How many ways are there to be One?

Suppose these are all the slips in the room. The last column records the result of marking each slip.

| Person | First question | Second question | Circle drawn? |
|:---------------|:------------------------:|:------------------------------:|:------------------------:|
| A | Yes | Yes | Yes |
| B | Yes | No | No |

Count the kinds of answers to the first question. There is **One**. Change both first answers to no. There is still **One**. Now count the kinds of marks. In the first room there were two. In the second there is one.

What did the second question contribute? By itself its count was two in both rooms. It supplied a distinction that the marking rule could either preserve or extinguish. Which of those happened was determined by the answer on which everyone agreed.

We could have kept all four answers in one number. Begin with a 1 and append the entries of the table, row by row, writing 1 for yes and 0 for no. Read only the two answer columns. The rooms give the binary numerals 11110 and 10100. We can recover every answer from either numeral because we have kept the order and the rule for reading it.

### How long can a distinction remain unreadable?

In Addendum 177 two distributions of energy among seven molecules can give identical records of multiplicities for as many successive additions as we specify. Under the rule that one molecule receives one further unit, and with the branches kept together, every specified distribution can nevertheless be recovered after finitely many additions.

For $n$ molecules with total $E$ and largest initial energy $L$, the first possible equality of all energies occurs at depth $nL-E$. Theorem 177.1 recovers the original distribution by that depth from the nested record, given $n$ and $E$. Theorem 177.2 shows why no fixed depth works for seven molecules over all totals.

Arithmetic admits a different experiment. Ask every sentence in turn. Each specified answer will be read after finitely many questions. We can even replace this list by any computable sequence that separates the completions and construct the table of Theorem 174.4. What we cannot then compute, uniformly in the length, is how many records are permissible.

If we insist instead on computable questions and computable exact counts, Theorem 174.3 gives, beyond *every* permitted finite record, an entire sequence of answers shared by a continuum of completions.

### Have we been counting backward?

Does incompleteness follow from attempting to reconstruct enclosing possibility from the distinctions it makes possible?

No. Suppose we are given all the counts in (174.2) and one undecided reference. Theorem 174.1 recovers every permitted finite record. By §174.5 these determine the entire family of completions. We have recovered what PA permits. PA still leaves the reference undecided.

In the coin experiment, one further observation can resolve the arrangement completely. In arithmetic we can settle a particular question by adding either permissible answer as an axiom. Gödel–Rosser then supplies a further sentence on which two completions of the enlarged theory disagree. This holds for every consistent, effectively axiomatized extension of PA.

R²D assumes distinguishability. Equation (174.4a) gives the same test for resolution in both experiments. Gödel–Rosser establishes why that test must fail again in arithmetic.

### The smallest distinction and the largest enclosure

Addendum 53 places an open path at the largest presently realized physical enclosure. A distinction unresolved at one boundary may receive its direction from the next enclosing exterior. Does the arithmetic argument identify that opening with the reference that makes the smallest distinction readable?

In (174.2) *any* undecided sentence serves as a reference. The arithmetic selects no outermost question. A physical identification would require an account of how successive replacements preserve the relationship between the two limits and how the enclosing exterior supplies direction.

When I received the number one, the distinction between the two rooms was already unreadable to me. Where was it still readable?

You drew the circles. To do so you had to know what counted as yes, and you had to keep the answers that belonged to the same person together. The enclosing relationship was present in the operation that produced the count.

This is *area before radius*.

**Everyone agreed. I could tell you what they agreed on because somewhere they still differed, and you had kept their answers together.**

## Verification and sources

### What was checked

For three binary places there are eight possible records, 255 nonempty families of records and 256 yes-or-no questions. Each question is specified by its complete truth table. The calculations evaluate combinations on the same record before counting distinct answers.

| Finite calculation | Result |
|:--------------------------------------------------|:------------------------------------------------|
| Two records, a separating reference and a question | 917,504 recoveries by (174.1) |
| Four coin arrangements, 15 partitions, 16 questions | 94 readable and 146 unresolved |
| Two rows of five marks | 1,024 inputs, four per change record |
| Projections of the three families in §174.3 | Equal on all 255 proper subsets |
| Subset parity with either labeling | Equal counts in all 512 even–odd tests |
| All nonempty families of three-bit records | 247 identified, eight singletons indistinguishable |
| Family, varying reference and question | 13,483,520 checks of Theorem 174.1 |
| Projection followed by a further question | 522,240 checks of (174.4) |

For the parity test, flipping one selected and one unselected bit preserves total parity and reverses the parity of the selected subset. This works for every nonempty proper subset. The empty and full subsets give a single answer in each family. The joint question in §174.3 separates the families where these counts agree.

### Two checks on the totals

Group the four coin arrangements into $k$ nonempty classes. Exactly $2^k$ yes-or-no questions are readable from that grouping, one for each choice of the classes receiving yes. There are 1, 7, 6 and 1 partitions into one, two, three and four classes respectively. The resulting number of readable cases is

$$
1\cdot2+7\cdot4+6\cdot8+1\cdot16=94.
$$

A family containing $k$ of the eight three-bit records admits $256-2\cdot 2^{8-k}$ varying references. The excluded questions give a constant answer on the family and arbitrary answers outside it. Summing over nonempty families gives 52,670 choices of family and reference. Testing each with all 256 questions gives 13,483,520 comparisons.

The calculations take finite membership tables as input. The conclusions about unbounded proof searches and infinite answer sequences rest on the proofs in §§174.5–174.9.

### Mathematical sources

The proof of Theorem 174.1 uses the truth table for conjunction. Theorem 174.2 uses the uniform construction of Rosser sentences. The passage from finite records to complete arithmetic theories in Theorems 174.3 and 174.4 uses the finite character of proof and the extension argument in §174.5. Proposition 174.3 uses the second incompleteness theorem.

1. Kurt Gödel, [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692), *Monatshefte für Mathematik und Physik* 38 (1931), 173–198.
2. J. Barkley Rosser, [Extensions of some theorems of Gödel and Church](https://doi.org/10.2307/2269028), *Journal of Symbolic Logic* 1 (1936), 87–91. The consistency hypothesis used in §174.5.1.
3. Andrzej Mostowski, [A generalization of the incompleteness theorem](https://doi.org/10.4064/fm-49-2-205-232), *Fundamenta Mathematicae* 49 (1961), 205–232. Independent arithmetic sentences.
4. [Gödel’s Incompleteness Theorems](https://plato.stanford.edu/entries/goedel-incompleteness/), §§2–3, and [Classical Logic](https://plato.stanford.edu/entries/logic-classical/), Theorem 13, *Stanford Encyclopedia of Philosophy*. The ordinary proof predicate, the second theorem and the Lindenbaum extension lemma.

### R²D sources

In Addendum 105, two compatible realizations agree on the observed state while differing on a further reading. Addendum 120 supplies the general test for when that reading is determined. In §174.7.1 the same test applies to a space of complete theories. This transfer concerns what can be inferred from a retained record. It makes no identification of physical microstates with formal theories.

1. [We’ve been counting backward](https://r2dscience.github.io/r2d-canon-publication/introduction/) and [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.2.1–3.2.3. Formal microstates, occurrence and resolution.
2. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), Theorems 1–2, [120](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-120-boundary-owned-identity-and-the-algebra-of-recursive-replacement.md), §120.3, Theorem 2, [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), §122.7, and [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md), §153.9. Enclosing priority and the information needed to recover a response.
3. Addenda [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§170.1–170.2, [171](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md), §171.7, [172](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-172-what-does-multiplication-preserve.md), §172.5, and [173](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-173-what-is-a-prime-number.md), §§173.1–173.5. The eighth answer, continuity of identity and recovery by a further comparison.
4. Addendum [53](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-053-terminal-nonclosure-occurs-before-cosmological-direction.md), §25. The terminal postulate of R²D.
5. [Addendum 177](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-177-what-did-boltzmann-count.html), *What Did Boltzmann Count?*, §§177.5–177.9. Companion addendum on finite recovery and the delay before a distinction becomes readable.
