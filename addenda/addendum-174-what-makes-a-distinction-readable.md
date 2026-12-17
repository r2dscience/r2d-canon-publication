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

Everyone agrees.

“What did they agree on?”

I asked a roomful of people a question. Each wrote yes or no on a slip of paper. You have the slips of paper. You will tell me how many different answers you received.

“One.”

Did everyone say yes? Did everyone say no? Read the slips again. Count the different answers to the opposite question by reversing every yes and no. You still have one.

“Was there anything they disagreed on?”

“Yes.”

Keep each person’s two answers on the same slip. Draw a circle on a slip if both answers were yes. Leave it blank otherwise. Tell me how many different kinds of slips you now have, counting only the circles and the blanks.

If everyone said no to my first question, every slip is blank. If everyone said yes, the circles and blanks reproduce the disagreement on the second question.

| First answer | Different first answers | Kinds of slips |
|:-----------------------------------|:---------------------------------:|:---------------------------:|
| Everyone said no | 1 | 1 |
| Everyone said yes | 1 | 2 |

Twice you have told me how many. I can now tell you what everyone said.

> The question they disagreed on made their agreement readable.

I knew there was a difference before I knew who differed. You had to keep each person’s two answers together long enough for me to learn what everyone agreed on.

## 174.2 How much can disagreement tell us?

Let two people stay behind. Each has answered a hundred questions. You will tell me only whether the two people agree or disagree. Can I recover both sets of answers?

Give me one question on which they disagree. Call it $R$. I will call the person who said yes to $R$ “A” and the other person “B.” Pick any question $P$ on the list.

Ask whether both $P$ and $R$ received a yes on the same slip. B must say no to that combination. If the two disagree, A said yes to $P$. If they agree, A said no.

Now ask whether $P$ received a yes and $R$ a no. This time A must say no to the combination. A disagreement gives me B’s yes.

Write $d=1$ for disagreement and $d=0$ for agreement. Write 1 for yes and 0 for no in each recovered record. With $\land$ meaning “and” and $\neg$ meaning “no to,” we have

$$
A(P)=d(P\land R),\qquad B(P)=d(P\land\neg R).
\qquad\text{(174.1)}
$$

We can recover both records in full. We can put each person’s answers back together. Which record belongs to which name remains open until we learn who said yes to $R$.

Suppose instead that the two agree on every question. They will agree on every combination as well. All hundred answers could change together without changing a single report of agreement.

### What did the second question supply?

In Addendum 173 we covered the readings of two and four and asked twenty-two and forty-four to answer for them. Here the second question need have no particular subject. It need only distinguish the two people and remain attached to their other answers. Use no instead of yes to name A and the two records exchange names together.

A list telling me which of the hundred original questions produced disagreement would be insufficient. I had to be able to ask a new question of the **same two records**. You could throw the slips away after making those comparisons. You could not throw them away first and make the comparisons from the hundred reports alone.

### 174.2.1 Can I know the coins differ without knowing which is heads?

Toss two coins where you can see them and I cannot. Keep one on the left and one on the right. All four arrangements are possible. Cover each coin and tell me only how many heads came up.

“One.”

“Do the coins differ?”

“Which coin came up heads?”

I can answer the first question with certainty. I cannot answer the second.

| Left coin | Right coin | Heads counted | Do they differ? | Is the left one heads? |
|:-------------|:--------------|:-------------------:|:-------------------:|:---------------------------:|
| Heads | Tails | 1 | Yes | Yes |
| Tails | Heads | 1 | Yes | No |

**The existence of a distinction and the resolution of that distinction are different questions.** R²D assumes distinguishability. In this example the enclosing count establishes that a difference exists. To resolve which coin carries which face, I need a comparison that distinguishes the two arrangements.

At the boundary that counts heads, “one head” is a macrostate. Its multiplicity is two. Part I calls each compatible joint arrangement a *formal microstate* relative to that boundary. We have just defined both and counted them. The count leaves their individual identities unresolved.

