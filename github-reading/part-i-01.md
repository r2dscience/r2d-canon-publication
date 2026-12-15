# R²D Canon · Part I · Contents and §§1–3.5

[Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-02.md)

## Contents

- 1.0 Abstract
- 2.0 Introduction
- 3.0 The Primitive Counting Structure of R²D
- 4.0 Principles
- 5.0 Readability Limits and Epiphenomenological (EP) Projection
- 6.0 Two Horizons
- 7.0 Discussion
- Appendix A — Formalism of Dimensionless Recursive Counting
- Appendix B — Worked Example: Recursive Counting in a Coin Ensemble
- Appendix C — Symbol Summary
- References

## 1.0 Abstract

---
r2d_id: "canon-p1-1.0"
section_title: "Part I — 1.0 Abstract"
source_type: "canon"
authority: "canonical"
indexable: true
part: 1
canon_revision: "2026-09-25"
source_format: "authoritative_markdown"
unit: "section"
source_canon_snapshot: "2026-09-14"
machine_revision: "2026-09-25-authoritative-md-v1"
prose_source: "R2D Part I v14 freeze constraint decomposition.docx; checked against R2D 9-14-2026 Part I retrieval units"
equation_source: "R2D Part I v14 freeze constraint decomposition.docx (OMML)"
math_representation: "LaTeX"
pdf_page_start: 26
pdf_page_end: 26
semantic_amendment: "2026-09-25-structural-universality-and-domain-mapping-status"
review_status: "authoritative"
---

Recursively Realized Distinguishability (R²D) is a theory of dimensionless recursive counting motivated by observations in active muscle, where structural change tracks the distribution of protein-switch states rather than the trajectory of any individually identifiable switch. R²D asks whether this reflects a more general principle: that physical states are defined by the boundaries within which distinctions are counted.

At any count boundary, a **macrostate** is a readable state and a **microstate** is one compatible joint realization of the immediately subordinate states. Multiplicity counts how many such realizations belong to each macrostate. This definition makes statehood boundary-relative and separates possible structure from its realization: subordinate transitions can change which state is realized, but they cannot create the multiplicity landscape within which that realization is classified.

R²D then proves a second result. The directional support of a local state depends not only on its native multiplicity but also on how many enclosing realizations are compatible with it. Changing only this enclosing compatibility can create, cancel, or reverse local directional support while leaving the local multiplicity landscape unchanged. An exact coin construction provides a finite illustration of both results.

Statistical mechanics supplies the complementary empirical evidence. For more than a century, experiments have shown that changing enclosing thermal, chemical, mechanical, or field conditions changes local state occupancy. Canonical statistical mechanics likewise derives local statistical weighting from the state structure and constraints of the larger system. R²D therefore separates two roles that are commonly conflated: **subordinate dynamics supply realization; enclosing multiplicity and constraint supply organization.** This reverses the conventional bottom-up attribution of causal agency while preserving the successful mathematics of statistical mechanics.

Across boundaries, completed local realizations are recursively reclassified rather than causally assembled upward. R²D further distinguishes exact structural closure from reciprocal realization and proposes that nonreciprocal occurrence around a local cycle is read at the enclosing boundary as nondirectional background.

R²D thus develops a formal enclosing-to-local ontology based on multiplicity, compatibility, realization, closure, and recursive replacement before energy, temperature, probability, force, field, matter, space, or time are introduced. Statistical mechanics has no preferred physical scale and empirically realizes this same architecture across physical systems. R²D therefore treats the primitive macrostate–microstate count architecture as structurally universal wherever scientific states admit distinguishable macrostates and compatible subordinate realizations. What remains domain-specific is the physical mapping by which a particular theory reads that universal architecture. Gravity, quantum theory, biology, cosmology, and other domains must therefore test their proposed R²D mappings; they do not require a separate re-proof of the primitive statistical grammar.

## 2.0 Introduction

---
r2d_id: "canon-p1-2.0"
section_title: "Part I — 2.0 Introduction"
source_type: "canon"
authority: "canonical"
indexable: true
part: 1
canon_revision: "2026-09-25"
source_format: "authoritative_markdown"
unit: "section"
source_canon_snapshot: "2026-09-14"
machine_revision: "2026-09-25-authoritative-md-v1"
prose_source: "R2D Part I v14 freeze constraint decomposition.docx; checked against R2D 9-14-2026 Part I retrieval units"
equation_source: "R2D Part I v14 freeze constraint decomposition.docx (OMML)"
math_representation: "LaTeX"
pdf_page_start: 27
pdf_page_end: 37
semantic_amendment: "2026-09-25-causal-architecture-and-structural-universality-synchronization"
review_status: "authoritative"
---

The question is simple.

**Why do we use additive mathematics to describe a universe within which distinguishable multiplicities compose multiplicatively?**

Science starts with counting. But counting is usually introduced after the things being counted have already been defined. Once a set of objects and a count domain are given, addition is natural: one object plus another produces a larger count. However, that does not explain how a distinguishable whole arises from subordinate realizations.

At every nonprimitive count boundary, a distinguishable state can be realized in multiple compatible ways by subordinate states. Mutually exclusive possibilities within one count domain add. Compatible possibilities that jointly realize a larger state multiply. Their logarithms transform that multiplicative structure into additive coordinates.

The whole is therefore not primitively the arithmetic sum of its parts. It is the multiplicity of compatible ways in which subordinate distinctions can realize the whole. This distinction is familiar in statistical mechanics (1--4). A macrostate is not defined by adding its microstates. Its multiplicity counts how many microscopic realizations belong to it. Yet the causal interpretation of this structure has usually remained mechanistic: microscopic transitions are treated as the agents through which the system evolves toward macroscopic states of greater statistical weight (1, 5).

R²D separates two relations that the conventional mechanistic interpretation joins. A subordinate transition can change which realization is occupied. It cannot create the multiplicity landscape within which that realization is classified. This follows generally from the definitions. At a fixed boundary $B_{n}$, the compatible formal microstate domain and its macrostate classification define

$$W_{n,i} = \left|\pi_{n}^{-1}(i)\right| .$$

Changing realization does not change this cardinality unless the boundary-defined count domain or classification itself changes.

A second result follows from the enclosing compatibility relation. For two local alternatives, the complete compatible-count difference is determined jointly by native local multiplicity and the multiplicity of compatible enclosing extension. Because the enclosing extension relation can change while the native local landscape remains fixed, enclosing compatibility can create, cancel, or reverse the directional support of the local alternatives without changing their native multiplicities.

These are general results of the R²D formal architecture.

The coin construction developed later provides a finite exact realization of them. It makes visible, without energy, force, probability, or dynamics, both the invariance of local multiplicity under realization and the ability of enclosing compatibility to reverse local directional support.

Statistical mechanics then supplies the empirical complement: changing enclosing thermal, chemical, mechanical, or field conditions changes the relative realization of local states.

Together these results establish the formal causal ordering that follows from the R²D state definitions and enclosing-compatibility theorem:

**The enclosing relation organizes which realization is favored. The subordinate process determines how that realization occurs.**

Statistical mechanics then supplies the empirical realization of this ordering across physical systems without assigning it a preferred scale.

### 2.1 Multiplication Beneath Addition

The relation

$$S = \ln W$$

is ordinarily introduced as an equation for entropy. R²D reads it first as a statement about counting. If compatible multiplicities compose,

$$W_{joint} = \prod_{a}W_{a},$$

then

$$\ln W_{joint} = \sum_{a}\ln W_{a}.$$

Logarithmic addition is therefore the additive reading of multiplicative composition. This relationship is more primitive than any particular thermodynamic interpretation. Multiplication describes the number of compatible ways a joint realization can occur. The logarithm converts that multiplicative structure into an additive coordinate. The distinction matters because additive mathematics can describe a system with extraordinary precision while concealing the count structure beneath the coordinate.

R²D does not reject additive mathematics. It asks what addition is measuring. At the primitive level, two operations are sufficient to generate much of the mathematical structure used later in science: **compatible possibilities multiply;** **mutually exclusive alternatives add.** Logarithms make the first readable through the second.

Units can subsequently be assigned to these additive coordinates. Entropy, energy, chemical potential, action, frequency, probability, curvature, and other familiar quantities may then become measurable physical readings of relations that began as dimensionless count structure.

Science is not made of units. Science uses units to read primitive counts. R²D begins before units are assigned.

### 2.2 The Empirical and Conceptual Origins of R²D

R²D originated in active muscle. A contracting muscle is a locally cycling system that converts an externally maintained asymmetry into force, shortening, heat, and structural change. The molecular transitions involved in contraction are themselves realized under chemical and mechanical conditions defined outside the individual molecular transition (6--8).

Following the source of asymmetry repeatedly encounters another enclosing relation on a larger scale. This motivated a simple question: **Does the subordinate event generate the direction of change, or does it realize a direction defined by a larger organization?**

