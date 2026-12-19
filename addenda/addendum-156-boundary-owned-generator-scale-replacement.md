---
r2d_id: addendum-156
title: "Addendum 156 — Boundary-Owned Generator-Scale Replacement"
subtitle: "Faithful Multiplicative Compatibility, Contextual Indecomposability, and Discrete Logarithmic Projection"
source_type: addendum
authority: "addendum"
review_status: "author_approved"
indexable: true
canon_revision_basis: "2026-09-25"
date: 2026-11-22
revision_date: "2026-12-19"
scope: "Finite boundary-owned factor types and complete-context product certificates; exact distinction between reclassification, native replacement, new composites, and independent multiplicative generators; count-only counterowner with identical W, Theta, and P; logarithmic projection of sums and products; conditional arithmetic-prime specialization and generator-rank staircase; limitations of cross-boundary coherence and physical-scale interpretation"
primitive_authority: false
addendum: 156
text_status: "authoritative"
publication_status: "approved_pending_deployment"
canon_revision: "2026-09-25"
approval_date: "2026-12-19"
promotion_basis: "explicit_author_authorization_2026-12-19"
math_representation: "LaTeX"
source_format: "author_approved_markdown"
---

# R²D Addendum 156 — Boundary-Owned Generator-Scale Replacement

*Faithful Multiplicative Compatibility, Contextual Indecomposability, and Discrete Logarithmic Projection*

**Status:** Author-approved for canon publication — December 8, 2026 · Targeted revision approved December 19, 2026
**Canonical basis:** R²D Part I (September 25, 2026); especially Addenda 105, 107, 120, 122, 138–139, and 150–152.  
**Result type:** Exact finite definitions, factor-certification theorem, counterexample, and conditional arithmetic reconstruction. The primitive canon does not, by itself, select the free multiplicative monoid of positive integers or identify prime counts with every physical change of scale.

## Abstract

R²D defines native multiplicity at an enclosing count boundary and replaces subordinate state identities when the boundary changes. Part I establishes multiplication of compatible independent multiplicities, addition across mutually exclusive admitted alternatives, and the logarithmic projection $S=\ln W$. Addenda 120 and 122 show that native identity and complete compatibility cannot be inferred from numerical cardinalities or from independently composed comparison records. They leave open a sharper question: **when does a newly readable enclosing count become an independent multiplicative generator of a subsequent counting landscape, rather than merely a new presentation, a regrouped sum, or a newly admitted composite?**

We specify a finite, boundary-owned **factor type** through its native realization domain and complete contextual compatibility. An exact independent-product certificate requires a complete Cartesian joint admission, faithful native identification of every admitted pair, and preservation of all selected enclosing responses. Within one coherent owner, a *new indecomposable generator* is a nonunit factor type that participates in an independently admitted product, has no certified nontrivial factorization in the current factor system, and has no equivalent predecessor in the certified old system. This criterion is relative to the owner's actual response and product relations; equality of numerical multiplicities does not supply it.

A finite counterexample makes the distinction exact. One owner admits a faithful $5\times3$ product. Another admits fifteen pairs between five native alternatives and four peer alternatives, with three admissible continuations per first-factor state but no complete $5\times3$ subproduct with the specified peer read. Both have $W=5$, $\Theta=15$, and $P=\ln3$, yet only the first certifies that product. A complementary witness shows how a five-valued macrostate assembled as $2+3$ at one boundary can be admitted as an independent factor in a subsequent $5\times3$ comparison. Thus assembling a multiplicity and promoting it to an independent factor are different boundary-owned operations.

In the separately specified free multiplicative arithmetic owner, the new indecomposable numerical generators are exactly the primes; their logarithms form the generators of the additive projection, and their cumulative rank is $\pi(A)$. This yields an exact **discrete numerical generator staircase**, not a proof that every R²D recursive replacement occurs at a prime, that every prime-valued macrostate creates a new physical scale, or that the Riemann hypothesis follows. The result introduces a precise classification of generator-scale replacement without physical geometry, closure, trajectories, or probability as primitives.

