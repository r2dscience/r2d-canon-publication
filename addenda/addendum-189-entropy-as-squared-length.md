---
r2d_id: "addendum-189"
title: "R²D Addendum 189 — Entropy as Squared Length"
subtitle: "The enclosing count that determines a distance"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 189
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

**I can calculate a squared distance in the adelic model before I assign a position to either of the two points. I count the substitutions that preserve each distinction.**

The adelic construction assigns a point to a finite reading. The squared distance from the origin to that point equals the Shannon entropy of the reading [1, 2]. We can go further. When one reading combines classes distinguished by another, the squared distance *between the two points* is determined by the multiplicities of those classes.

Change what counts as one and I change that distance.

## 189.1 The same replacement measured twice

Four compatible realizations give three distinguishable results. Two of them give the same result $c$. A second reading preserves the distinction between $c$ and the other results and no longer distinguishes $a$ from $b$.

| Realization | 1 | 2 | 3 | 4 |
|:------------|:--:|:--:|:--:|:--:|
| First reading $X$ | $a$ | $b$ | $c$ | $c$ |
| Second reading $Y$ | $u$ | $u$ | $v$ | $v$ |

When I read $v$, I know the first result was $c$. When I read $u$, two equally represented alternatives remain. That is one unresolved binary distinction on two of four realizations. The mean loss is **half a bit**.

Now take the three results $a,b,c$ as the units of a new count. Give each one place. Apply exactly the same rule. Two of the three places give $u$. The mean loss is **two thirds of a bit**.

The two ways of realizing $c$ constitute *One*. At a receiving boundary I can count their common identity as *one*. In the first calculation, $c$ still has the weight of two realizations. In the second, it has the weight of one result.

**Recursive replacement changes the unit. Carrying the multiplicity of the previous unit into the next count is a separate decision.** I will keep the original domain fixed whenever I compare two readings below.

## 189.2 The entropy of One and the entropy of a reading

In [Addendum 182](addendum-182-counting-before-the-shared-index.md) I counted ninety permitted triples of returns. Fifteen triples realized each of six directions. The entropy of any one direction in Part I is $\ln 15$. The entropy of the entire compatible domain is $\ln 90$. The entropy of the reading that distinguishes the six directions is $\ln 6$.

The three answers belong to the same ninety realizations. They measure different things.

Let an enclosing boundary permit $N>0$ realizations. Let $X$ distinguish classes of sizes $w_i>0$. I count each permitted realization once. The fraction in class $i$ is $p_i=w_i/N$. The mean log multiplicity inside the classes is $\sum_i p_i\ln w_i$. Subtract it from the total boundary entropy.

$$
H(X)=\ln N-\sum_i p_i\ln w_i
    =\sum_i p_i\ln\frac{N}{w_i}
    =-\sum_i p_i\ln p_i .
\qquad (189.1)
$$

This gives Shannon entropy from Part I's counts. No physical frequency, trajectory or stored message enters the calculation. If I give all ninety triples the same name, the entropy of the single class is $\ln 90$ and the entropy of my reading is zero.

As in [Addendum 178](addendum-178-information-and-recursive-replacement.md), information is a bottom-up reading of top-down replacement. **The disappearance of a distinction from the reading does not remove a single possibility from the enclosing count.**

## 189.3 A distance calculated by counting substitutions

For each realization, list every realization that could take its place without changing the reading $X$. Each of the $w_i$ members of class $i$ has $w_i$ choices. Make one choice in each row of the list. Repetitions are permitted. The number of complete tables is

$$
T_X=\prod_i w_i^{w_i},\qquad
H(X)=\frac{1}{N}\ln\frac{N^N}{T_X}.
\qquad (189.2)
$$

These tables also enter the Lean proof of the adelic entropy formula [2]. A table tests a classification. Executing a table is no part of the definition of recursive replacement.

In Section 189.1 the first two realizations have only themselves as substitutes under $X$. The last two each have two choices. I count $1\times1\times2\times2=4$ tables. Under $Y$ every realization has two choices. I count sixteen tables.

**Theorem 189.1.** Let $X$ and $Y$ be readings on the same finite, equally counted domain, with $Y=f(X)$. Write $\mathcal I(X)$ and $\mathcal I(Y)$ for their points in the entropy cone of the adelic construction [2, 3]. Then