Simultaneous measurements of force and protein-switch distributions in active muscle motivated the second interpretation (9--12). The experimentally readable structural change tracked the distribution of switch states across a multiplicity landscape rather than the trajectory of an individually identifiable switch. Individual molecular transitions remained necessary for contraction, but the ensemble relation---not the trajectory of one switch---was the structural quantity that changed with force and closure.

This suggested that mechanism and causal organization might not be identical (13--16). A molecular transition can describe how a structural change is realized without necessarily defining why that realization is favored. The same distinction appears much more broadly in science.

Whole-system relations have repeatedly been established before subordinate mechanisms were proposed to explain them. Kepler described orbital regularities before Newtonian dynamics (17). Carnot described cyclic thermal organization (18) before microscopic theories of heat (18, 19). Hill described reproducible relations among force, shortening, and heat (7) before molecular models of contraction (20, 21).

These histories do not prove that whole-system relations are causally primitive. They show that successful science does not require causal explanation to begin with the smallest readable object.

Boltzmann introduced the deeper mathematical clue (22). Statistical mechanics relates macroscopic states to the number of microscopic realizations compatible with them. Multiplicity therefore determines the structure of the macroscopic state space. But this creates a causal problem that is easy to overlook. **Microscopic transitions can move realization through that state space. They cannot create the multiplicity of the states through which they move.**

The formal R²D definitions make the distinction exact. Multiplicity is defined by the boundary-relative classification of compatible realizations and therefore cannot be generated by the particular transitions that subsequently realize it. The enclosing-compatibility relation adds a second theorem: while the native local multiplicity landscape is held fixed, varying only compatible enclosing extension can create, cancel, or reverse the complete directional count relation between local alternatives.

The coin construction is an exact finite illustration of these general results. Individual coin transitions change realization and occupancy but cannot generate the ensemble multiplicity landscape. Recursively composing ten already-defined local landscapes then shows explicitly how enclosing compatibility can reverse the directional support of a local transition without restoring the subordinate coin identities as primitive objects.

Statistical mechanics supplies the complementary empirical result. The formal enclosing-to-local architecture derived by R²D is not merely mathematically possible. Local state occupancies respond reproducibly to enclosing conditions. Temperature, applied fields, chemical potential, pressure, mechanical constraint, and related relations alter which local states are preferentially realized. Canonical statistical mechanics expresses the same organization mathematically by deriving the relative weighting of local states from the state structure and constraints of the larger system.

R²D therefore does not merely observe that statistical mechanics resembles a recursive count theory. It formally exposes the primitive count architecture beneath an empirically established statistical relation. The coin construction removes energy, temperature, force, field, matter, and probability and demonstrates that unequal enclosing compatibility alone is sufficient to create directional count support among local alternatives. The resulting causal architecture is not an additional assumption imposed on the count structure. It follows from the definitions of boundary-relative statehood together with the enclosing-compatibility result:

**the enclosing relation defines the organization of local realization; subordinate transitions realize that organization.**

A formal microstate has microstate meaning only relative to the enclosing boundary that defines the compatible realization domain and its classification. A subordinate transition therefore cannot be logically prior to the state relation required for it to possess microstate identity at that boundary. Likewise, a local transition cannot be sufficient to define a directional relation that can be created, cancelled, or reversed by changing enclosing compatibility while the native local landscape remains fixed.

The conventional mechanistic hierarchy commonly assigns causal priority in the opposite direction because subordinate events are directly observable and necessary for the change. Necessity for realization does not establish primitive causal priority. A competing bottom-up account must therefore provide an alternative formal definition of the macrostate–microstate relation, or an equivalent whole–part state architecture, from which bottom-up causal sufficiency follows.

### 2.3 What Is R²D?

R²D is a theory of boundary-indexed recursive counting. A boundary is not necessarily a physical surface. It is the relation that defines a count domain. It determines which differences are distinguishable, which subordinate realizations are mutually compatible, which compatible realizations belong to the same readable state, and which completed local processes count as realizations of an enclosing occurrence.

Statehood is therefore boundary relative. A state does not first exist independently and then acquire a boundary label. The boundary defines the count domain within which that state has meaning. Within a boundary, R²D distinguishes three count structures that are often conflated.

**Multiplicity** is possible count. It is the number of compatible joint realizations classified as a distinguishable macrostate. **Occurrence** is realized count. It counts realized instances within the specified count domain. **Occupancy** is realized structure. It records how occurrence is distributed among the available macrostates.

A formal microstate at boundary $B_{n}$ is one compatible joint realization of the peer subordinate boundaries. A macrostate is the boundary-defined classification of such microstates. Multiplicity therefore belongs to the classification structure itself. This distinction is central. A realized transition can change occurrence or occupancy. It does not thereby change the multiplicity of the macrostate being occupied.

R²D uses **possibility**, $P$, in a more specific across-boundary sense. Possibility does not mean local multiplicity itself. It is the logarithmic measure of how the realizations associated with a local state extend compatibly into the enclosing boundary. Thus: **multiplicity describes how many local realizations belong to a state;** **possibility describes how those local realizations participate in enclosing realizations.**

Unequal enclosing extension gives local alternatives unequal directional possibility. Probability is subsequent to both. It is a normalized reading of possible or realized count, not the primitive source of those counts.

The recursive architecture is not bottom-up construction. An enclosing occurrence defines which joint peer realizations are compatible with it. The subordinate processes through which that occurrence is realized remain locally readable at their own boundaries. When a completed local realization is instead read from the enclosing boundary, its peer-specific path no longer retains the same count meaning.

R²D calls this boundary-relative change in count meaning **recursive carry**. Recursive carry is not causal transport upward. It is reclassification. The causal and recursive relations therefore have different directions:

**enclosing organization → compatible local realization;**

**completed local realization → new enclosing count meaning.**

The first concerns causal definition. The second concerns boundary-relative readout.

This differs from ordinary coarse graining. A subordinate state is not merely hidden while preserving an unchanged ontological identity. Changing the count boundary changes which distinctions define a state. A macrostate transition readable at one boundary can become a microstate transition relative to the next. A completed peer closure can remain consequential after boundary change while its internal path and source identity cease to be readable as the same objects.

R²D is therefore not a theory in which larger things are constructed by adding smaller independently causal things. Enclosing boundaries define distinguishable wholes and the compatible subordinate realizations through which those wholes are locally realized.

#### 2.3.1 Relation to Existing Scale-Dependent Frameworks

R²D is not the first framework to challenge the idea that one fixed set of microscopic variables provides the natural description of nature at every scale. Several major developments in twentieth-century physics established that changing scale can change the variables, state descriptions, and mathematical relations through which a system is most naturally represented.

Kadanoff's block-spin construction provides a particularly close precedent (23). Microscopic spins are grouped into cells and replaced by collective variables defined at the larger scale. Wilson's renormalization group (24) made this scale transformation systematic, showing how effective descriptions change under repeated rescaling and how microscopic details can become irrelevant to large-scale behavior. The larger-scale theory is therefore not obtained simply by retaining every microscopic variable and following it more carefully; a new description emerges under the scale transformation. Effective field theory makes a related point from another direction. Degrees of freedom relevant to one energy domain need not remain explicit in another, and sufficiently heavy degrees of freedom can decouple from low-energy behavior except through their residual effects on effective parameters (25).

Physicists have also drawn broader conclusions from these developments. Anderson argued that knowledge of microscopic laws does not by itself make the behavior of increasingly complex levels a trivial construction from below; new organizing principles become relevant as scale and organization change (26). Laughlin and Pines similarly emphasized the importance of emergent organizing principles in many-body physics and questioned the assumption that a fundamental microscopic equation is, by itself, the scientifically complete explanation of higher-level organization (27). The conceptual consequences of renormalization for reduction, scale dependence, and the relations among physical descriptions have likewise been examined explicitly by Cao and Schweber (28).

R²D belongs to this intellectual lineage, but it makes a different and more primitive claim. Renormalization and effective theories ordinarily begin with a microscopic state description and determine how its effective representation changes with scale. R²D instead asks what makes a state a microstate or a macrostate in the first place. Its answer is boundary-relative: a formal microstate at $B_{n}$ is one compatible joint realization of the immediately subordinate boundaries, while a macrostate is the classification of those realizations defined and readable at $B_{n}$. Changing the count boundary therefore changes not merely the resolution or effective parameters of a persistent state description, but the count domain relative to which state identity itself is defined.

For this reason, **recursive replacement should not be identified with renormalization-group coarse graining**, even though the renormalization group provides an important mathematical precedent for it. R²D does not claim that a subordinate state is simply neglected, averaged, or integrated out while retaining an absolute microscopic identity beneath the new description. Its claim is that microstate and macrostate are themselves boundary-indexed categories. A transition readable as a macrostate transition at one boundary has microstate meaning relative to the next; a completed subordinate realization may remain consequential after the boundary changes without remaining the same readable state, source, or path.