---

## 156.1. The missing distinction in recursive replacement

Part I assigns to a count boundary $B$ a native domain $\mathfrak M_B$ of compatible joint peer realizations and a readable map

$$
\pi_B:\mathfrak M_B\longrightarrow\mathcal M_B.
\qquad\text{(156.1)}
$$

For a selected readable class $i$ with positive native multiplicity,

$$
\boxed{W_{B,i}=|\pi_B^{-1}(i)|,\qquad S_{B,i}=\ln W_{B,i}.}
\qquad\text{(156.2)}
$$

A separately specified enclosing owner $L$ admits distinct *enclosing native realizations* compatible with $i$, whose count is $\Theta_{L\mid B,i}$. The canonical across-boundary possibility is

$$
\boxed{P_{B,i}=\ln\frac{\Theta_{L\mid B,i}}{W_{B,i}}.}
\qquad\text{(156.3)}
$$

These quantities count **possible** compatible native records. They are not realized state occurrences $\nu$, structural occupancy $c$, completed-recurrence counts, probabilities, or physical scale coordinates.

The primitive arithmetic of compatible counts includes two different operations:

$$
\boxed{
\begin{aligned}
W_{\mathrm{joint}}&=\prod_a W_a
&&\text{for a complete, faithful independent product},\\
W_{\mathrm{union}}&=\sum_k W_k
&&\text{for mutually exclusive admitted classes}.
\end{aligned}}
\qquad\text{(156.4)}
$$

Their logarithmic projections differ:

$$
\boxed{
S_{\mathrm{joint}}=\sum_a S_a,
\qquad
S_{\mathrm{union}}=\ln \left(\sum_k e^{S_k}\right).
}
\qquad\text{(156.5)}
$$

A new readable multiplicity can arise from a sum without being a product of the selected subordinate counts. Moreover, when a subsequent boundary replaces that classification, its native identification may preserve the distinct old realizations as independent peer distinctions—or identify the entire old readable class as one parent-relative peer type. Numerical equality of the old and new descriptions is not enough to decide.

We therefore distinguish:

1. **Presentation change:** new labels or encodings represent the same target native identities and complete response relationships.
2. **Native recursive replacement:** a larger boundary establishes its own native realization domain and identification, not necessarily preserving the lower-boundary native identities.
3. **Newly admissible independent factor:** a native factor class participates faithfully in a complete joint product defined by a larger owner.
4. **New indecomposable generator:** such a factor is irreducible *within the current complete factor system* and not equivalent to a previously available generator.

The third does not imply the fourth. Neither follows automatically from the second.

## 156.2. Complete contextual factor types

Fix a finite common comparison owner $J$. For each selected readable fiber/type $t$, let

$$
\boxed{F_t=\pi_t^{-1}(t),\qquad w(t)=|F_t|>0.}
\qquad\text{(156.6)}
$$

The symbol $F_t$ denotes distinguishable native realizations at the selected boundary. It does not assert that one subordinate object persists across recursive changes of boundary.

For each $t$, let $\mathscr R_J(t)$ collect the comparison relations and response reads specified by the enclosure $J$ for the selected question. These may include which combinations are admitted or rejected, how native targets are identified, which peer classifications are visible and which continuations are compatible in each context. The count $w(t)$ alone cannot supply these relations.

Two presented factor types are **$J$-equivalent**, written

$$
 t\simeq_J t',
\qquad\text{(156.7)}
$$

when their complete owner supplies a bijective correspondence of native realizations that preserves the declared readable classes, admitted/rejected contextual comparisons, and response identities. A bijection between bare sets of equal size is not, by itself, such a correspondence. This is the profile-preserving identification discipline of Addendum 120.

**Definition 156.1 — Exact independent-product certificate.** A complete enclosing comparison $J$ certifies $h\simeq_J t\otimes_J u$ if all of the following hold:

1. The admitted joint comparison of the selected peer fibers is precisely the Cartesian set $F_t\times F_u$ (every pair is compatible).
2. The target native-identification/read map $\lambda_{t,u}:F_t\times F_u\to F_h$ is a bijection (no missing native realization and no counting of multiple presentations as distinct natives).
3. The declared complete responses of $h$ are those of the corresponding joint pairs, including the peer/context distinctions required by $J$; the certificate is not obtained by joining incomplete projections and accepting spurious pairs.

A certificate identifies the comparison owner and the distinctions it preserves in each context. It does not mean that a product is universally admissible in every larger owner or physical context.

For a certified product,

$$
\boxed{w(h)=w(t)w(u),\qquad S(h)=S(t)+S(u).}
\qquad\text{(156.8)}
$$

**Proof.** The native-identification bijection sends the $w(t)w(u)$ members of $F_t\times F_u$ to distinct, exhaustive members of $F_h$. Taking logarithms proves the second equality. $\square$

Equation (156.8) is a *consequence* of the certificate, not its definition. The converse fails: the equality $w(h)=w(t)w(u)$ does not establish complete independent compatibility.

**Coherence condition.** To speak of products of three or more factors independent of parenthesization, $J$ must also certify exact association of the full joint relation and its native identification. Addendum 122 shows that ordinary composition of adjacent relations cannot supply this automatically. We use $\otimes_J$ below only for products already certified within one coherent complete comparison system.

## 156.3. Finite theorem: factor status is not a numerical count

**Theorem 156.1 — Independent-factor criterion and count insufficiency.** Given a complete owner $J$ and a selected peer pair $(t,u)$, the pair is an exact independent multiplicative factorization in the chosen native representation precisely when it possesses the complete Cartesian admission, bijective native identification, and contextual response preservation of Definition 156.1. When certified, (156.8) follows. Neither equality of numerical multiplicity nor equality of canonical $W$, $\Theta$, and $P$ establishes that certificate.

**Proof.** The positive implication is the cardinality argument above. For the negative implication it suffices to construct two owners with the same numerical counts but different complete joint compatibility. The construction in Section 156.5 supplies such owners. $\square$

This is a representation-sensitive criterion: it decides whether the *given* enclosing owner admits a faithful product of the *specified* peer distinctions. It does not prohibit an unrelated future owner from giving the same total count another valid factorization.

## 156.4. New factors, atoms, and genuine generator-scale replacement

Assume $J$ admits a coherent collection $\mathcal T_J$ of contextual factor classes, including a unit type $\mathbf 1$ of native multiplicity one. Where the indicated complete products exist, write their contextual equivalence classes as $[t\otimes_J u]$.

**Definition 156.2 — Contextual atom.** A nonunit type $g\in\mathcal T_J$ is *multiplicatively indecomposable at* $J$ if there are no nonunit $t,u\in\mathcal T_J$ for which $J$ certifies

$$
\boxed{g\simeq_J t\otimes_J u.}
\qquad\text{(156.9)}
$$

This is an owner's factorization property, not an assertion that the native fiber $F_g$ is physically indivisible or lacks subordinate realizations. With an unrestricted coherent commutative monoid of factor types, it is the usual notion of an atom. In a partial system it is relative to the products $J$ actually admits.

**Definition 156.3 — Operational factor admission.** A nonunit type $g$ is *independently deployable at* $J$ if some nonunit peer $u$ participates with $g$ in a certificate $g\otimes_J u$. An owner may recognize $g$ as a candidate atom without yet admitting any such product. In that case its independent-factor role is not operationally established.

Now compare two recursively related count boundaries with the help of a specified complete enclosing comparison $L$. Let $\mathcal I_{\mathrm{old}\to L}$ be the types or certified products of the earlier boundary that $L$ actually identifies with its current contextual factor types. This is a comparison relation or compatible class mapping; it need not be a state-preserving function between subordinate native domains.