#### What does Addendum 105 prove?

Give me a rule that takes the number of heads and tells me the face of the left coin. Feed it 1. Whatever the rule answers, it is wrong for one row of the table. Both rows have the same input. Had you reported two heads, I could have answered. Only one arrangement gives that count.

Lift the left cover. Heads or tails is now a readable macrostate of that coin. The act of looking can leave both coins exactly as they were. What changed was the comparison. In Part I this is a change of count boundary.

> The coins had already landed. Realizing an arrangement and resolving which arrangement was realized are different events.

Here the difference itself is readable. Its assignment to left and right remains unresolved from the count alone.

## 174.3 Could there be one more?

Return to the two rows of Addendum 170. Each row has five marks, light or dark. Compare neighboring marks along each row. Write 0 for agreement and 1 for a change. We have four answers on top and four below.

If the two rows agree at the left, require them to agree at the right. If they differ at the left, require them to differ at the right. Each change reverses the relationship once. Preserving it requires an even total number of changes.

We may choose any seven answers freely. The eighth restores the relationship. There are 128 complete records. Require reversal instead and we get 128 different records. Every possible answer to any seven comparisons remains available.

Now permit all the even records and just one exception, `00000001`. Do any seven places tell us that there is a 129th possibility?

Let $D$ ask whether the total is odd. Let $R$ ask whether the first comparison records a change. For each question count how many different answers occur across the permitted records. Call that number $m$.

| Permitted records | Any seven places | All eight | $m(D)$ | $m(R)$ | $m(D\land R)$ |
|:--------------------------|:---------------:|:-----------:|:---------:|:---------:|:-------------------:|
| Even | 128 | 128 | 1 | 2 | 1 |
| Odd | 128 | 128 | 1 | 2 | 2 |
| Even plus the exception | 128 | 129 | 2 | 2 | 1 |

Compare the first two rows. Even knowing the full count and both individual answer counts leaves us unable to distinguish preservation from reversal. The last column settles it.

Read across the last row. Two answers are possible for each question. But the only odd record begins with zero.

> The extra record permits an odd total. It still cannot put an odd total and a change at the first place on the same slip.

Change the second question to “Was the first answer zero?” Now a joint yes identifies the exception exactly.

## 174.4 What can we reconstruct from counts?

Let the enclosing relationship specify a nonempty family of permissible realizations. A question has a definite yes or no in each possible realization. We need no assumption about which possibilities have occurred. We know which question we asked. We receive only the number of different answers. We may ask about combinations evaluated within each realization before counting.

Suppose some question $R$ has two possible answers. The roomful of people can now be as large as we like.

| Status of $P$ | $m(P)$ | $m(P\land R)$ |
|:-------------------------------------------|:---------------------:|:-------------------------------:|
| Always no | 1 | 1 |
| Always yes | 1 | 2 |
| Both answers possible | 2 | 1 or 2 |

Consider a proposed record of any finite length. Make $P$ the question “Do all the answers in this record occur together?” If either count is 2, the record is permissible. If both are 1, it is excluded. This recovers every permitted finite record. Repeated copies of the same record remain indistinguishable.

### How far does the recovery extend?

Imagine two rules for an endless row of marks. One permits every row. The other permits only rows containing finitely many dark marks. Every finite pattern is admitted under either rule. Just leave all the remaining marks light.

The row that is dark everywhere meets every finite test. Only the first rule admits it.

To recover the full family from the finite readings we need a further condition. **A complete record must be admitted whenever every finite part of it can be admitted.** In mathematics this is a closure condition on the family of records. Whether the condition holds depends on what defines a permissible realization.

At the other extreme, take a single complete record and let it be the entire family. Every question has count 1. Replace it with any other single record and every count is unchanged.

With the meanings of yes, no and “together” preserved in the questions, one surviving distinction lets us read even what never varies.

## 174.5 What does arithmetic permit?