The distinction becomes still sharper when direction is considered. Renormalization, emergence, and effective-theory arguments establish important forms of scale dependence and higher-level autonomy. R²D adds a specific across-boundary count relation: compatible enclosing extension can be changed while the native local multiplicity landscape remains fixed, and that change can create, cancel, or reverse the directional support of a local alternative. The proposed novelty of R²D is therefore **not** the general observation that different scales require different descriptions, nor the philosophical claim that "more is different." It is the attempt to derive boundary-relative statehood, recursive replacement, and enclosing directional organization from one dimensionless theory of recursive counting.

The frameworks above should therefore be understood as precedents rather than competitors. They demonstrate that physics has repeatedly encountered descriptions in which scale change reorganizes the relevant ontology and weakens simple reduction from larger-scale behavior to microscopic detail. R²D asks whether a single primitive reason lies beneath those observations: **changing the count boundary changes what is being counted.** The next section develops the additional relation required to make that boundary dependence directional.

### 2.4 Possibility, Retention, and the Direction of Realization

A local multiplicity landscape defines which states are possible. It does not, by itself, determine which state will be preferentially realized. That distinction follows directly from the coin construction. The same native local multiplicity landscape can participate in different enclosing conditions, and those different conditions can alter or reverse the complete directional support of the same local transition. Direction therefore requires an across-boundary relation.

A local state can participate in many realizations of an enclosing whole. If two local alternatives possess equal enclosing compatibility, the enclosing boundary supplies no directional preference between them. If their compatible enclosing extension differs, one alternative has greater enclosing count support.

R²D calls the logarithmic difference in that enclosing compatibility **directional possibility**. This relationship is not introduced merely to reproduce familiar statistical mechanics. R²D formally demonstrates it from recursive counting.

Its physical significance is independently established by statistical mechanics, where changing enclosing thermal, chemical, mechanical, or field conditions changes local state occupancy. The familiar statistical relations are therefore domain-specific realizations of an enclosing-to-local count architecture that can be defined before those physical quantities are introduced.

Enclosing constraint supplies a second relation. Its productive component retains part of the directional possibility against local distinguishable change. The background-associated component does not enter local retention; it contributes only to the total enclosing constrained realization described by the R2D law. The resulting local asymmetry is

$$\Delta A = \Delta P - \Delta R.$$

This asymmetry biases how occurrence is expressed as occupancy. The primitive causal sequence is therefore not an object being pushed through a pre-existing landscape by a subordinate mechanism.

Instead, native multiplicity defines the available local possibilities; enclosing compatibility defines their directional support; productive constraint determines how much of that directional relation is retained; subordinate occurrence realizes the resulting occupancy change.

This is the meaning of the phrase: **Possibility pulls occupancy.**

The same architecture applies to closure. A completed local path can return to its initial macrostate while the enclosing relation organizing the opposed legs does not return to the same condition. Native multiplicity can therefore close while enclosing possibility remains asymmetric.

Local closure does not imply enclosing reversal. An enclosing occurrence defines the compatible local closures through which it is realized. Those closures do not independently accumulate upward to create the enclosing occurrence. After local completion, recursive carry changes how that realization is counted from the enclosing boundary.

Irreversibility introduces another distinction. Even when native multiplicity closes exactly, opposed branches need not realize occurrence count with equal directional efficiency. R²D calls the resulting logarithmic nonreciprocity **occurrence-count loss**. No count is destroyed. The local state can return while realization around the cycle remains nonreciprocal.

R²D's Second Law proposes that this nonreciprocity has a complementary enclosing reading as nondirectional background.

Thus, four relations that are often compressed into one causal narrative are separated: **the enclosing relation defines what is favored;** **the subordinate structure determines how it is realized;** **recursive carry determines how a completed realization is reclassified across boundaries;** **irreversibility determines whether opposed realizations are reciprocal.**

Section 3 develops these distinctions formally.

### 2.5 From Recursive Count to Scientific Description

Part I develops this architecture before physical units are introduced. It does not begin with energy, temperature, force, time, probability, matter, field, or spacetime. It begins with count boundaries, compatible realizations, multiplicity, logarithmic count difference, occurrence, occupancy, enclosing possibility, constraint, closure, and recursive carry.

Later parts ask whether familiar scientific quantities can be recovered as boundary-specific physical readings of these relations. Entropy reads logarithmic multiplicity. Work is proposed to read distinguishability retained against productive constraint. Heat is proposed to read dissipative realization. Physical time and rate are proposed to read recurrence relations among completed realizations; the logarithmic state-occurrence coordinate τ remains an occurrence statistic rather than a clock. Probability reads normalized unresolved possibility. Spacetime is proposed to read recursive count geometry.

These mappings are not assumed in Part I. They are the empirical and theoretical burden of the later program. The claim is therefore not that all sciences study the same objects. They do not. The claim is that apparently different scientific objects may become countable through the same primitive operations.

The domain changes. The units change. The readable ontology changes. The primitive count grammar does not.

### 2.6 Scope, Logical Status, and Empirical Burden

Part I develops R²D as a theory of dimensionless recursive counting. Its claims do not all have the same logical status.

The first level is **mathematical and ontological structure**.

Once a count boundary, compatible realization domain, and classification rule are defined, multiplicity follows exactly. A formal microstate has microstate identity only relative to the enclosing boundary-defined domain and classification in which it is a microstate. Subordinate realization therefore cannot create the state ontology required for it to possess microstate meaning. The formalism further establishes that local directional support depends separately on compatible enclosing extension. Holding native local multiplicities fixed while varying enclosing compatibility can create, cancel, or reverse the complete directional count relation.

These are general results of the R²D framework. Appendix B supplies a transparent finite realization of them. The results formally exclude subordinate transitions as a sufficient source of either the multiplicity structure or the enclosing directional relation they realize. Enclosing-to-local causal organization is therefore not imported as a separate top-down assumption; it is the causal ordering implied by boundary-relative statehood and enclosing-compatible directionality.

The second level is **structural universality and empirical statistical realization**.

The macrostate–microstate relation is a count relation, not a designation of physical scale. Statistical mechanics has no preferred physical scale: electrons, molecules, proteins, coins, cells, and larger ensembles may all occupy the same formal macrostate–microstate architecture while the physical identity of the counted states changes. Wherever a scientific description admits distinguishable macrostates and compatible subordinate realizations, the primitive relation has the same form.

Statistical mechanics supplies the corresponding empirical realization. Experimentally changing enclosing thermal, chemical, mechanical, or field relations changes local occupancy, while canonical statistical mechanics derives local weighting from the compatible state structure and constraints of the larger system. R²D therefore treats the primitive statistical architecture as structurally universal. A counterexample must identify a scientific state that cannot be represented through a boundary-defined macrostate and compatible subordinate realizations, or supply alternative formal definitions from which a different state architecture follows.

The third level is **domain-specific physical mapping and additional realization postulates**.

Part I makes additional postulates concerning how possible multiplicity is realized as occurrence and occupancy, how asymmetry biases occupancy, how finite closure produces directional occurrence-count efficiency, how representative local closure geometry relates to an enclosing occurrence, and how local occurrence-count nonreciprocity is read at the enclosing boundary. Later parts also propose physical readings of the primitive count coordinates in thermodynamics, quantum theory, gravity, biology, cosmology, and other domains.

These propositions and mappings do not follow from structural universality alone. They remain independently testable. A failed gravity, quantum, biological, or cosmological mapping would challenge that mapping and any claims that depend on it; it would not by itself overturn the universal macrostate–microstate count architecture.

The empirical burden is therefore specific rather than repetitive. R²D need not re-establish the primitive statistical grammar independently at every scale. It must show that proposed domain-specific readings preserve the successful local mathematics and observations without redefining the primitive count relations, and it must revise or reject mappings that fail those tests.

R²D would fail at its core if the definitions of macrostate and microstate were shown to be inadequate, if a scientific domain required a state architecture that could not be represented by them, or if an alternative formal state relation demonstrated bottom-up causal sufficiency. Domain-specific realization postulates and mappings have their own additional failure conditions: native multiplicity must structure occurrence as proposed, local asymmetry must organize occupancy where claimed, equivalent peers must satisfy the closure geometry required by the R²D law where applicable, and occurrence-count nonreciprocity must correspond to the proposed enclosing background relation where that mapping is asserted.

The central questions of Part I are consequently:

**What boundary defines the count?**

**What multiplicity defines the possible state?**

**What enclosing relation favors one realization over another?**

**How is that relation realized locally?**

**How is a completed realization reclassified when the count boundary changes?**

And, beneath them all:

**Have we mistaken the mechanism that realizes a relation for the cause that organizes it?**

\*\*\*\*