A present factor class $g$ is **inherited** when it is $L$-equivalent to one of these correctly carried old classes. It is **new to the present factor system** otherwise. If the common comparison cannot establish inheritance or its absence, the generator novelty is *undetermined*, not automatically new.

**Definition 156.4 — Boundary-owned generator-scale replacement.** A recursively changed boundary admits a *new independent generator class* $g$ when:

- (G1) $g$ is a nonunit factor type whose independent deployment is certified by the current enclosing owner;
- (G2) $g$ is multiplicatively indecomposable with respect to **all currently certified nontrivial factorizations** in the chosen coherent factor system;
- (G3) the complete across-boundary comparison establishes that $g$ is not equivalent to any inherited old generator or old certified product;
- (G4) the native-identification and contextual response maps preserve this distinction under changes of presentation.

Condition (G2) is essential. A newly admitted factor can be a product of *another newly admitted factor* and an old one; then it is a new composite, not a new irreducible generator.

The decision procedure for a specified finite owner is therefore:

$$
\boxed{
\begin{gathered}
\text{New native class}\\
\Downarrow\\
\text{Independent-product witness?}\\
\Downarrow\\
\text{No certified nontrivial factorization?}\\
\Downarrow\\
\text{Not equivalent to an inherited class?}\\
\Downarrow\\
\text{New independent generator.}
\end{gathered}}
\qquad\text{(156.10)}
$$

**Theorem 156.2 — Exact contextual classification.** For a finite coherent factor system with a complete cross-boundary comparison, Definitions 156.1–156.4 yield a presentation-invariant distinction among (i) equivalent reclassifications, (ii) new native types without independent product admission, (iii) newly admitted but decomposable factors, and (iv) new indecomposable generator types. In case (iv), every certified product with $g$ has the logarithmic contribution $\ln w(g)$ as an independent multiplicative-count factor.

**Proof.** Exact native/contextual equivalence preserves the set of admitted products and the bijections witnessing each product. Hence it preserves independent deployment and existence or nonexistence of certified nontrivial factorization; it also preserves the comparison-based inherited/new distinction. The four stated cases are separated by these conditions, not by presentation labels. If a product is certified, Theorem 156.1 gives $w(g\otimes_J u)=w(g)w(u)$ and $S(g\otimes_J u)=S(g)+\ln w(u)$. In particular $\ln w(g)$ contributes as a term of the log projection without requiring that $g$ be a primitive numerical cardinality or that its constituent native alternatives existed as persistent objects before replacement. $\square$

The four cases identify the selected outcomes of the generator-admission test; they are not an exhaustive partition of every possible partial factor system. For example, an inherited type can acquire new independent deployment, and incomplete contextual comparison can leave novelty or decomposition undetermined. These are separately recorded rather than forced into a new-generator category. The theorem classifies **specified** factor systems. It does not imply that every R²D owner admits a canonical factor system, that a minimal basis is unique in arbitrary partial product algebras, or that the canon determines which products must be admitted.

## 156.5. Counterowner: identical $W$, $\Theta$, and $P$, different independence

Consider one local fiber

$$
F=\lbrace f_1,f_2,f_3,f_4,f_5\rbrace,\qquad W_B=5.
\qquad\text{(156.11)}
$$

Construct two complete enclosing owners. In each, every admitted pair is a distinct enclosing native realization compatible with the single readable local class. Therefore each total pair count below is a native enclosing extension count $\Theta$, not a count of duplicate presentations.

**Owner A — complete independent product.** Let $C_A=\lbrace c_1,c_2,c_3\rbrace$ and admit

$$
\boxed{\Gamma_A=F\times C_A,\qquad |\Gamma_A|=15.}
\qquad\text{(156.12)}
$$

The identity map from the admitted pairs to the enclosing native records is faithful. This is a certified $5\times3$ independent product.

**Owner B — context-dependent compatibility.** Let $C_B=\lbrace c_1,c_2,c_3,c_4\rbrace$. Declare all $20$ pairs candidates, but reject exactly