Take ordinary first-order Peano arithmetic, or PA. Assume it is consistent. Our possible realizations here are the *completions* of PA. Each keeps the axioms and all their consequences, answers every arithmetic sentence yes or no, respects classical logic and never admits a contradiction. We include every such completion. A permissible answer need not be the answer in the intended natural numbers.

The closure condition of §174.4 holds. If a proposed assignment contradicts the rules, a finite proof exposes the contradiction. Conversely, a consistent set of answers can be extended to a completion. List the sentences and at each step choose a side that preserves consistency. At least one side must work. A contradiction in the resulting list would already have appeared in a finite part.

This argument proves that a choice exists at every step. How are we to make the choice?

If PA proves $P$, every completion answers yes. If PA fails to prove $P$, we can add its denial consistently and extend to a completion answering no. The same reasoning applies with the answers reversed.

A sentence is *undecided by a theory* when the theory proves neither the sentence nor its denial. This is a claim about what follows from the axioms, even if we allow unlimited time to search for proofs. Take such a sentence as $R$. Both answers are possible. With this reference, the first two rows of our table give

$$
\text{PA proves }P\quad\Longleftrightarrow\quad m(P)=1\ \text{ and }\ m(P\land R)=2.
\qquad\text{(174.2)}
$$

For any consistent incomplete classical theory the same argument recovers everything it proves from the exact counts for all named questions, including combinations. Different lists of axioms may give those same consequences.

### Where does Gödel enter?

The first incompleteness theorem, in Rosser’s form, supplies such a sentence $R$ for PA. It does so again for every consistent extension of PA whose axioms can be listed by a program.

> Incompleteness supplies the reference we needed. Who supplies the counts?

### 174.5.1 Can arithmetic prove that the answers differ?

Put an arithmetic sentence $R$ on the left and its denial $\neg R$ on the right. Count how many of the two receive a yes in a completion.

“One.”

We knew that answer before we chose the sentence. In classical arithmetic, PA proves that at least one of the two holds and that they cannot both hold. We can therefore prove that their answers differ.

Which gets the yes?

First take $R$ to say that zero differs from one. PA proves it. We can write yes on the left and no on the right in every completion.

Now take a Rosser sentence $R$ undecided by PA. By §174.5 there are completions of each kind.

| Completion | $R$ | $\neg R$ | Number of yeses | Do they differ? |
|:------------------------|:----------:|:-----------:|:-----------------------:|:-----------------------:|
| Affirms $R$ | Yes | No | 1 | Yes |
| Denies $R$ | No | Yes | 1 | Yes |

Read heads as yes and tails as no. We have reproduced both rows of the coin table. Which step required Gödel?

**Classical logic** gives the count of one yes in each row. It does this even in the first example, where only the first row is possible.

**Gödel–Rosser**, with the consistency assumption and the extension argument, gives us a sentence for which PA admits both rows. We have one yes per completion and two possible answers to the question on the left.

There is an important limit to the comparison. Under the covers the coins had landed one particular way. In arithmetic we are asking what the axioms require across all completions. No hidden completion is selected. Each sentence has a single truth value in each interpretation.

> PA can settle that the answers differ while leaving unsettled which answer belongs on the left.

## 174.6 Who admits the 129th record?

Give me any arithmetic sentence $P$. Keep the eight comparisons of §174.3. An original now consists of the eight answers and one completion of PA.

Admit every even record with every completion. Admit `00000001` only with a completion answering no to $P$. We count distinct eight-place records. If a million completions support the same eight answers, we count those answers once.

If PA proves $P$, the count is 128. Otherwise at least one completion answers no and the count is 129. The latter case includes both a refuted $P$ and an undecided $P$. The exception asks only whether no is permissible.

Let $W(P)$ be the complete record count. In this family the question $D$ about an odd total has one possible answer until the exception is admitted. Then it has two. Thus

$$
W(P)=127+m(D).
\qquad\text{(174.3)}
$$

We have fixed the number of places, all the answers available at any seven places, and even the identity of the only record in doubt. Give me the last digit of the count in binary and I can tell you whether PA proves $P$.