---
r2d_id: "canon-p1-3.0"
section_title: "Part I — 3.0 The Primitive Counting Structure of R²D"
source_type: "canon"
authority: "canonical"
indexable: true
part: 1
canon_revision: "2026-09-25"
source_format: "authoritative_markdown"
unit: "section"
source_canon_snapshot: "2026-09-14"
machine_revision: "2026-09-25-authoritative-md-v1"
prose_source: "R2D Part I v14 freeze constraint decomposition.docx; checked against R2D 9-14-2026 Part I retrieval units"
equation_source: "R2D Part I v14 freeze constraint decomposition.docx (OMML)"
math_representation: "LaTeX"
pdf_page_start: 38
pdf_page_end: 89
semantic_amendment: "2026-09-25-universal-statistical-architecture"
review_status: "authoritative"
---

Recursively Realized Distinguishability (R²D) establishes a dimensionless language of recursive counting. It does not assume energy, force, field, spacetime, temperature, probability, or matter as primitive. These quantities appear later as domain-specific readings of count relations.

R²D begins with a foundation of mathematics: **Counting requires distinguishability.**

## 3.0 The Primitive Counting Structure of R²D

### 3.1 The Founding Principle -- Boltzmann's Dimensionless Count

Boltzmann's entropy as originally proposed (1) counts distinctions

$S = \ln W$.

Multiplicity $W$ is a distinguishable degeneracy count that replaces subordinate distinctions. Because the argument of an exponential

$$W = e^{S}$$

must be dimensionless, primitive entropy must be dimensionless.

Physical laws assign units of measure (e.g., energy, space, and time) to the logarithm of primitive counts. This creates coordinate systems along which measured units add. It also hides the primitive multiplicity beneath those measurements.

The goal of R²D is not to deny the usefulness of continuous coordinate systems. It is to define the primitive multiplicity underlying those coordinate systems.

### 3.2 A Boundary Defines What Is Being Counted

Statistical mechanics has no preferred physical scale. The same counting architecture can describe an ensemble of electrons, each having two distinguishable states; an ensemble of proteins, each having two distinguishable states; or an ensemble of coins, each having two distinguishable states. Nothing in the combinatorics requires one of these objects to be more fundamentally microscopic than another. What changes is the count boundary and, with it, the identity of what is being counted.

This observation places unusual importance on two familiar words: **macrostate** and **microstate**. The most consequential step in R²D is therefore the simplest: the formal definitions of these two words.

R²D defines a macrostate as a distinguishable state readable at a count boundary $B_{n}$. A formal microstate relative to that boundary is one compatible joint realization of the immediately subordinate peer boundaries.

These definitions are the logical fulcrum of Part I. They do not merely provide terminology for a theory developed elsewhere. Once macrostate and microstate are defined as boundary-relative count relations, much of the subsequent R²D architecture follows.

**Principle — Universal Statistical Architecture**

A macrostate–microstate relation is a count relation, not a designation of physical scale. Wherever a scientific description identifies a distinguishable state readable at a boundary and compatible subordinate realizations relative to that boundary, the relation has the same primitive form:

$$
\pi_n:\mathfrak{M}_n\to\mathcal{M}_n,
$$

with native multiplicity

$$
W_{n,i}=\left|\pi_n^{-1}(i)\right|.
$$

Statistical mechanics has no preferred physical scale. The physical identity of the counted states may change from electrons to molecules, proteins, cells, organisms, or larger systems, but the macrostate–microstate count relation does not thereby become a different kind of mathematics. The boundary changes. The readable ontology changes. The primitive statistical architecture does not.

R²D therefore treats this primitive architecture as structurally universal wherever scientific states admit a macrostate–microstate relation. Statistical mechanics supplies the empirical realization of that architecture across physical systems without assigning it a preferred scale. Structural universality does not imply that every proposed R²D physical mapping is correct. Gravity, quantum theory, biology, cosmology, and other domains may read the same primitive relation through different physical coordinates, and each proposed mapping remains independently testable.

A counterexample to the primitive architecture must therefore do more than provide a successful local mechanism or a different physical vocabulary. It must identify a scientific state that cannot be represented through a boundary-defined macrostate and compatible subordinate realizations, or supply alternative formal definitions of macrostate and microstate from which a different state architecture follows. Until such an alternative is supplied, primitive bottom-up causal priority is not established by microscopic terminology, local dynamics, temporal ordering, or predictive success alone.

A microstate is not an intrinsically microscopic object. It has microstate meaning only relative to the boundary that classifies it. If a transition has microstate meaning relative to $B_{n}$, then resolving that transition requires changing to the subordinate boundary at which the same distinction has macrostate meaning. Increased resolution therefore does not reveal the same state while preserving its classification. It changes the count boundary and hence changes what the state is. The primitive observer effect follows immediately. So does the many-body problem: $B_{n}$ can define and classify a compatible joint subordinate realization without individually resolving the peer transitions through which that realization occurs. Recursive replacement follows for the same reason. Changing scale changes the count domain rather than merely exposing additional detail within an unchanged ontology.

The consequences extend still further. If different recursively related count coordinates cease to remain jointly readable as the boundary changes, readability horizons necessarily appear. The later gravitational and black-hole interpretation of one such horizon does not begin with spacetime or gravity. It begins here, with the fact that state identity and readability are boundary relative. Likewise, the quantum interpretation developed later does not begin by declaring microscopic objects intrinsically uncertain. It begins with the loss of one class of distinction under recursive change of count boundary.

For this reason, a critical reader should focus first and foremost on the formal definitions of macrostate and microstate. If these definitions are wrong, the architecture built upon them fails. If they are accepted, most of what follows is not independent assumptions but necessary consequences of boundary-relative statehood.

A familiar counter example assigns directional asymmetry directly to a microstate transition relative to $B_{n}$. The attempt fails within the R²D definitions because a microstate transition is not individually distinguishable at the boundary relative to which it is a microstate transition. Its distinguishable interval is therefore not defined there as a readable local step. To assign asymmetry to that transition, the observer must change to the subordinate boundary $B_{n - 1}$, where the same change is now a readable macrostate transition.

At that boundary its asymmetry can be defined. But its directional possibility is then determined from compatibility with its enclosing boundary $B_{n}$, and its retention is determined by the productive component of enclosing constraint. Thus, moving the proposed causal asymmetry "down into the microstates" does not escape the recursive architecture. It simply moves the count boundary:

$$\text{microstate~asymmetry~at~}B_{n} \longrightarrow \text{macrostate~asymmetry~at~}B_{n - 1} \longrightarrow \text{enclosing~definition~from~}B_{n}.$$

One could instead postulate an intrinsic directional bias attached to formally defined microstate transitions. But this introduces a new primitive not supplied by the statistical state definitions. Worse, different microstate transitions belonging to the same readable macrostate transition may carry different intrinsic biases. Those subordinate biases cannot determine a unique macrostate direction without an additional rule specifying which transitions are compatible and how their directional contributions are related. That rule again belongs to the enclosing count boundary. If the subordinate biases are chosen so that their aggregate already reproduces the enclosing direction, then the enclosing organization has merely been encoded as an external field that acts on microstate transitions through mysterious laws.

The alternative therefore does not restore bottom-up causal priority. Asymmetry cannot be pushed below a boundary without changing the boundary from which it is defined.

This is why the absence of a preferred physical scale in statistical mechanics is not incidental. An electron, a protein, and a coin can each function as a subordinate two-state realization because "microstate" does not name a particular thing. It names a relation to a count boundary. Change the boundary and the identity of the microstate changes with it.

Statistical mechanics uses different physical state descriptions across scientific domains, but it does not require a different primitive macrostate–microstate relation at each scale. R²D supplies the scale-relative definition: a macrostate is readable at the count boundary; a formal microstate is one compatible subordinate realization relative to that boundary. The identity of the physical state changes with the boundary. The statistical relation does not.

The central question for Part I is therefore unusually narrow:

**Are the two formal definitions of microstate and macrostate defined below wrong, or does a scientific domain require a macrostate–microstate relation that cannot be represented by them?**

If either is true, R²D fails at its core.

If neither is true, the primitive statistical architecture does not need to be re-established independently at every physical scale. What remains domain-specific is the mapping by which a physical theory reads that architecture. The observer effect, recursive replacement, the many-body problem, enclosing causal organization, fields, r-squared laws, and readability horizons can then be tested as distinct physical readings or consequences of the same boundary-relative definition of state.

#### 3.2.1 The Formal Definition of Microstate and Macrostate

At every nonprimitive boundary $B_{n}$, states are defined from compatible joint realizations of peer subordinate boundaries. Let the peer boundaries immediately subordinate to $B_{n}$ be

$$\left\lbrace B_{n - 1,a} \right\rbrace_{a \in I_{n - 1}}.$$

For each peer boundary $a$, let

$$\mathfrak{X}_{n - 1,a}$$

denote its possible realization domain.

A joint peer realization is

$$\mathbf{x}_{n - 1} = \left( x_{n - 1,a} \right)_{a \in I_{n - 1}},\quad\quad x_{n - 1,a} \in \mathfrak{X}_{n - 1,a}.$$