$$
\lbrace(f_1,c_1),(f_2,c_2),(f_3,c_3),(f_4,c_4),(f_5,c_4)\rbrace.
$$

Thus

$$
\boxed{\Gamma_B\subsetneq F\times C_B,\qquad |\Gamma_B|=20-5=15.}
\qquad\text{(156.13)}
$$

Every row $f_i$ has three compatible peer labels. Every column appears in at least one admitted pair, but **no three peer labels are compatible with all five $f_i$**. The column degrees are $(4,4,4,3)$ rather than the $(5,5,5)$ of a faithful product with a three-valued peer. Keeping the native peer context, Owner B does not certify the $5\times3$ relation.

Both owners have

$$
\boxed{
W_B=5,\qquad \Theta_{L\mid B}=15,\qquad
P_B=\ln\frac{15}{5}=\ln3.
}
\qquad\text{(156.14)}
$$

**Theorem 156.3 — Count signatures cannot select independent factors.** The three numerical quantities $(W,\Theta,P)$, even when computed from the correct native counts, do not determine whether the enclosing compatibility admits an independently readable factor of size three.

**Proof.** Equations (156.12)–(156.14) give identical numbers for the two owners. Owner A is a complete Cartesian product. In Owner B no subset of three of the *declared peer classes* has all fifteen cross-combinations admitted; the incompatibilities remain distinguishable in the complete contextual response. Thus the product certificate differs while the count signature agrees. $\square$

A set-theoretic bijection between the fifteen admitted native records of Owner B and an abstract $5\times3$ set would not repair the failure: it would discard the original peer compatibility/read relation. Addendum 122's warning about spurious joins applies directly.

## 156.6. A five-valued landscape: assembly at one boundary, generator at another

Let the subordinate owner distinguish two disjoint classes of native alternatives,

$$
F_2=\lbrace a_1,a_2\rbrace,\qquad
F_3=\lbrace b_1,b_2,b_3\rbrace.
$$

Its next enclosing readable class groups these alternatives in a disjoint compatible union:

$$
\boxed{F=F_2\sqcup F_3,\qquad w(F)=2+3=5.}
\qquad\text{(156.15)}
$$

The corresponding logarithmic read is

$$
\boxed{S(F)=\ln5=\ln(e^{\ln2}+e^{\ln3}),}
\qquad\text{(156.16)}
$$

not $\ln2+\ln3$. Nothing about the five-valued macrostate requires five primitive subordinate objects or a persistent native identity across boundaries.

Now declare a subsequent enclosing owner that admits all the pairings between the five native alternatives of $F$ (as its selected peer export) and a three-valued peer $C=\lbrace c_1,c_2,c_3\rbrace$, with faithful native identification:

$$
\boxed{F_L\cong F\times C,\qquad w(F_L)=5\cdot3=15.}
\qquad\text{(156.17)}
$$

The logarithmic projection becomes

$$
\boxed{S(F_L)=\ln5+\ln3.}
\qquad\text{(156.18)}
$$

At the earlier boundary, the five possibilities were **assembled by an enclosing sum**. At the later owner, the five-valued classification is **deployed as an independent factor**. If that owner also certifies no contextual decomposition of $F$ into nonunit factors and the preceding comparison establishes its novelty, $F$ is a new generator-scale class under Definition 156.4.

A different, equally admissible recursive replacement could export only *one* new native type representing the old five-valued readable class. Joint composition with $C$ would then have three native combinations, not fifteen:

$$
\boxed{1\cdot3=3.}
\qquad\text{(156.19)}
$$

The two outcomes belong to distinct enclosing owners. The former retains a five-fold peer distinction for a new independent product; the latter replaces it by one parent-relative distinction. Neither is selected by the old number five alone.

**Proposition 156.4 — Assembly does not determine promotion.** A multiplicity assembled by compatible disjoint addition can subsequently be admitted as an independently multiplicative factor, or it can be identified as one parent-relative peer type. Both outcomes are consistent with recursive replacement; only the subsequent complete enclosing compatibility decides.