### Why can no program always give that digit?

Suppose one could. Begin without commitments. Take the arithmetic sentences in order. At each step ask whether PA disproves the conjunction of our previous choices with a proposed yes. If so, choose no. Otherwise keep yes.

The supposed program settles each of these questions. Every finite part of our list stays consistent. Eventually every sentence has an answer. We have produced a consistent complete extension of PA whose commitments can be listed by a program. Gödel–Rosser rules this out.

Counting eight-place records from a supplied list is easy. Here we were given a rule for admitting the eighth answer. That answer must be able to live with **every further answer in one arithmetic realization**. The record ends at eight. The condition for admitting it reaches beyond every fixed list of arithmetic questions.

## 174.7 What does one more question add?

Ask a finite list of questions. Count the different records permitted by the rules, calling the result $M$. Add a question. Every old record has at least one continuation. Some have two. If $B$ old records have both continuations, the new count is

$$
M_{\mathrm{new}}=M+B.
\qquad\text{(174.4)}
$$

In the example of the eighth answer, only the record of seven zeros could gain a second continuation. An arithmetic sentence controlled the gain. Could the eight answers themselves all be answers to arithmetic questions?

### A question that divides every permitted record

For each candidate record $s$, let $D_s$ assert that its answers hold together. Form a Rosser sentence for PA with $D_s$ added. Rosser’s proof gives a finite procedure for writing down this question from the rules for checking proofs. We can write it before we know whether the record is permitted. Whenever it is permitted, the extended theory is consistent and the new question has both answers there.

Combine the cases in one question. Ask whether, for some $s$, both $D_s$ and its corresponding Rosser sentence hold. Each completion selects exactly its own case. Every permitted record splits in two. We have constructed a question that doubles the count without first finding the count.

Begin with the empty record and apply this construction seven times. All 128 seven-place records are permitted. Call PA with the seven negative answers added $S$.

For an arbitrary $P$, form a Rosser sentence for $S$ with the denial of $P$ added. Give the eighth answer yes if the first seven contain an odd number of yeses, or if all seven are no, $P$ is denied and this last Rosser sentence is affirmed.

Away from seven zeros, parity fixes the last answer. At seven zeros, a proof of $P$ in $S$ forces no. Otherwise either answer to the last Rosser sentence is possible under the denial of $P$. We get 128 or 129 again, this time testing provability in the fixed theory $S$.

> We can construct a question guaranteed to double the count. We cannot always decide whether a question handed to us will increase it by one.

### 174.7.1 Where do the two proofs meet?

How can the same count tell me that the coins differ and fail to tell me which coin is heads?

Let $q$ be the reading we keep and $h$ the answer we want. By Addendum 120, the answer is readable from $q$ alone exactly when the following holds for every pair of permitted realizations $x$ and $y$.

$$
q(x)=q(y)\quad\Longrightarrow\quad h(x)=h(y).
\qquad\text{(174.4a)}
$$

If the test fails even once, the same reading would require two different answers. If it holds for every pair, take the answer from any realization giving that reading. Every other choice agrees. This proves both directions. The argument works for infinite families too. It establishes when the answer is determined. Computing it is a further question.

#### Apply the test to one arithmetic record

Let the complete realizations be completions of PA. Keep the answers to a finite list of questions. Fix one permitted record $s$. Call PA together with those recorded answers $T$. Ask a further question $P$.

The completions giving $s$ are exactly the completions of $T$. If $T$ proves either answer, they agree. If $T$ proves neither, we can consistently add either answer and extend to a completion. We have the two witnesses to failure of the test.

**The record resolves the question exactly when $T$ proves $P$ or $T$ proves its denial.** PA can prove “$P$ or its denial” even when it proves neither separately.

Addendum 105 starts with two different realizations sharing a label. Gödel–Rosser guarantees that every permitted finite arithmetic record has two completions that share it and differ on a further question. Section 174.7 even gives one further question that splits every permitted record on the list.