The unrestricted product

$$\prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a}$$

contains all formally possible combinations of peer realizations. Boundary $B_{n}$ defines which of these combinations are compatible. The compatible subset is the formal microstate domain:

$$\mathfrak{M}_{n} \subseteq \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a}.$$

A formal microstate at $B_{n}$ is therefore one compatible joint peer realization:

$$\mu_{n} = \left( x_{n - 1,a} \right)_{a \in I_{n - 1}} \in \mathfrak{M}_{n}.$$

The complete peer-resolved identity of $\mu_{n}$ is mathematically defined. It need not be individually readable from $B_{n}$. Boundary $B_{n}$ instead classifies compatible formal microstates into readable macrostates. Let

$$\mathcal{M}_{n}$$

be the readable macrostate set. The classification map is

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}.$$

The relation

$$\pi_{n}\left( \mu_{n} \right) = i$$

means that formal microstate $\mu_{n}$ is read from $B_{n}$ as macrostate $i$. Thus, a macrostate is not an object assembled from independently persistent subordinate states. It is a boundary-defined classification of compatible joint peer realizations. For macrostate $i$, the complete formal microstate fiber is

$$\pi_{n}^{-1}(i) = \left\lbrace\mu_{n} \in \mathfrak{M}_{n}:\pi_{n}\left( \mu_{n} \right) = i \right\rbrace.$$

Its cardinality defines the native multiplicity:

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|.$$

Multiplicity therefore counts possible compatible joint realizations before any particular realization is selected. Its logarithmic coordinate is

$$S_{n,i} = \ln W_{n,i}.$$

The distinction among microstate, macrostate, and multiplicity is therefore

$$\begin{aligned}
\mu_{n} & = \text{one~compatible~joint~peer~realization}, \\
i & = \text{the~readable~classification~of~that~realization~at~}B_{n}, \\
W_{n,i} & = \text{the~number~of~compatible~realizations~classified~as~}i.
\end{aligned}$$

This state structure is boundary relative. A formal microstate at $B_{n}$ does not remain the same formal microstate at $B_{n + 1}$ because the enclosing boundary defines a different realization domain and a different classification map. Thus, changing the count boundary changes the identity of what is being counted.

#### 3.2.1 Possible Count, Occurrence, and Occupancy

R²D distinguishes possible count from realized count. A microstate occurrence is one realized instance of a formally possible microstate:

$$\mu_{n}^{(r)} \in \mathfrak{M}_{n}.$$

If

$$\pi_{n}\left( \mu_{n}^{(r)} \right) = i,$$

that realization contributes one occurrence associated with macrostate $i$. Let

$$\nu_{n,i}$$

denote the number of such realized occurrences within a specified finite realization domain. Its logarithmic occurrence coordinate is

$$\tau_{n,i} = \ln \nu_{n,i}.$$

Macrostate occupancy is a different count. Let

$$c_{n,i}$$

denote the realized occupancy of macrostate $i$ in a specified realized configuration, with logarithmic coordinate

$$G_{n,i} = \ln c_{n,i}.$$

$G$ is not yet a chemical potential and $c$ is not yet an activity or concentration. Energy and molecules have not yet been defined.

The three counts are:

$$\begin{aligned}
W_{n,i} & = \text{possible~count}, \\
\nu_{n,i} & = \text{realized~occurrence~count}, \\
c_{n,i} & = \text{realized~occupancy count}.
\end{aligned}$$

The native multiplicity landscape defines which realizations are possible. Occurrence counts realizations of those possibilities. Occupancy records the realized structure within the multiplicity landscape. Neither occurrence nor occupancy creates the native multiplicity while the boundary definition remains fixed.

#### 3.2.2 Microstate Transitions Are Definable but Not Readable

A microstate transition relative to $B_{n}$ is a change between two formal microstates:

$$\mu_{n} \rightarrow \mu_{n}'.$$

Such a change may be realized through a readable macrostate transition at one particular peer boundary $B_{n - 1}$:

$$B_{n - 1,a}:\quad\quad u \rightarrow v.$$

Relative to $B_{n}$, that same subordinate change is a microstate transition. Thus,

$$\text{macrostate~transition~at~}B_{n - 1,a} = \text{microstate~transition~relative~to~}B_{n}.$$

The transition has not become a different physical occurrence merely because the boundary changed. Its **count meaning** has changed. At $B_{n - 1}$, the source peer $a$ and the transition are readable. At $B_{n}$, subordinate boundary $a$ is not distinguishable from its subordinate peers. The corresponding formal microstate change is therefore individually unresolved.

Suppose

$$\pi_{n}\left( \mu_{n} \right) = i$$

and

$$\pi_{n}\left( \mu_{n}' \right) = k.$$

If

$$i = k,$$

the microstate transition changes the subordinate realization without changing the readable macrostate classification at $B_{n}$.

If

$$i \neq k,$$

the same microstate transition has a readable macrostate consequence:

$$i \rightarrow k.$$

Boundary $B_{n}$ can therefore read the macrostate consequence without reading which peer transition supplied that local realization. This distinction can be written

$$\mu_{n} \rightarrow \mu_{n}'\quad\overset{\pi_{n}}{\rightarrow}\quad i \rightarrow k,$$

where the first transition is a formally defined microstate transition relative to $B_{n}$, while the second is its readable macrostate classification relative to $B_{n - 1}$. The classification map is not a causal arrow. It states how the realized change is read at the boundary.

Repeated microstate transitions are the local occurrences through which changes in macrostate occupancy are realized. They do not, by themselves, determine why one occupancy change is directionally favored over another. That directional bias is defined separately by the enclosing asymmetry relation:

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - R_{n,i \rightarrow k}.$$

Thus, R²D separates **local realization** from **directional causal organization**. A microstate transition is the local realization of occupancy change whereas enclosing asymmetry is the directional bias of that realization.

A microstate transition is therefore definable without being individually readable from the boundary relative to which it is a microstate transition. To read that transition directly, the observer must change to the subordinate boundary $B_{n - 1}$. But from that boundary the same change is no longer classified as a microstate transition. It is a readable macrostate transition. Therefore, a transition is never directly readable as a microstate transition from the boundary relative to which it is a microstate transition.

This is the primitive R²D observer effect defined before particles, space, time or measuring devices. Observation does not perturb an independently fixed microscopic state. Resolution changes the count boundary, and changing the boundary changes the classification under which the transition becomes readable:

$$\text{resolution} \rightarrow \text{change~of~count~boundary} \rightarrow \text{change~of~state~classification}.$$

The many-body problem is therefore present before bodies are assigned primitive ontology. What is unreadable at $B_{n}$ is not an independently primitive microscopic trajectory hidden beneath the macrostate. It is the peer-resolved realization structure that $B_{n}$ has replaced with a new boundary-defined count classification.

#### 3.2.3 Coins Illustrate Boundary-Relative Resolution.

Consider ten coins at boundary $B_{n}$, initially in the readable macrostate (10,0). The native multiplicity landscape is maximal near (5,5). Under proportional occurrence realization, the ensemble is preferentially realized toward those states. Boundary $B_{n}$ reads this ensemble change, but it cannot directly read the individual $H \rightarrow T$ and $T \rightarrow H$ transitions that realize it, because those transitions have microstate meaning relative to $B_{n}$. To observe one such transition directly, the observer must change to a subordinate boundary $B_{n - 1,a}$, where H and T are themselves readable macrostates. But the causal question has then changed: the observer is no longer asking why the ten-coin ensemble realizes one macrostate rather than another, but why one coin realizes H rather than T. Thus, increasing resolution does not reveal the same causal relation at finer detail; it changes the count boundary and therefore changes the identity of the states and the causal question.

**The foundational consequence is that resolution of a proposed subordinate cause changes the boundary from which causality is defined. Bottom-up causal attribution cannot therefore be established merely by increasing observational resolution.**

### 3.3 Landscapes

A count boundary $B_{n}$ defines a set of readable macrostates

$$\mathcal{M}_{n}$$

and a formal microstate domain

$$\mathfrak{M}_{n}.$$

The classification map

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}$$

assigns compatible formal microstates to readable macrostates. Three distinct count structures can then be defined on the same macrostate domain:

$$W_{n,i} = \text{possible~count},$$

$$\nu_{n,i} = \text{occurrence~count},$$

and

$$c_{n,i} = \text{realized~occupancy}.$$

R²D calls the collections of these quantities across the readable macrostate set **landscapes**. The distinction among them is essential. Multiplicity defines the possible-count structure of the boundary. Occurrence counts realized instances within that structure. Occupancy records the realized structural distribution across its macrostates.

The three counts may be expressed logarithmically, but logarithmic representation does not change their count type. For realized counts, logarithmic coordinates are used only where the corresponding raw count is positive. A zero raw occurrence or occupancy remains a valid count but has no finite logarithmic coordinate.

#### 3.3.1 The Native Multiplicity and Entropic Landscapes