**Proof.** Equations (156.15)–(156.19) give the two exact native count owners. Neither construction changes the arithmetic identity $2+3=5$; they differ in which exported distinctions the larger owner recognizes and jointly admits. $\square$

## 156.7. Prime integers as a conditional multiplicative projection

Now specialize the abstract factor system to the positive integers with unrestricted, faithful multiplication. This is **a selected arithmetic read**, not a consequence that Part I universally requires integer-valued factor classes to form one free multiplicative monoid.

Let

$$
\boxed{\mathcal N=(\mathbb N_{>0},\times,1).}
\qquad\text{(156.20)}
$$

The nonunit atoms of this commutative monoid are precisely the primes. Indeed, an integer $n>1$ is an atom if and only if there are no $a,b>1$ with $n=ab$.

Unique prime factorization supplies the free commutative representation

$$
\boxed{n=\prod_{p\ \mathrm{prime}}p^{v_p(n)},\qquad v_p(n)\in\mathbb N_0,}
\qquad\text{(156.21)}
$$

with only finitely many nonzero exponents. Under the logarithmic read,

$$
\boxed{\ln n=\sum_{p\ \mathrm{prime}}v_p(n)\ln p.}
\qquad\text{(156.22)}
$$

For a prime $p$, no nontrivial sum of logarithms of **integer multiplicities** can reproduce its logarithm:

$$
\ln p\ne\ln a+\ln b\qquad(a,b\in\mathbb N,\ a,b>1).
$$

This is not a claim about arbitrary real logarithms: allowing freely chosen real factors would remove the arithmetic indecomposability. The projection keeps track of the admissible integer count domain.

**Theorem 156.5 — Prime generator staircase in the complete integer owner.** With $\pi(0)=0$, at integer count capacity $A\ge1$, declare all numerical multiplicative generator counts not exceeding $A$ eligible, and let $\mathcal G_A$ denote the irreducible generators of the complete arithmetic monoid among those counts. Then

$$
\boxed{
\mathcal G_A=\lbrace p\le A:p\text{ prime}\rbrace,\quad
K(A):=|\mathcal G_A|=\pi(A),\quad
K(A)-K(A-1)=\mathbf1_{\lbrace A\ \mathrm{prime}\rbrace}.
}
\qquad\text{(156.23)}
$$

**Proof.** By the definition of atomicity in $\mathcal N$, the eligible irreducibles through $A$ are exactly the primes at or below $A$. Their cardinality is $\pi(A)$. Increasing the capacity from $A-1$ to $A$ changes the set of atoms exactly when $A$ itself is prime. $\square$

Equivalently, start with the multiplicative unit $1$ and admit a new numerical generator only when the next count $A$ cannot be written as a product of previously admitted generators. Induction proves that each such first-missing count is prime: if $A=bc$ with $1<b,c<A$, then both factors were previously constructible and so was $A$; if $A$ is prime, no product of earlier nonunits equals it.

This theorem has a straightforward but significant R²D interpretation: the integer-multiplicative projection has a **discrete generator-rank staircase**. Between prime capacities the numerical factor vocabulary can construct additional composite counts without a new atom. At prime capacities a new logarithmic generator $\ln p$ is needed.

The result does **not** equate an increment of arithmetic capacity $A\to A+1$ with a physical recursion step $B_n\to B_{n+1}$. Operational deployment of a new factor may require a subsequent enclosing owner that admits complete products with nonunit peers. Nor does it show that a prime-valued count cannot be assembled through mutually exclusive additive alternatives as in Section 156.6.

## 156.8. The different meanings of discrete scale change

A boundary change may have many effects that do not coincide with prime generator admission:

| Boundary comparison | What changes? | Does a new generator necessarily appear? |
|---|---|---|
| Equivalent presentation | Labels or descriptions of the same native response | No |
| Readable regrouping | Macrostate partition of a fixed native domain | No |
| Native recursive replacement | Target native identity, peer roles, or complete compatibility | No |
| New certified product | Newly admitted independent factorization | No: the new product may be composite |
| Generator-scale replacement | Independent, indecomposable, noninherited factor type | Yes by the present definition |
| Arithmetic capacity crosses a prime | Generator set of the **complete integer-multiplicative read** expands | Yes in that selected projection |