Uncovering the left coin finishes the job once we know there is one head. In arithmetic we can settle an undecided question by adopting either answer as an additional axiom. We have changed what we assume. Every consistent extension of PA whose axioms a program can list still leaves **another** question open.

## 174.8 Could we count in a different order?

Imagine asking about a row of independent switches, one after another. Every pattern is possible. After $n$ questions there are $2^n$ records. A complete answer sequence tells us the state of every switch.

Return to the first seven questions of §174.7. Now double at every subsequent step, including the eighth. The counts are identical. Every finite pattern is possible. Even the endless sequence of negative answers is consistent, since a contradiction would require a finite part.

Do those answers tell us everything about the arithmetic realization?

Add all these negative answers to PA. A program can list them. Gödel–Rosser supplies a sentence that can still be answered either way. Repeat at each fork. Every path extends to a completion, and different paths disagree somewhere. As many completions as there are infinite binary sequences give exactly the same uninterrupted series of noes.

### What if we insist on distinguishing every completion?

Let a program specify a sequence of questions such that any two distinct completions eventually answer differently. Suppose we can also compute the exact number of permitted records at every length.

At each length start with all binary records. Search through proofs, crossing out each record whose conjunction PA refutes. Stop when the known number remains. Every impossible record has a finite refutation, so we now know precisely which records survive.

Starting with the empty record, append a zero whenever that continuation survives. Otherwise append a one. This gives a program for listing our commitments. At least one completion realizes it. By our choice of questions only one could realize it. Yet Gödel–Rosser guarantees another.

The choice of questions was arbitrary. We could skip questions, repeat them or devise new combinations. If a program supplies the questions and another supplies all the exact totals, **some different completions will remain indistinguishable even after the entire sequence has been read.**

The count $2^n$ was correct in both examples. To know what completing the count would tell us, we had to ask what the questions could distinguish.

## 174.9 Can arithmetic certify its own disagreement?

Let the first question in the room be “Is zero different from one?”

PA proves that it is. Choose an undecided sentence $R$ as our second question. PA can even prove that asking whether zero differs from one **and** $R$ holds gives exactly the same answer as asking $R$ alone.

$$
((0\ne 1)\land R)\quad\Longleftrightarrow\quad R.
\qquad\text{(174.5)}
$$

In §174.5.1 PA proved that the two answers within each row differ. Can PA also certify that both rows are permissible?

Use the ordinary arithmetic test for a PA proof. To say that $R$ is undecided is to say there is no PA proof of $R$ and no PA proof of its denial. From a proof of a contradiction we could construct a proof of either. PA itself can verify this transformation of finite proofs.

Consequently a proof in PA that even this particular question is undecided would give PA a proof of its own consistency. Gödel’s second incompleteness theorem excludes that conclusion for consistent PA with its usual proof predicate.

### Where does the count change status?

Return to §174.6 and take $P$ to be “zero equals one.” Keep the extra record provisionally until a proof of that equation turns up.

Give me any particular finite bound on proof codes. PA can verify the finite calculation that no proof through that bound establishes the equation. We still have 129 candidates. The single assertion that the extra record survives **every** bound is the ordinary consistency assertion for PA.

We used that very assumption in §174.5. From outside PA it lets us establish that both rows are permitted for a Rosser sentence. Within PA even proving that one specified sentence has no proof would already certify consistency.

> Proving that each row contains one yes and proving that both rows are possible are different claims.

## 174.10 How many ways are there to be One?

In the introduction to R²D I asked how many ways there are to be **One**. At the beginning of this addendum you gave me *one* number. How many ways were there to agree?

Everyone could have said yes. Everyone could have said no. Hearing “one,” I could no longer tell those possibilities apart. Looking at a single slip, you could.

Could we have preserved the whole relationship in one number? Certainly, for a finite table. Write a leading 1 followed by the entries in an agreed binary order. The number preserves every entry, even the zeros at the beginning. A number can also encode a program that lists the axioms of arithmetic.