For macrostate

$$i \in \mathcal{M}_{n},$$

the formal microstates form the fiber

$$\pi_{n}^{-1}(i).$$

Its cardinality defines the multiplicity:

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|.$$

Thus $W_{n,i}$ counts the number of compatible joint peer realizations that boundary $B_{n}$ classifies as macrostate $i$. Multiplicity is mathematically defined prior to any particular realization. The collection

$$\mathcal{W}_{n} = \left\lbrace W_{n,i} \right\rbrace_{i \in \mathcal{M}_{n}}$$

is the **native multiplicity landscape** at $B_{n}$. Its logarithmic coordinate is

$$S_{n,i} = \ln W_{n,i}.$$

The collection

$$\mathcal{S}_{n} = \left\lbrace S_{n,i} \right\rbrace_{i \in \mathcal{M}_{n}}$$

is the corresponding **native entropic landscape**. In Part I,

$$S_{n,i}$$

is not yet thermodynamic entropy. It is the dimensionless logarithmic coordinate of possible multiplicity. For a readable transition

$$i \rightarrow k,$$

the entropic difference is

$$\Delta S_{n,i \rightarrow k} = S_{n,k} - S_{n,i} = \ln\left( \frac{W_{n,k}}{W_{n,i}} \right).$$

This compares the possible multiplicities of two readable macrostates. Because the macrostate fibers partition the formal microstate domain,

$$\mathfrak{M}_{n} = \bigsqcup_{i \in \mathcal{M}_{n}}\pi_{n}^{-1}(i),$$

the total boundary multiplicity is

$$\Theta_{n} = \left| \mathfrak{M}_{n} \right| = \sum_{i \in \mathcal{M}_{n}}W_{n,i}.$$

Its logarithmic coordinate is

$$S_{n}^{tot} = \ln \Theta_{n}.$$

Two different composition rules are therefore already visible. Within one boundary, mutually exclusive macrostate multiplicities add:

$$\Theta_{n} = \sum_{i}W_{n,i}.$$

Across unrestricted compatible peer structures, possible multiplicities multiply:

$$W_{joint} = \prod_{a}W_{a}.$$

Their logarithms consequently add:

$$\ln W_{joint} = \sum_{a}\ln W_{a}.$$

Thus, mutually exclusive alternatives add while compatible joint possibilities multiply.

The native multiplicity landscape is fixed. Changes in realization do not by themselves change

$$W_{n,i}.$$

They change occurrence and occupancy within that possible-count structure. The native multiplicity landscape structures realization. It is not created by realization.

#### 3.3.2 The Occupancy Landscape

Multiplicity specifies what can be realized. Occupancy specifies the realized structure currently expressed across the available macrostates. Let

$$c_{n,i}$$

denote the realized occupancy of macrostate $i$ in a specified realized configuration. For

$$c_{n,i} > 0,$$

define the logarithmic occupancy coordinate

$$G_{n,i} = \ln c_{n,i}.$$

The occupancy landscape is therefore

$$\mathcal{G}_{n} = \left\lbrace G_{n,i} \right\rbrace_{i \in \mathcal{M}_{n}}$$

over macrostates having positive occupancy. For a readable transition

$$i \rightarrow k,$$

the logarithmic occupancy difference is

$$\Delta G_{n,i \rightarrow k} = G_{n,k} - G_{n,i} = \ln\left( \frac{c_{n,k}}{c_{n,i}} \right).$$

This is a realized structural relation. It is not part of the native possible-count landscape. The distinction is therefore

$$W_{n,i} = \text{how~many~compatible~realizations~are~possible~at~}i,$$

whereas

$$c_{n,i} = \text{how~much~realized~occupancy~is~expressed~at~}i.$$

Occupancy does not equal multiplicity:

$$c_{n,i} \neq W_{n,i}$$

in general. Nor should occupancy be described as "realized multiplicity." More precisely, occupancy is **realized structure within a multiplicity-defined landscape**.

Where the occupancy landscape has a unique maximum, define the structural macrostate as

$$i_{n}^{\ast } = {\ast {\arg\ \max}}_{i \in \mathcal{M}_{n}}c_{n,i}.$$

Because the logarithm is monotonic,

$$i_{n}^{\ast } = {\ast {\arg\ \max}}_{i \in \mathcal{M}_{n}}G_{n,i}.$$

A change

$$i_{n}^{\ast } \rightarrow k_{n}^{\ast }$$

is a **structural macrostate transition**.

This transition describes a change in the realized occupancy mode. It does not identify one particular microstate transition or one peer-source trajectory. At a mode-exchange threshold between $i_{n}^{\ast }$ and $k_{n}^{\ast }$,

$$c_{n,i} = c_{n,k},$$

so

$$\Delta G_{n,i \rightarrow k} = 0.$$

The relation determining where that exchange occurs will later be given by enclosing possibility and retention. Thus, the occupancy landscape is dynamic even when the native multiplicity landscape remains fixed.

#### 3.3.3 Microstate Occurrence Count and the Primitive Occurrence Coordinate

Occupancy records realized structure. Occurrence count records realized instances. A microstate occurrence at $B_{n}$ is one realized formal microstate

$$\mu_{n}^{(r)} \in \mathfrak{M}_{n}.$$

If

$$\pi_{n}\left( \mu_{n}^{(r)} \right) = i,$$

the realization contributes one occurrence associated with macrostate $i$. Let

$$\nu_{n,i}$$

denote the number of realized microstate occurrences classified as $i$ within a specified finite realization domain.

For

$$\nu_{n,i} > 0,$$

define the logarithmic occurrence coordinate

$$\tau_{n,i} = \ln \nu_{n,i}.$$

For a readable transition

$$i \rightarrow k,$$

the net occurrence-count difference is

$$\Delta\tau_{n,i \rightarrow k} = \tau_{n,k} - \tau_{n,i} = \ln\left( \frac{\nu_{n,k}}{\nu_{n,i}} \right).$$

The realization domain used to define $\nu_{n,i}$ is a finite domain of count. It is **not assumed to be a time interval**. Likewise,

$$\tau_{n,i}$$

is not physical time, and

$$\Delta\tau_{n,i \rightarrow k}$$

is not a physical rate and is not a closure recurrence count. Those interpretations, if valid, belong to later domain-specific mappings. Closure recurrence is defined separately in Section 3.7.

Occurrence and occupancy are not identical. Many occurrences can be associated with the realization of one occupancy structure, and repeated occurrences can occur without changing the structural macrostate. Thus,

$$\nu_{n,i} \neq c_{n,i}$$

in general. The three landscapes therefore answer different questions:

$$\begin{aligned}
W_{n,i}: & \quad\text{How~many~compatible~realizations~are~possible?} \\
\nu_{n,i}: & \quad\text{How~many~realizations~occur~in~the~specified~count~domain?} \\
c_{n,i}: & \quad\text{What~realized~structure~is~expressed~across~the~macrostates?}
\end{aligned}$$

Their logarithmic coordinates are

$$S_{n,i} = \ln W_{n,i},\quad\quad\tau_{n,i} = \ln \nu_{n,i},\quad\quad G_{n,i} = \ln c_{n,i}.$$

The changes in log counts with a macrostate transition

$i \rightarrow k$

are

$\Delta S_{n,i \rightarrow k} = \ln\left( \frac{W_{n,k}}{W_{n,i}} \right)$,

$\Delta\tau_{n,i \rightarrow k} = \ln\left( \frac{\nu_{n,k}}{\nu_{n,i}} \right)$,

$\Delta G_{n,i \rightarrow k} = \ln\left( \frac{c_{n,k}}{c_{n,i}} \right)$.

These are mathematical coordinates of three different count types. They should not be conflated. The native multiplicity landscape defines the possible structure. Microstate occurrences realize possibilities within that structure. The occupancy landscape records the resulting structural realization.

Direction has still not been supplied by any of these three counts alone. That requires the enclosing compatibility and constraint relations developed below.

### 3.4 Proportional Occurrence Realization

The native multiplicity landscape defines the relative possible-count structure of the macrostates at boundary $B_{n}$.

For two readable macrostates,

$$i,k \in \mathcal{M}_{n},$$

their multiplicity ratio is

$$\frac{W_{n,k}}{W_{n,i}},$$

with logarithmic difference

$$\Delta S_{n,i \rightarrow k} = \ln\left( \frac{W_{n,k}}{W_{n,i}} \right).$$

Multiplicity is possible count. It does not specify how many realizations actually occur. Let

$$\nu_{n,i}$$

and

$$\nu_{n,k}$$

denote the realized microstate-occurrence counts associated with the two macrostates within a specified finite realization domain. Their logarithmic occurrence difference is

$$\Delta\tau_{n,i \rightarrow k} = \ln\left( \frac{\nu_{n,k}}{\nu_{n,i}} \right).$$

