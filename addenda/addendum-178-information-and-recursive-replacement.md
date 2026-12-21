---
r2d_id: "addendum-178"
title: "R²D Addendum 178 — Information and Recursive Replacement"
subtitle: "Information as a Bottom-Up Reading of Top-Down Replacement"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 178
text_status: "authoritative"
review_status: "author_approved"
publication_status: "published"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-18"
revision_date: "2026-12-21"
canon_revision: "2026-09-25"
approval_date: "2026-12-21"
promotion_basis: "explicit_author_authorization_2026-12-21"
---

**Josh E. Baker** · Revised December 21, 2026  
**Status** Author-approved for canon publication

**Information is a metaphor we use to account for replacement.** I can record a change in pressure as a change in voltage and write the voltage as a number. I say that the same information survives these changes of representation when each record preserves the distinction I set out to measure. The physical relationship that gives the distinction its meaning comes first.

## 178.1 The relationship preserved in a measurement

When I measure the work a muscle performs during shortening, I need to know the force the muscle exerts *as it shortens*. The word *as* specifies a relationship my instruments have to preserve.

The same relationship enters the measurement of work by the heart. During ejection the ventricle delivers blood to the circulation. During filling its volume increases again. Over a complete beat the volume can return to its initial value while the ventricle has performed work on the blood.

The work delivered in one pressure–volume cycle is

$$
W_{\mathrm{out}}=-\oint p\,d\mathcal V .
\qquad\text{(178.1)}
$$

Each change in ventricular volume $\mathcal V$ enters the calculation with the pressure $p$ at which that change occurred.

An ideal rectangular loop makes the consequence exact. The ventricle ejects a volume $\Delta\mathcal V$ at high pressure $p_H$ and fills by the same amount at low pressure $p_L$. Pressure changes at fixed volume contribute no work. The four phases have equal durations. A half-cycle shift of the recorded pressure relative to the volume interchanges the pressures assigned to ejection and filling.

| Pairing of the two records | Calculated work |
|:------------------------------------------|:--------------------------------------:|
| Simultaneous measurements | $(p_H-p_L)\Delta\mathcal V$ |
| Pressure displaced by half a cycle | $-(p_H-p_L)\Delta\mathcal V$ |

Every value in both records is preserved. Each instrument records the same sequence of changes. The calculated work reverses sign because the second calculation pairs changes that occurred at different times. Both calculations refer to the same beat.

I can change pressure transducers and recover the same work if the new instrument preserves the calibrated pressures and their correspondence with the changes in volume. I can keep both original instruments and lose that correspondence.

**The information required to measure work includes a relationship between the two measurements. Each instrument can be accurate while the measurement of work is wrong.**

## 178.2 The direction of explanation

In R²D the enclosing boundary defines which differences among realizations leave the identity of the whole unchanged. In the two-state model of Addendum 5, take ten myosin switches with five in each state. Any five can occupy the first state. If I identify each switch, I can distinguish 252 assignments. If I count how many switches occupy each state, all 252 assignments give me the same answer, five and five.

I can make this comparison at a single instant. I need never see one motor take the place of another. At the ensemble boundary the assignments lose their separate identities. Their number becomes the multiplicity of the occupancy state. In the language of the introduction, those 252 ways of realizing a common identity are **One**. I count that state as *one*.

A motor can return to its initial state. Its cycle can recur while the muscle sustains a steady force. Measuring force introduces a different comparison. Under specified conditions many arrangements of the motors can realize the same measured force.

Filling renews the ventricle’s capacity to eject blood. At the boundary of the circulation, many patterns of muscular activity can count as one delivery of blood. The circulation can register that delivery without retaining the separate identity of each molecular path. **This change in what counts across boundaries is recursive replacement.**

This is the meaning of **top-down** in R²D. The enclosing relationship determines which changes belong together as one occurrence. The muscle, valves and blood physically realize the beat. We observe those changes and reconstruct the work of the ventricle. Our reading proceeds **bottom-up**.

The observational inversion of [Addendum 105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md) occurs when we attribute the organization of the whole to the information we recovered from its parts. The pressure and volume records acquire their joint meaning from the beat in which the measurements were made. That physical relationship was already operative before either instrument recorded it.