We can read the rule back. We can use it to check a proof. We can still be unable to decide whether any proof will ever be found.

### Have we been counting backward?

Does incompleteness follow from trying to reconstruct enclosing possibility from the distinctions it makes possible? No. A theory can leave a question open even when its entire table of possibilities fits on one slip of paper. The two coins show how a comparison can leave a question open. Gödel–Rosser tells us why that situation recurs in arithmetic after every consistent enlargement whose axioms a program can list.

R²D assumes distinguishability. The enclosing count can preserve the existence of a difference while leaving its particular realization unresolved.

Where did the information come from? You drew the circles. You could distinguish yes from no, and the slips still held each person’s two answers together. The relationship was available to you when it was already unreadable to me.

This is *area before radius*. The enclosing compatibility that defined the count was at work in the comparison that allowed us to recover it.

### The smallest distinction and the largest enclosure

Addendum 53 places an open path at the largest presently realized physical enclosure. Could that opening supply the reference for the smallest readable distinction?

Here any undecided $R$ will do. The arithmetic selects no outermost question. To identify these physical limits we would have to show what preserves their relationship through each intervening replacement and how the opening supplies direction.

> Everyone agreed. I could tell you what they agreed on because somewhere they still differed, and you had kept their answers together.

## Finite verification and canonical connections

Each distinct answer or record counts once. The checks verify (174.1) for every pair of three-bit originals and every separating reference. For (174.4a) they test all 15 ways to group the four two-coin arrangements against all 16 yes-or-no questions.

| Test | Result |
|:---------------------------------------|:-----------------------------------------------------------|
| Two coins, 240 comparisons | 94 readable and 146 unresolved from the class alone |
| Proper subsets of eight places | All 255 give identical projected families in §174.3 |
| Parity of a subset, with either labeling | All 512 counts agree for the even and odd families |
| Nonempty families of three-bit records | 247 recovered individually and 8 singletons indistinguishable |
| Family, varying reference and question | 13,483,520 checks of the recovery rule |

For the parity test, flipping one selected and one unselected bit preserves total parity and reverses the parity of a nonempty proper subset. The empty and full subsets each give one possible answer within either family. The last column of §174.3 separates the families because asking for a joint yes is a different comparison.

The calculations verify finite examples. The claims about programs, unbounded proof searches and infinite sequences rest on the arguments in §§174.5–174.9.

### Mathematical sources

1. [Gödel’s Incompleteness Theorems](https://plato.stanford.edu/entries/goedel-incompleteness/), Stanford Encyclopedia of Philosophy, §§2–3. Rosser’s strengthening, the ordinary proof predicate and the conditions on the second theorem.
2. [Classical Logic](https://plato.stanford.edu/entries/logic-classical/), Stanford Encyclopedia of Philosophy, The law of excluded middle and the Lindenbaum extension lemma, Theorem 13.
3. Andrzej Mostowski, [A generalization of the incompleteness theorem](https://matwbn.icm.edu.pl/ksiazki/fm/fm49/fm49118.pdf). Independent arithmetic sentences.

### R²D sources

4. [We’ve been counting backward](https://r2dscience.github.io/r2d-canon-publication/introduction/) and [Part I](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), §§3.2.1–3.2.3. Formal microstates, occurrence and resolution.
5. Addenda [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), Theorems 1–2, [120](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-120-boundary-owned-identity-and-the-algebra-of-recursive-replacement.md), §120.3, Theorem 2, [122](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), §122.7, and [153](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md), §153.9. Enclosing priority and the information needed to recover a response.
6. Addenda [170](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md), §§170.1–170.2, [171](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-171-what-counts-as-one-replacement.md), §171.7, [172](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-172-what-does-multiplication-preserve.md), §172.5, and [173](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-173-what-is-a-prime-number.md), §§173.1–173.5. The eighth answer, continuity of identity and recovery by a further comparison.
7. Addendum [53](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-053-terminal-nonclosure-occurs-before-cosmological-direction.md), §25. The terminal postulate of R²D.