$$
\boxed{d\bigl(\mathcal I(X),\mathcal I(Y)\bigr)^2
=H(X)-H(Y)=\frac{1}{N}\ln\frac{T_Y}{T_X}.}
\qquad (189.3)
$$

The class sizes may be unequal. If class $i$ of $X$ belongs to class $f(i)$ of $Y$, of size $v_{f(i)}$, the count on the right is

$$
\sum_i \frac{w_i}{N}\ln\frac{v_{f(i)}}{w_i}.
$$

Every term is nonnegative. The sum vanishes precisely when both readings preserve the same distinctions. Equation (189.2) proves the counting equality. Section 189.7 proves the distance equality using the geometric properties of the source model.

For the four realizations, the answer is $\tfrac14\ln(16/4)=\tfrac12\ln 2$. For the ninety triples, combine each direction with its reverse. Each class doubles from fifteen to thirty. Every realization now has twice as many substitutes. The squared distance is $\ln 2$.

For three successive readings $X\to Y\to Z$, the ratios of table counts multiply. Therefore

$$
d(\mathcal I(X),\mathcal I(Z))^2
=d(\mathcal I(X),\mathcal I(Y))^2+d(\mathcal I(Y),\mathcal I(Z))^2.
\qquad (189.4)
$$

**I can establish the count that will appear in this Pythagorean relationship before I draw a triangle.** Its interpretation as a sum of squared distances belongs to the geometry of the model.

## 189.4 Where the square enters

In [Addendum 184](addendum-184-area-before-radius-in-mathematics-and-physics.md) a pin plate fits a hole plate when their settings agree. If there are $R(i)$ pin plates and $T(i)$ hole plates at setting $i$, I count $\sum_i R(i)T(i)$ fits. Use two copies of the same table and I count $\sum_i R(i)^2$.

Which table I pair with itself matters. Pairing the original classes of Section 189.1 gives $1^2+1^2+2^2=6$ matches in sixteen trials. The negative logarithm of that fraction is $\ln(8/3)$. The entropy in equation (189.1) is $\tfrac32\ln 2$. The two numbers differ.

I can construct the required table using only tests of class membership. Select one realization as a reference. Take an ordered list of $k$ further realizations, allowing repetition. Record one if every entry lies outside the reference class and zero otherwise. Write $b_X$ for that record.

For a reference in class $i$, exactly $(N-w_i)^k$ of the $N^k$ lists pass. Give each full comparison, including its reference, weight $1/(kN^{k+1})$. Pair the table of zeros and ones with itself.

$$
\|b_X\|_2^2
=\sum_i p_i\sum_{k=1}^{\infty}\frac{(1-p_i)^k}{k}
=\sum_i p_i\ln(1/p_i)=H(X).
\qquad (189.5)
$$

The weights $1/k$ are the coefficients obtained by integrating the geometric series for $1/(1-t)$ from zero to $1-p_i$. This is a mathematical comparison over all list lengths. It requires no physical system to perform infinitely many tests.

If $Y=f(X)$, every list that passes under $Y$ also passes under $X$. The difference $b_X-b_Y$ is again zero or one. Its square counts exactly those tests that cease to pass.

**Theorem 189.2.** The same tests give, for every finite real $q\geq1$,

$$
\|b_X\|_q^q=H(X),\qquad
\|b_X-b_Y\|_q^q=H(X)-H(Y).
\qquad (189.6)
$$

The proof is $0^q=0$ and $1^q=1$. The tests at $k=1$ already determine every class membership relationship. The construction preserves the distinctions themselves as well as their count.

Take $q=1$ and the count is a length. Take $q=2$ and it is a squared length. Take $q=4$ and it is a fourth power. **Enclosing compatibility and recursive replacement permit a squared-length representation. They leave open which power of length will express the count.**

## 189.5 An additional comparison that selects the square

Two unrestricted copies double the entropy. If $r^q=H$, the radius of their joint reading is $2^{1/q}r$. In the adelic construction independent readings are orthogonal and their squared lengths add. The joint radius is therefore $\sqrt{2}\,r$. For a nonzero reading these requirements agree only at $q=2$.

We can arrive at a square without first introducing an angle. Take $n$ independent reversible returns. Each contributes $+1$ or $-1$, and the enclosing rule admits every list once. Retain only the signed imbalance $s$. Assign it an even score $g(s)$ with $g(0)=0$ and $g(1)=c>0$.