Three further restrictions are essential.

**First, generator status is boundary-relative.** A factor type of numerical multiplicity six can be contextually indecomposable if the owner does not admit a faithful $2\times3$ factorization. Conversely, a prime-valued native multiplicity may fail the independent-deployment test entirely. Numerical primality and contextual atomicity are different predicates.

**Second, a generator may be newly readable without being a newly created possible realization.** A five-valued class can arise by assembling earlier alternatives and become a factor only at a later comparison. The larger boundary determines this new identity and compatibility; it need not manufacture or track five persistent lower-boundary objects.

**Third, generator rank need not increase monotonically along arbitrary R²D replacement chains.** A later owner can merge formerly distinguished factors, deny earlier products, or impose different contexts. A monotone rank exists only for a specifically coherent *nested* factor vocabulary in which previous generator classes and certified products remain admissible and distinguishable. The arithmetic staircase (156.23) is such a selected nested case.

These distinctions prevent the new terminology from replacing the canon's existing definition of recursive scale or smuggling in a universal privileged physical scale. In the terminology of Addenda 158–163, an increase of parallel closure amplitude need not admit any new independent generator; a changed physical calibration of a ruler, clock, or scaling coefficient need not alter the underlying factor vocabulary. Conversely, a new generator need not establish a new geometric or physical scale without an independent physical dictionary. The generator-rank staircase concerns the declared arithmetic vocabulary, not a universal physical scaling law.

## 156.9. Implications for area-before-radius and the Riemann-hypothesis investigation

The arithmetic specialization gives a count-native projection in which prime numbers are **new indecomposable numerical generators**, and their successive gaps

$$
\boxed{p_{j+1}-p_j}
\qquad\text{(156.24)}
$$

measure separations in numerical count capacity between generator admissions. This is compatible with the area-before-radius epistemology if an enclosing area boundary is independently calibrated by this arithmetic count capacity. That identification has not been proved by the primitive count axioms and is not used in Theorems 156.1–156.5.

Probability is not primitive in the construction. The staircase $K(A)=\pi(A)$ is deterministic. A normalized density or an analytic approximation to it is a downstream read; it is not the mechanism selecting the generator increments. Likewise, the logarithmic arithmetic projection is a statement about $S=\ln W$, not an automatic replacement of the canonical across-boundary possibility $P=\ln(\Theta/W)$.

The construction therefore **does not** prove the Riemann hypothesis. It does not derive the distributional error bounds for $\pi(A)$, the Mertens function, or zeros of the zeta function. Its novel role within the R²D program is narrower: it specifies the missing predicate by which a recursive count system may distinguish a *new independent factor generator* from a merely new read of existing compatible possibilities.

An empirical or mathematical identification of prime-admission events with a specific physical sequence of boundaries would require an independently supplied owner-to-arithmetic read preserving complete compatibility and native identification. An arbitrary assignment of a prime cardinality to a boundary would not suffice.

## 156.10. Results, counterresults, and next selection problem

**Established for the specified finite owners:**

1. A faithful independent-product certificate implies multiplicative native count and additive logarithmic multiplicity, and requires complete Cartesian compatibility plus native/contextual faithfulness.
2. Contextual atomicity, independent deployment, and cross-boundary novelty provide distinct tests. A new independent generator is a special kind of recursive replacement, not a synonym for it.
3. The two explicit owners of Section 156.5 have identical $W=5$, $\Theta=15$, and $P=\ln3$, but only one admits the specified independent $5\times3$ product.
4. A five-valued enclosing count assembled as $2+3$ can be promoted to an independent multiplicative factor in a later $5\times3$ owner, or replaced by one parent-relative peer type in a different owner.
5. Under the **separately declared** complete integer-multiplicative specialization, irreducible numerical generators are exactly primes and the generator-rank increments occur at prime count capacities.