R²D postulates that, for a fixed realization relation and a sufficiently resolved realization domain, relative occurrence count proportionally realizes the native multiplicity landscape:

$$\frac{\nu_{n,k}}{\nu_{n,i}} \approx \frac{W_{n,k}}{W_{n,i}}.$$

Equivalently,

$$\Delta\tau_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k}.$$

This is the **proportional occurrence-realization postulate**. It does not state

$$\nu_{n,i} = W_{n,i}.$$

Multiplicity and occurrence remain different count types. The relation is instead between their **relative structures**:

$$\text{relative~possible~count} \approx \text{relative~occurrence~count}.$$

Thus, if one macrostate has greater native multiplicity than another, then -- within the specified realization relation and sufficiently resolved domain -- it has proportionally greater occurrence support.

#### 3.4.1 Proportional Realization Does Not Require Zero Asymmetry

Proportional occurrence realization does not require

$$\Delta A_{n,i \rightarrow k} = 0.$$

This distinction is essential. The native multiplicity landscape

$$\mathcal{W}_{n} = \left\lbrace W_{n,i} \right\rbrace_{i \in \mathcal{M}_{n}}$$

defines the relative possible-count structure. Postulate 1 states that occurrence count realizes this native structure proportionally:

$$\Delta\tau \approx \Delta S.$$

Enclosing asymmetry enters through a different relation. For a readable transition,

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - R_{n,i \rightarrow k}.$$

R²D does not postulate that this asymmetry changes the native proportional relation between multiplicity and occurrence. Instead, asymmetry determines how the realized occurrence relation is expressed as occupancy. That relation is developed below as

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}.$$

The distinction is therefore

$$\begin{aligned}
\Delta S & \longrightarrow \text{relative~occurrence~structure}, \\
\Delta A & \longrightarrow \text{occupancy~bias}.
\end{aligned}$$

**Multiplicity structures occurrence. Asymmetry structures occupancy.**

#### 3.4.2 Occurrence and Occupancy Are Not the Same Realization

Repeated occurrences can take place without changing the structural occupancy mode. Likewise, a change in occupancy may be realized through many subordinate occurrences whose individual source identities are unreadable at $B_{n}$. The proportional-realization postulate therefore applies to

$$W \longrightarrow \nu,$$

not directly to

$$W \longrightarrow c.$$

The occupancy relation requires the additional enclosing asymmetry developed in Section 3.6. Thus,

$$W \rightarrow \nu \rightarrow c$$

is not a causal chain of persistent objects. It is a sequence of distinct count relations:

$$\begin{aligned}
W & = \text{possible-count~structure}, \\
\nu & = \text{occurrence~realization~of~that~structure}, \\
c & = \text{structural~occupancy~produced~under~enclosing~asymmetry}.
\end{aligned}$$

#### 3.4.3 Proportional Realization Is a Finite-Count Approximation

The relation

$$\Delta\tau \approx \Delta S$$

is not asserted as an exact identity for every finite realization. Multiplicity is a mathematically defined possible-count structure. Occurrence is a realized count over a finite realization domain. A finite realized count need not reproduce every multiplicity ratio exactly.

R²D therefore requires a sufficiently resolved realization domain before proportional occurrence realization is expected. The postulate is

$$\frac{\nu_{n,k}}{\nu_{n,i}} \approx \frac{W_{n,k}}{W_{n,i}},$$

for every finite count. This distinguishes proportional occurrence realization from the finite-count nonreciprocity of asymmetric closure developed later.

Within a specified realization relation, occurrence count may proportionally realize the native multiplicity landscape:

$$\Delta\tau \approx \Delta S.$$

Around a completed asymmetric closure, however, the two opposed legs may realize occurrence count with unequal directional efficiency:

$$\eta_{n,\mathcal{C}} \neq 1.$$

These are not contradictory statements. They describe different relations. The first compares **occurrence among macrostates within one realization relation**. The second compares **directional occurrence efficiency between opposed legs of a completed closure**. Thus, proportional occurrence realization need not equal reciprocal closure realization.

With the three count types now separated, the remaining question is what makes one realized occupancy structurally favored over another. Native multiplicity alone does not supply that direction. The directional relation comes from the compatible multiplicity of the enclosing count domain.

### 3.5 Enclosing Multiplicity and Possibility

The native multiplicity landscape at $B_{n}$ defines the possible realizations of each local macrostate. It does not, by itself, determine how those macrostates are realized. The source of directional possibility lies in the enclosing count domain.

Macrostate transitions of an enclosing landscape compatible with local macrostate transitions create across-scale directional possibility, $P$.

#### 3.5.1 Multiplicity Capacity

The multiplicity of macrostate $i$ at $B_{n}$ is

$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|$.

The corresponding entropy is

$$S_{n,i} = \ln W_{n,i}.$$

The total boundary multiplicity of the boundary-defined count domain is

$\Theta_{n} = \sum_{i \in \mathcal{M} _ {n}}W_{n,i}$.

The corresponding total boundary entropy is

$$S_{n}^{B} = \ln \Theta_{n}.$$

Changing the boundary changes the count domain. The elements counted by $\Theta_{n}$ are therefore not the same objects as those counted by $\Theta_{n + 1}$. Recursive comparison concerns their multiplicities, not persistence of their identities.

#### 3.5.2 Enclosing Multiplicity Compatible with a Local State

Consider macrostate $i$ for a specified boundary $B_{n}$ on scale $n$. The enclosing boundary $B_{n + 1}$ defines which of its possible realizations are compatible with realization of *i*. Let

$$\mathcal{E}_{n + 1 \mid n,i} = \left\lbrace\mu_{n + 1} \in \mathcal{U}_{n + 1}:\mu_{n + 1} \sim i_{n} \right\rbrace$$

denote that compatibility class. Its multiplicity is

$$\Theta_{n + 1 \mid n,i} = \left| \mathcal{E}_{n + 1 \mid n,i} \right|.$$

The corresponding compatible enclosing entropy is

$$S_{n + 1 \mid n,i}^{comp} = \ln \Theta_{n + 1 \mid n,i}.$$

Thus, $W_{n,i}$ counts the possibilities available to state $i$ within its local boundary, whereas $\Theta_{n + 1 \mid n,i}$ counts the enclosing possibilities compatible with realization of that local state.

#### 3.5.3 Possibility Is Compatible Enclosing Multiplicity

Consider local macrostate

$i \in \mathcal{M} _ {n}$.

Its local multiplicity is

$$W_{n,i}.$$

The enclosing boundary $B_{n + 1}$ defines the multiplicity of enclosing realizations compatible with the possible subordinate realizations classified as $i$:

$$\Theta_{n + 1 \mid n,i}.$$

The local macrostate $i$ is not itself extended into the enclosing boundary. It is the local classification relative to which compatible enclosing realizations are counted.

Define the mean compatible enclosing extension multiplicity per local possibility as

$$K_{n + 1 \mid n,i} = \frac{\Theta_{n + 1 \mid n,i}}{W_{n,i}}.$$

Possibility is the logarithm of this compatible extension multiplicity:

$$P_{n,i} = \ln K_{n + 1 \mid n,i} = \ln\left( \frac{\Theta_{n + 1 \mid n,i}}{W_{n,i}} \right).$$

If

$$S_{n + 1 \mid n,i}^{comp} = \ln \Theta_{n + 1 \mid n,i},$$

then

$$P_{n,i} = S_{n + 1 \mid n,i}^{comp} - S_{n,i}.$$

Possibility is therefore an across-boundary difference in logarithmic possible count. More specifically, it measures the multiplicity of enclosing realizations available per local possibility classified as $i$.

The absolute value of $P_{n,i}$ does not by itself define a directional bias within the local landscape. If every local macrostate has the same compatible enclosing extension multiplicity,

$$K_{n + 1 \mid n,i} = K_{n + 1 \mid n,k} = K,$$

then

$$P_{n,i} = P_{n,k} = \ln K,$$

even though $K$ may be large.

Therefore,

$$\Delta P_{n,i \rightarrow k} = 0.$$

A larger enclosing multiplicity does not create direction merely by being larger. Directional possibility appears only when the alternative local macrostates have unequal compatible enclosing extension multiplicities:

$$K_{n + 1 \mid n,k} \neq K_{n + 1 \mid n,i}.$$

Then

$$\Delta P_{n,i \rightarrow k} = P_{n,k} - P_{n,i} = \ln\left( \frac{K_{n + 1 \mid n,k}}{K_{n + 1 \mid n,i}} \right).$$

Thus, enclosing multiplicity supplies possibility while unequal compatible enclosing multiplicity supplied direction.

Possibility is not generated by local occupancy and is not an independent primitive force acting on the local landscape. It is a boundary-relative count of compatible enclosing extension. Its **difference across local alternatives** is what can directionally bias realization.

#### 3.5.4 Directional Possibility Within the Local Landscape

For a readable local transition

$$i \rightarrow k,$$

the directional possibility difference is