**Theorem 189.3.** Require the mean score of the retained imbalance to preserve the sum of the separate scores for every complete collection of sign lists. Then $g(s)=cs^2$ on the integers.

For two returns the imbalances are $2,0,0,-2$. Requiring their mean score to be $2c$ forces $g(2)=4c$. At each succeeding step only the two unanimous lists reach a new absolute imbalance. The required mean determines its score uniquely. Squaring the signed sum meets the requirement at every step. Each diagonal term contributes one and reversing one sign cancels each cross term in the complete count. $\square$

The extra requirement matters. With $g(s)=c|s|$ the four lists are unchanged and the mean is $c$. Even the quadratic score is a different measurement from the entropy of the retained imbalance. With $c=1$ its mean is two. The entropy of the three classes of sizes $1,2,1$ is one and a half bits. The middle class conceals half a bit on average.

## 189.6 The adelic digit comparison

An integer read modulo $p^n$, for prime $p$, has $n$ base-$p$ digits. A reading of the lowest $k$ digits and one of the lowest $l$ digits share $p^{\min(k,l)}$ distinguishable results. They admit $p^{\max(k,l)}$ compatible pairs of results. The first count measures what both can distinguish. The second measures what they can distinguish together.

Use the first count. Its logarithm is $\min(k,l)\ln p$. Give the successive digits decreasing nonnegative integer weights $a_0,\ldots,a_{n-1}$ and put $a_n=0$. This specifies $a_{k-1}-a_k$ copies of the reading of the lowest $k$ digits. Do the same for $b$. Pair each copy on one side with each copy on the other, as in Addendum 184.

**Theorem 189.4.** Counting by pairs of readings and counting by the digit positions they share give the same result.

$$
\sum_{k,l=1}^n(a_{k-1}-a_k)(b_{l-1}-b_l)\min(k,l)
=\sum_{i=0}^{n-1}a_i b_i .
\qquad (189.7)
$$

At position $i$, the sums of the copies reaching that position telescope to $a_i$ and $b_i$. This proves the identity, which also holds for real weights.

The model spreads each digit over a scale interval $(s,ps]$ with $s>0$ [4]. Require that separate intervals contribute additively, that only equal positions at the same scale be paired and that the weight of an interval depend only on the ratio of its endpoints. Write $L(r)$ for the nonnegative weight at ratio $r$. Dividing an interval gives $L(ru)=L(r)+L(u)$ for $r,u\geq1$ with $ru\leq p$. The full interval has weight $\ln p$.

Divide the interval into $d$ equal ratios. The first $m$ pieces have weight $(m/d)\ln p$. Monotonicity extends this result from rational powers of $p$ to every ratio in $[1,p]$. Thus $L(r)=\ln r$. Summing equation (189.7) over intervals gives the digit pairing for step weights. Continuity in the square-integrable norm extends it to the bounded measurable profiles of the model.

$$
G(a,b)=\sum_{i=0}^{n-1}\int_s^{ps}a_i(t)b_i(t)\,\frac{dt}{t}.
\qquad (189.8)
$$

For two digits with unit weights the self-pairing is $2\ln p$. Give the first digit weight two and the second weight one. The self-pairing becomes $5\ln p$. The number of residues remains $p^2$.

**The square records the meeting of two copies at a common digit and scale.** The enclosing comparison specifies what must meet. The arithmetic construction supplies the digits, their order and the scale interval.

## 189.7 Proof of the distance formula for unequal classes

Write $D(U,V)=d(\mathcal I(U),\mathcal I(V))$. I use the following properties of the entropy cone [2, 3].

1. The squared radius of a finite reading $U$ is $H(U)$. The binary calibration is $\ln 2$.
2. If $V$ is determined by $U$, then $D(U,V)^2\leq H(U)-H(V)$. Equality holds when $U$ is uniform.
3. Squared distances add on independent products. This follows by expanding the squared distance between the two independent sums. The cross terms vanish. Relabeling and moving a comparison to a fresh copy of its sites preserve distances.

The second property gives only one inequality for unequal classes. The following comparison recovers the other.

Let $E$ distinguish all $N$ realizations. Write $w_x$ for the size of the class with reading $x$, and put

$$
h=\mathbb E\ln w_X=\ln N-H(X),\qquad
\sigma^2=\operatorname{Var}(\ln w_X).
$$