**Not established:** that every R²D boundary has a complete independent factorization; that every categorical product in a mathematical representation is a native physical product; that every prime-valued native multiplicity is a new generator; that composite-valued factor types must be decomposable; that new generator counts always increase along arbitrary recursive changes of boundary; or that a count-area read, physical scale sequence, or prime distribution follows from Part I alone.

The next selection question is:

> **Which complete enclosing compatibility conditions, if any, select a coherent and nested multiplicative factor vocabulary from the general R²D sum-of-products architecture, rather than merely admit such a vocabulary as one valid finite representation?**

This is the necessary step before claiming that the arithmetic prime staircase is an intrinsic scale law of R²D.

## Conclusion

The boundary may assemble a new multiplicity by summing compatible subordinate alternatives, replace its native identity at a larger scale, and subsequently admit that new class as an independent factor of complete joint compatibility. These are three logically different operations. An exact factor certificate concerns **what the owner actually admits and identifies**, not merely which integers can be multiplied to reproduce its cardinality.

The result is a finite, boundary-owned criterion for a discrete *generator-scale replacement*:

$$
\boxed{
\begin{gathered}
\text{enclosing native classification}\\
\Downarrow\\
\text{faithful independently admitted product}\\
\Downarrow\\
\text{contextual indecomposability and noninheritance}\\
\Downarrow\\
\text{new factor generator}\\
\Downarrow\\
\text{additive logarithmic projection }S=\ln W.
\end{gathered}}
\qquad\text{(156.25)}
$$

The count-insufficiency result also anticipates the distinction in Addenda 158–163 between universal primitive closure, specified occurrence scaling, and background-dependent coefficients. In particular, Addendum 162 shows that relative source–background compatibility may survive a change in absolute multiplicity. The numerical counts alone cannot select that complete relationship or its physical coefficient. This is the same enclosing-first discipline as the independent-product certificate.

For the complete positive-integer multiplication owner, the generators are primes. For a general R²D owner, factor identity and atomicity belong to its own native compatibility, and the arithmetic identification remains conditional. This explains *how* primes can mark discrete generator admissions in one exact R²D-compatible projection without asserting that all recursive scale replacements are primes or that the Riemann hypothesis has been derived.

---

## Related canon and addenda

- **R²D Part I:** boundary-relative native multiplicity; independent compatible products versus disjoint compatible sums; $S=\ln W$; canonical $P=\ln(\Theta/W)$; recursive replacement and the distinction between possibility and realized occurrence.
- **Addendum 105:** enclosing organization has causal/definitional priority over subordinate descriptions.
- **Addendum 107:** possible multiplicity and enclosing compatibility are not primitive stochastic probabilities or microscopic forces.
- **Addendum 120:** native-identification maps, response-profile sufficiency, exact aggregation, and conditions for preserving target native identity and counts under replacement.
- **Addendum 122:** complete enclosing compatibility is not generally recoverable by joining adjacent comparisons; correct counts may hide incorrect compatibility relations.
- **Addendum 138:** enclosing-relative indecomposability, contextual primitivity, and nonhereditary complete comparison classes.
- **Addendum 139:** conditions for relational readability and survival of comparisons across boundary replacement.
- **Addenda 150–152:** explicit finite examples distinguishing compatible count, complete process comparison, and possible/realized readings.
- **Standard arithmetic:** uniqueness of prime factorization and the free commutative monoid structure of the positive integers under multiplication. These are mathematical inputs to the specialized arithmetic projection, not consequences of R²D's generic counting axioms.

**Review status:** Author-approved for canon publication — December 8, 2026. The exact factor certificate, current-system atomicity condition, cross-boundary inheritance comparison, and distinction between $S=\ln W$ and $P=\ln(\Theta/W)$ are essential. Removing them would conflate numerical primality with boundary-owned generator identity.