The same distinction applies when a signal participates in the process. In a pump with an electrically operated valve, a voltage pulse can open the valve. The direction of flow depends on the pressure difference across it. Reversing that difference can reverse the flow through the open passage while the pulse remains identical. Our description of the pulse as an instruction to deliver fluid already assumes the organization of the pump and its surroundings.

<a id="information-required-for-continuation"></a>

## 178.3 The distinctions a crew needs to choose a preparation

A maintenance crew must prepare to remove one of four connections in a network. The network determines which preparations keep it in service. Several requests can admit the same preparation. The crew can act on a partial record whenever one preparation serves every request consistent with that record.

The network has two branches with two connections each. One preparation makes either connection on the first branch removable. A different preparation serves the second branch. With time for just one preparation, the crew needs to know the branch in advance. The exact connection can be identified later.

To reconstruct all the choices available, the crew must distinguish requests whenever their sets of choices differ. To choose one preparation, the crew needs only a choice common to the requests still under consideration. The appendix gives the two criteria and verifies them in the count used in Addenda 171 and 172.

If no single preparation serves all the remaining requests, the crew must distinguish enough of them to choose a suitable preparation by the deadline. The network imposes that requirement on the crew.

## 178.4 Information and the choice of a response

In the network example each connection is equally likely to be selected for removal. The advance signal identifies the pair containing the requested number. Its two possible values designate the pair 1 and 2 or the pair 3 and 4. This reduces the number of equally likely possibilities from four to two.

I can now use Shannon’s measure to describe how much the signal tells the crew about the request number. The mutual information between the request $X$ and signal $Y$ is one bit,

$$
I(X;Y)=H(X)-H(X\mid Y)=2-1=1.
\qquad\text{(178.2)}
$$

The first two cases below differ only in how the four connections are numbered. Three additional links must remain individually removable after preparation. The third case releases that requirement. Appendix B derives the probabilities.

| Condition | Best success without the signal | Best success with the signal |
|:--------------------------------------------|:----------------:|:----------------:|
| Each numbered pair lies on one branch | 1/2 | 1 |
| Each numbered pair spans both branches | 1/2 | 1/2 |
| The additional requirement is released | 1 | 1 |

In the first case the signal identifies the branch. In the second each pair contains one connection from each branch, so the signal leaves the choice of preparation unresolved. In the third a single preparation serves every request. The joint distribution of requests and signals is unchanged.

Shannon’s measure gives the reduction in uncertainty about the requested number. The enclosing conditions determine which differences in that number require a different response. Both calculations are exact.

<a id="persistence-through-replacement"></a><a id="1785-persistence-through-replacement"></a>

## 178.5 What persistence requires

The capacity a persistent organization must renew depends on the demands it must meet and when it must meet them. Immediate readiness for every response is a stronger condition than the ability to supply each response in time. The ventricle has to fill during part of the very cycle that restores its capacity to eject blood.

The distinction matters experimentally. After localized Z-disc damage in human stem cell-derived cardiomyocytes, Müller and colleagues observed a significant decrease in force without a statistically significant change in contraction frequency. A count of contractions alone would have missed the loss of force. Their experiment distinguishes two measures of function.

A separate experiment could first establish which loads a common preparation can accommodate. At fixed warning time, the model predicts greater success when a signal groups loads sharing a preparation than when an equally informative signal groups loads requiring different preparations.

My instruments must preserve the pairing of pressure and volume. The heart must renew the conditions for ejection. The second requirement gives the first its physical meaning.

**The enclosing relationship determines which distinctions survive recursive replacement. Information is our bottom-up reading of those distinctions.**


## Mathematical appendix

### A. Recovery and continuation

Let $x$ denote a beginning and $\mathcal E(x)$ the set of next choices that admit a completion. The available reading $y$ groups together the beginnings in $X_y$. Two different requirements give two different tests.

**Recovery of all permissions.** A reading determines the complete set of permissible next choices exactly when