All means here give each permitted realization one count. Take $n$ independent copies. Put $A=E^n$, $C=Y^n$, and $M=\lceil\exp(nh)\rceil$. For a fixed reading $X^n=x^n$, the class has $m=\prod_i w_{x_i}$ members. Number them $j=0,\ldots,m-1$. Supply an independent uniform label $U$ numbered from zero through $M-1$. Form

$$
R=\left\lfloor\frac{Mj+U}{m}\right\rfloor,\qquad B=(X^n,R).
$$

In each class $Mj+U$ runs once through $mM$ consecutive integers beginning at zero. Every $R$ occurs exactly $m$ times. Thus $R$ is uniform and independent of $(X^n,C)$.

Fixing $A$ permits at most $M/m+2$ values of $R$. Fixing $B$ permits at most $m/M+2$ values of $j$. These bounds follow by counting the intervals of one length that meet an interval of the other length. Conditional entropy is at most the mean logarithm of the number of permitted alternatives. Consequently

$$
\begin{aligned}
\max\{H(A\mid B),H(B\mid A)\}
&\leq \ln 3+\mathbb E|\ln m-\ln M|\\
&\leq \ln 6+\sigma\sqrt n=b_n .
\end{aligned}
$$

Here $\ln m$ has mean $nh$ and variance $n\sigma^2$, and $0\leq\ln M-nh\leq\ln 2$. Applying the second property through the joint reading $(A,B)$ gives $D(A,B)\leq2\sqrt{b_n}$.

Now compare both points with $C$. Uniformity of $A$ gives the first equality below. Independence of $R$ gives the second.

$$
D(A,C)^2=n(\ln N-H(Y)),\qquad
D(B,C)^2=nD(X,Y)^2+\ln M .
$$

Divide the reverse triangle inequality by $\sqrt n$.

$$
\left|\sqrt{\ln N-H(Y)}
-\sqrt{D(X,Y)^2+\frac{\ln M}{n}}\right|
\leq 2\sqrt{\frac{b_n}{n}} .
$$

The right side tends to zero and $(\ln M)/n$ tends to $h$. Squaring the limiting equality and subtracting $h$ gives $D(X,Y)^2=H(X)-H(Y)$. This proves Theorem 189.1. $\square$

## 189.8 Area before radius

Two independent fair binary readings give a final test. In the construction of Section 189.4, one trial avoids both reference classes in one quarter of the cases. Pairing their two test tables gives $\sum_{k\geq1}4^{-k}/k=\ln(4/3)$. In the adelic cone the pairing of the two independent readings is zero.

The two constructions agree on every squared radius and every squared distance between nested readings. They disagree on the angle between these independent readings. That is the failure of identification through counting described in [Addendum 188](addendum-188-what-counting-cannot-identify.md).

**R²D supplies a counting geometry more primitive than the representation of entropy as squared length.** The enclosing relationship defines what can replace what. Counting those permissions determines the quantity the adelic model expresses as a squared distance. The model adds a rule for comparing independent distinctions.

To make the length determine which realizations belong together would be an epiphenomenological projection error. I needed that relationship to calculate the length in the first place.

### Sources and formal verification

1. [*Forty-one theorems*, §5, equation (5.2)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/forty-one-theorems.pdf#page=8), draft of December 19, 2026, prepared under the direction of Michael O. Rubinstein. The entropy formula and the digit pairing are separate statements.
2. Luke Sernau's readable Lean edition, [EntropyCone](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L94-L142) and [Entropy](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Entropy.lean#L270-L293). The cone operation need not admit cancellation. Interpreting all information points as ordinary vectors would impose an extra condition.
3. [Refinement bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L137-L151), [uniform equality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Entropy.lean#L35-L47) and [independent pairings](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L259-L265). The proof in Section 189.7 uses these properties and the radius theorem.
4. [Digit profiles](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/DigitProfile/Basic.lean#L6-L23) and [the pairing law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Laws.lean#L187-L198).
5. Josh E. Baker, *R²D Formal Foundations*, [Addendum 189](https://github.com/r2dscience/r2d-lean/tree/main/Addendum189). The [proof guide](https://github.com/r2dscience/r2d-lean/blob/main/Addendum189/Report.md) identifies the hypotheses and scope of the [Lean proofs](https://github.com/r2dscience/r2d-lean/blob/main/Addendum189/Index.md). The project studies the mathematical implications of the comparisons specified here. It does not construct the adelic model.