$$\Delta P_{n,i \rightarrow k} = P_{n,k} - P_{n,i}.$$

Substituting the across-scale definition gives

$$\Delta P_{n,i \rightarrow k} = \ln\left( \frac{\Theta_{n + 1 \mid n,k}}{W_{n,k}} \right) - \ln\left( \frac{\Theta_{n + 1 \mid n,i}}{W_{n,i}} \right).$$

Therefore,

$$\Delta P_{n,i \rightarrow k} = \ln\left\lbrack \frac{\Theta_{n + 1 \mid n,k}/W_{n,k}}{\Theta_{n + 1 \mid n,i}/W_{n,i}} \right\rbrack.$$

Equivalently,

$$\Delta P_{n,i \rightarrow k} = \ln\left( \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} \right) - \ln\left( \frac{W_{n,k}}{W_{n,i}} \right).$$

Since

$$\Delta S_{n,i \rightarrow k} = \ln\left( \frac{W_{n,k}}{W_{n,i}} \right),$$

the directional possibility relation becomes

$$\Delta P_{n,i \rightarrow k} = \ln\left( \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} \right) - \Delta S_{n,i \rightarrow k}.$$

Therefore,

$$\Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} = \ln\left( \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} \right).$$

The local multiplicity difference and the across-scale possibility difference together equal the difference in enclosing multiplicity compatible with the two local alternatives. Possibility therefore favors the local state having the greater multiplicity of compatible enclosing realizations.

3.5.5 Productive Constraint and Retention

The enclosing possibility relation does not uniquely determine local realization. Productive constraint $C^{out}$ can retain the locally expressed possibility within the subordinate landscape.

The total enclosing constraint Cₙ₊₁ is defined by the count relation at Bₙ₊₁. Only its productive component enters local retention at Bₙ. The full enclosing constraint is read at Bₙ₊₁ in the recurrence-weighted R2D law. The decomposition is made explicit in Section 3.9.5.

For the readable transition

$$i \rightarrow k,$$

retention is

$$\Delta R_{n,i \rightarrow k} = C_{n + 1}^{out}\lambda_{n,i \rightarrow k}.$$

The locally readable asymmetry is the possibility that remains after retention:

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k}.$$

Thus,

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - C_{n + 1}^{out}\lambda_{n,i \rightarrow k}.$$

The causal order is therefore

$$\Theta_{n + 1 \mid i} \longrightarrow P_{n,i} \longrightarrow \Delta P_{n,i \rightarrow k} \longrightarrow \Delta A_{n,i \rightarrow k}.$$

Possibility is supplied by enclosing compatible multiplicity. Productive constraint determines how much of that possibility is retained locally.

#### 3.5.6 Occupancy Realized Under Asymmetry

For a readable transition

$$i \rightarrow k,$$

possibility asymmetry maps onto the occupancy landscape not the occurrence count, creating the inequality:

$$\Delta A_{n,i \rightarrow k} = \Delta G_{n,i \rightarrow k} - \Delta\tau_{n,i \rightarrow k}.$$

or

$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}$.

When occurrence count proportionally realizes the native multiplicity,

$$\Delta\tau_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k},$$

the constrained occupancy relation becomes

$$\Delta G_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}.$$

This is not yet the Gibbs free energy equation. The quantity $G$ is not free energy. The quantity $S$ is not thermodynamic entropy. The quantity $A$ is not enthalpy. Temperature, energy, and matter have not yet been defined.

At the **mode-exchange threshold** between candidate structural macrostates $G_{n,i^{\ast }}$ and $G_{n,k^{\ast }}$,

$$\Delta G_{n,i^{\ast } \rightarrow k^{\ast }} \approx 0.$$

Therefore,

$\Delta S_{n,i^{\ast } \rightarrow k^{\ast }} \approx - \Delta A_{n,i^{\ast } \rightarrow k^{\ast }}$.

Equivalently,

$\frac{W_{n,k^{\ast }}}{W_{n,i^{\ast }}} \approx e^{- \Delta A_{n,i^{\ast } \rightarrow k^{\ast }}}$.

The mapped within-scale asymmetry therefore determines where occupancy becomes equally supported between competing macrostates within the fixed native multiplicity landscape.

For a finite binary multiplicity,

$\frac{W_{n,k^{\ast }}}{W_{n,i^{\ast }}} = \frac{N_{i^{\ast }}!\  N_{k^{\ast }}!}{\left( N_{i^{\ast }} - 1 \right)!\ \left( N_{k^{\ast }} + 1 \right)!} = \frac{N_{i^{\ast }}}{N_{k^{\ast }} + 1}$.

For large occupancy,

$\frac{N_{i^{\ast }}}{N_{k^{\ast }} + 1} \approx \frac{N_{i^{\ast }}}{N_{k^{\ast }}}$.

The primitive multiplicity relation therefore becomes, approximately,

$\frac{N_{i}}{N_{k}} \approx e^{- \Delta A_{n}}$.

Interpreting this relation as a probability distribution is an epiphenomenological (EP) projection. The quantities $N_{i}$ and $N_{k}$ are not populations of components occupying distinct microstates. They are not microstate probabilities. The primitive relation is between macrostate possibilities:

$\frac{W_{n,k}}{W_{n,i}} \approx e^{- \Delta A_{n}}$.

Distinguishable macrostates are defined by multiplicities after subordinate identities have been replaced. **The conventional bottom-up interpretation of the Boltzmann probability relation inverts this causal agency.**

The same projected exponential form appears in multiple scientific domains. In each case, the domain-specific quantities assigned to the two sides are different. Probability, activity, structural occupancy, and energetic differences are later readings of the primitive count relation.

The primitive relation underlying the familiar exponential projections is not a relation among energies, molecules, chemical activities, or probabilities. It is a balance between logarithmic multiplicity and mapped dimensionless count bias:

$$\Delta S_{n} \approx - \Delta A_{n}.$$

It is recursive counting before time, space, energy, matter, probability, activity, or fundamental constants have been defined.

#### 3.5.7 Possibility Pulls Occupancy

The logarithmic occupancy difference between two local macrostates is

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}.$$

When realized occurrence proportionally realizes native multiplicity,

$$\Delta\tau_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k}.$$

Therefore,

$$\Delta G_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} - C_{n + 1}^{out}\lambda_{n,i \rightarrow k}.$$

Using the enclosing-multiplicity relation derived above,

$\Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} = \ln\left( \frac{\Theta_{n + 1 \mid k}}{\Theta_{n + 1 \mid i}} \right)$,

gives

$\Delta G_{n,i \rightarrow k} \approx \ln\left( \frac{\Theta_{n + 1 \mid k}}{\Theta_{n + 1 \mid i}} \right) - C_{n + 1}^{out}\lambda_{n,i \rightarrow k}$.

Equivalently,

$\frac{c_{n,k}}{c_{n,i}} \approx \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}}\exp\left( - C_{n + 1}^{out}\lambda_{n,i \rightarrow k} \right)$.

In the absence of retention,

$$C_{n + 1} = 0,$$

and therefore

$\frac{c_{n,k}}{c_{n,i}} \approx \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}}$.

Thus, without opposing constraint, relative local occupancy realizes the relative enclosing multiplicity compatible with the local alternatives.

This is the primitive meaning of the statement: **Possibility pulls occupancy.**

The local occupancy ratio is not fundamentally caused by independently acting local components. It is the local realization of unequal enclosing possibility.

#### 3.5.8 Boundary-Level Possibility

The local possibility relations also recover the total multiplicity of the enclosing boundary. From

$P_{n,i} = \ln\left( \frac{\Theta_{n + 1 \mid n,i}}{W_{n,i}} \right),$

it follows that

$$\Theta_{n + 1 \mid n,i} = W_{n,i}e^{P_{n,i}}.$$

If the compatibility classes relative to the selected subordinate boundary partition the enclosing possibility domain, then

$$\Theta_{n + 1} = \sum_{i \in \mathcal{M}_{n}}\Theta_{n + 1 \mid n,i}.$$

Therefore,

$$\Theta_{n + 1} = \sum_{i \in \mathcal{M}_{n}}W_{n,i}e^{P_{n,i}}.$$

Since

$$\Theta_{n} = \sum_{i \in \mathcal{M}_{n}}W_{n,i},$$

the total across-scale entropy difference is

$$S_{n + 1}^{B} - S_{n}^{B} = \ln\left( \frac{\Theta_{n + 1}}{\Theta_{n}} \right).$$

Using the local possibility relation,

$$S_{n + 1}^{B} - S_{n}^{B} = \ln\left\lbrack \frac{\sum_{i}W_{n,i}e^{P_{n,i}}}{\sum_{i}W_{n,i}} \right\rbrack.$$

Thus, enclosing multiplicity is reconstructed from the multiplicity-weighted collection of local enclosing extension factors. Local $P$ and boundary-level multiplicity are therefore two readings of the same recursive compatibility structure.



---

[Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-02.md)