$$
\mathcal E(x)=\mathcal E(x')\quad\text{for all } x,x'\in X_y .
\qquad\text{(178.3)}
$$

**Selection of one continuation.** A reading permits a choice that works for every beginning giving that reading exactly when

$$
\bigcap_{x\in X_y}\mathcal E(x)\ne\varnothing .
\qquad\text{(178.4)}
$$

The tests apply to every possible reading. In (178.3) the response to a given reading must reproduce a set. In (178.4) it need only select one member common to the sets. Counting the ways of realizing each continuation requires preserving its multiplicity as well.

**Finite verification.** The five marks of Addenda 171 and 172 give a direct comparison. Each letter denotes a reversal of one binary mark. Each mark changes three times in fifteen steps. No pattern of pairwise agreements may recur before the final step. Five successive groups reverse just C, D, E, A and B respectively, measured between each group's endpoints.

With the first two groups of length three and the later lengths free, the eight admissible passages give the following counts.

| First group | Next group ADA | Next group BDB |
|:--------------------|:-----------------:|:------------------:|
| ACA | 0 | 3 |
| ECE | 3 | 2 |

Both beginnings leave only C reversed. The choice BDB works for either. Determining whether ADA is also possible requires distinguishing the beginnings.

Fixing all five group lengths determines when the distinction becomes necessary. For lengths $(3,3,3,3,3)$ the two beginnings require different second groups. For $(3,3,1,1,7)$ they share the next three groups, BDB, E and A, and require different final groups. For $(11,1,1,1,1)$ all sixteen beginnings permit the identical remainder D, E, A, B.

Enumerating the reversals with names, direction and starting point retained gives 4,320 passages. Selecting those with the five specified net reversals in order gives 192 passages and 71 lists of lengths. Of these, 56 fix the beginning. The first required distinction between beginnings occurs at D, E, A and B in 4, 4, 2 and 2 lists respectively. In the other three lists the entire remainder is common to all beginnings.

### B. Compatible preparations and the size of a signal

A preparation $p$ using at most $b$ exchanges makes the demands in $S_b(p)$ serviceable at the deadline. Let $D$ be the finite set of demands. When the sender knows the demand and the signal can be freely designed, the minimum number of distinguishable signal values is

$$
M_{\min}=\min\left\{m\ \middle|\ D=\bigcup_{i=1}^{m}S_b(p_i)\right\}.
\qquad\text{(178.5)}
$$

Each signal value requires a common preparation for the demands it leaves unresolved. Together those preparations must cover $D$. Conversely, assign each demand to one member of a cover that serves it and signal that member. An uncovered demand cannot be served even with perfect identification.

**Network model.** A link reports whether two binary values agree. The parity of differences along a path gives the comparison of its endpoints. Connectivity therefore preserves all pairwise comparisons. Disconnecting a component permits every value in it to reverse without changing any available reading.

A connected simple network of $n$ vertices and $n$ links has one cycle. Its links are precisely the ones removable without losing connectivity. A preparatory exchange removes a link before installing its successor, which retains the original label and may connect a different pair. The requested removal occurs after preparation. Every protected label must be removable individually at the deadline.

**Proof of the probabilities in §178.4.** Attach the branches C–D–E and C–F–G to triangle ABC. Protect the three original triangle labels. Exchanging AC for AE puts both links of the first branch on the cycle. Exchanging AC for AG does the same for the second branch. A cycle covering a link on each branch would need both branch links at C and at least one surviving triangle link at C. A single cycle has only two incident links there. One preparation can therefore cover either branch and no pair spanning both.

With branch pairs numbered $(1,2)$ and $(3,4)$ the signal identifies the branch. With branch pairs $(1,3)$ and $(2,4)$ it leaves one equally likely demand on each branch. Without the signal, a single preparation covers two of the four demands in either arrangement. Releasing protection permits the exchange of AB for EG. The cycle C–D–E–G–F–C then covers all four.

**Theorem 178.1.** For a triangle with $d\ge1$ separate terminal links at C, three protected triangle labels and $b\ge1$ preparatory exchanges,

$$
M_{\min}=\left\lceil d/b\right\rceil .
\qquad\text{(178.6)}
$$

**Proof.** At least $d+2-b$ links remain at C. At most two are on the cycle, so at least $d-b$ remain indispensable when $b<d$. At most $b$ terminal labels can be ready. Conversely, replacing a cycle edge $aC$ by $aw$ for a selected leaf $w$ extends the cycle through $w$ and keeps every previously ready label ready. Any group of at most $b$ terminals can be prepared. Partitioning the demands into such groups attains the bound. $\square$

### C. The capacity to continue

**Nonuniqueness.** With four terminal links and two exchanges any pair can be prepared. Each partition into two pairs suffices. A fact recoverable from either $12|34$ or $13|24$ separately must be constant on each pair in both partitions, hence on all four demands. The requirement fixes the minimum number of signal values while allowing different ways to group the demands.

**Repeated demands.** Without protected labels, immediate removal of any link requires the cycle to contain all links. One preparatory exchange after the request is known suffices for every connected arrangement with $n$ vertices and $n$ links. For a requested link outside the cycle, follow its branch from the cycle vertex $u$ to the far end $w$ of that link. Replacing a cycle edge $ua$ with $aw$ extends the cycle through the requested link. Renew that link in place. If $B_0$ links were initially off the cycle, $k$ serial requests require at most $k+B_0$ exchanges under this rule.

In triangle ABC with CD attached, exchanging AC for BD makes CD removable while AB becomes indispensable. Repeating this operation on the new triangle when required maintains service with one link always indispensable.

**Finite criterion.** We now test whether a crew choosing from the available records can keep the network in service through repeated demands. Let $V$ be the finite set of presently acceptable decision records. Each record specifies the possible next observations, demands and outcomes for every underlying situation still consistent with the record. Define a complete round by the function to be renewed and its deadline.

Let $F(K)$ retain the records in $V$ admitting a next observation and a feasible response to each possible observation. The response must sustain the function throughout the round and end in $K$ for every covered demand and outcome. It may use new observations as they arrive. Indistinguishable histories require the same choice. Absence of warning counts as an observation.

$$
K_0=V,\qquad K_{j+1}=F(K_j),\qquad K_*=F(K_*).
\qquad\text{(178.7)}
$$

Since $F$ preserves inclusion, the sets decrease to a fixed point after at most $|V|$ strict decreases. From the final set an admissible response can be repeated indefinitely. Every indefinitely successful policy must pass every finite test. The criterion establishes the existence of such a policy for records in $K_*$. It allows that other choices may fail.

## Sources and canonical connections

1. Josh E. Baker, R²D, [Part I, §§3.7–8 and Axiom 4](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md), [Part III, §2.11](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iii.md) and [Part IV, §§9.17–20, 9.32 and 10.64](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iv.md). Recursive carry, the interpretation of information and the distinction between local realization and enclosing organization.
2. Addenda [5, §§5–6 and 14–16](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-005-ensemble-replacement-occurs-before-muscle-scale-statehood.md), [94, §6](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-094-life-and-sustained-viable-organization.md), [105](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-105-the-observational-inversion.md), [157](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-157-what-closure-carries-across-a-boundary.md) and [177, §177.9](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-177-what-did-boltzmann-count.html). Motor recurrence, ensemble occupancy, renewal and the observational inversion.
3. Addenda [120, §120.3](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-120-boundary-owned-identity-and-the-algebra-of-recursive-replacement.md), [122, §122.4](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-122-enclosing-compatibility-before-categorical-composition.md), [123, §123.3](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-123-enclosing-possibility-before-model-based-decision.md), [127, §§127.3–6](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-127-the-readability-horizon-of-conscious-agency.md), [139, §139.8](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-139-observational-coherence-across-recursive-backgrounds.md) and [170, §170.5](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-170-what-a-readability-horizon-conceals.html). Complete recovery, common responses and common distinctions.
4. Addenda [171, §§171.2–8](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-171-what-counts-as-one-replacement.html) and [172, §§172.4–5](https://r2dscience.github.io/r2d-canon-publication/addenda/addendum-172-what-does-multiplication-preserve.html). The five-mark construction and its finite enumeration.
5. C. E. Shannon, [*A Mathematical Theory of Communication*](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), *Bell System Technical Journal* **27** (1948), 379–423 and 623–656. See [Addendum 104, §104.3](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-104-the-count-relation-survives-before-state-identity.md) for the normalization of counts.
6. D. Müller et al., [*How Localized Z-Disc Damage Affects Force Generation and Gene Expression in Cardiomyocytes*](https://doi.org/10.3390/bioengineering8120213), *Bioengineering* **8** (2021), 213. See [Addendum 94, §§5–7](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-094-life-and-sustained-viable-organization.md) on renewal and [Addendum 165, §165.12](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-165-muscle-contraction-the-experimental-origin-of-r2d.md) on the pressure–volume loop.
