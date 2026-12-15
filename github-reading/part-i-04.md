# R²D Canon · Part I · Appendix A · Axioms through corollaries

[← Previous](part-i-03.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-05.md)

### A.2 Axioms of Boundary-Indexed Recursive Counting

**Axiom 1 --- Boundary-Indexed Statehood**

A state is defined only relative to a count boundary.

At boundary

$$B_{n},$$

the possible joint realizations of the immediately subordinate peer boundaries

$$\left\lbrace B_{n - 1,a} \right\rbrace_{a \in I_{n - 1}}$$

belong to realization domains

$$\mathfrak{X}_{n - 1,a}.$$

Boundary $B_{n}$ defines the compatible formal microstate domain

$$\mathfrak{M}_{n} \subseteq \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a}.$$

A formal microstate at $B_{n}$ is therefore

$$\mu_{n} = \left( x_{n - 1,a} \right)_{a \in I_{n - 1}} \in \mathfrak{M}_{n}.$$

The same boundary defines the readable macrostate domain

$$\mathcal{M}_{n}$$

and the classification map

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}.$$

Thus,

$$\pi_{n}\left( \mu_{n} \right) = i$$

means that formal microstate $i$ is classified as readable macrostate

$$i \in \mathcal{M}_{n}$$

relative to $B_{n}$.

Neither formal microstate nor macrostate is defined independently of the boundary that defines its count domain. Therefore, statehood is boundary relative. Changing the count boundary changes the domain relative to which state identity is defined.

For adjacent boundaries,

$$B_{n} \neq B_{n + 1},$$

the corresponding formal microstate and macrostate domains are independently boundary-defined:

$$\mathfrak{M}_{n},\quad\quad\mathcal{M}_{n},$$

and

$$\mathfrak{M}_{n + 1},\quad\quad\mathcal{M}_{n + 1}.$$

Hence,

$$B_{n} \neq B_{n + 1}\quad \Longrightarrow \quad\mathfrak{M}_{n} \neq \mathfrak{M}_{n + 1} \text{and/or} \mathcal{M}_{n} \neq \mathcal{M}_{n + 1}.$$

No boundary-independent identity map

$$\mathfrak{M}_{n} \rightarrow \mathfrak{M}_{n + 1}$$

or

$$\mathcal{M}_{n} \rightarrow \mathcal{M}_{n + 1}$$

is assumed.

A distinction may remain recursively consequential after the count boundary changes without remaining the same state at the new boundary.

**Thus, a state is not an object first defined independently and subsequently viewed from a different scale. Rather, the count boundary participates in the definition of the state itself.**

This axiom establishes boundary-relative **statehood**. Axiom 4 then gives the stronger recursive consequence: when the boundary changes, subordinate state, transition, source, and path identities are replaced rather than merely concealed.

**Axiom 2 --- Boundary-Relative Readability of Transitions**

A transition that is readable as a macrostate transition at one boundary is a microstate transition relative to the immediately enclosing boundary.

For a peer subordinate boundary $B_{n - 1,a}$,

$$B_{n - 1,a}:\quad\quad i \rightarrow k$$

is readable as a macrostate transition.

Relative to $B_{n}$, the corresponding change is a microstate transition:

$$\text{macrostate~transition~at~}B_{n - 1,a} = \text{microstate~transition~relative~to~}B_{n}.$$

$B_{n}$ may define the microstate transition class while being unable to identify which peer supplied a particular realization.

**Therefore, a microstate transition is formally definable but not individually readable from the boundary relative to which it is a microstate transition.**

Resolving the transition requires changing the count boundary to the subordinate boundary where that same change is classified as a macrostate transition.

**Axiom 3 --- Enclosing Definition of Compatibility**

Compatibility is defined by the boundary of the whole.

At $B_{n}$, the boundary defines which joint realizations of its peer subordinate boundaries

$$\left\lbrace B_{n - 1,a} \right\rbrace_{a \in I_{n - 1}}$$

belong to the formal microstate space

$$\mathfrak{M}_{n} \subseteq \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a}.$$

It also defines their macrostate classification:

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}.$$

Consequently,

$$\pi_{n}^{-1}(i)$$

is not a collection assembled independently by the subordinate peers. It is the set of joint peer realizations that $B_{n}$ defines as compatible with macrostate $i$.

**Axiom 4 --- Recursive Replacement**

When the count boundary changes, subordinate state, transition, source, and path identities do not persist automatically as the same identities in the new count domain.

A formal microstate at $B_{n}$,

$$\mu_{n} = \left( x_{n - 1,a} \right)_{a \in I_{n - 1}},$$

belongs to a different count domain from a formal microstate at $B_{n + 1}$,

$$\mu_{n + 1} = \left( x_{n,b} \right)_{b \in I_{n}}.$$

Thus,

$$\mu_{n} \not\equiv \mu_{n + 1}.$$

Likewise, a macrostate transition readable at $B_{n}$,

$$i \rightarrow k,$$

does not persist as the same readable macrostate transition at $B_{n + 1}$. Relative to $B_{n + 1}$, it has microstate meaning. A completed peer closure

$$\mathcal{C}_{n,a}$$

may remain consequential at $B_{n + 1}$, but its peer-source label and internal path need not remain readable there.

Recursive replacement is therefore not ordinary concealment or coarse graining. It is a change in what the count means:

$$\text{change~of~boundary} \Longrightarrow \text{change~of~count~identity}.$$

What is preserved across the boundary is a recursively organized count relation, not an unchanged subordinate object.

**Axiom 5 --- Compatible Composition of Multiplicity**

Compatible possibilities compose jointly. For peer subordinate realization domains

$$\left\lbrace\mathfrak{X}_{n - 1,a} \right\rbrace_{a \in I_{n - 1}},$$

the unrestricted joint possibility space is the Cartesian product

$$\prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a}.$$

If every joint peer realization is compatible at $B_{n}$, then

$$\mathfrak{M}_{n} = \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a},$$

and therefore

$$\Theta_{n} = \prod_{a \in I_{n - 1}}\left| \mathfrak{X}_{n - 1,a} \right|.$$

Thus, unrestricted compatible possibilities multiply. If the enclosing boundary permits only a subset of the unrestricted joint realizations, then

$$\mathfrak{M}_{n} \subset \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a},$$

and the total multiplicity is

$$\Theta_{n} = \left| \mathfrak{M}_{n} \right|.$$

The enclosing boundary therefore determines which products of peer possibilities belong to the count domain of the whole. Multiplicity is not obtained by arithmetically adding the possible states of independently persistent subordinate objects. Rather, compatible joint possibilities compose multiplicatively, subject to the compatibility relation of the whole.

The addition of mutually exclusive macrostate multiplicities is not independently axiomatized. It follows from the partition of the formal microstate domain into mutually exclusive macrostate fibers.

**Axiom 6 --- Enclosing Occurrence Realization and Recursive Carry**

An enclosing occurrence and its compatible peer closures are adjacent-boundary readings of one recursively organized realization.

For one occurrence

$$\chi_{n + 1}^{(r)}$$

at $B_{n + 1}$, the enclosing boundary defines its compatible joint peer closures:

$$\chi_{n + 1}^{(r)} \Longrightarrow \left( \mathcal{C}_{n,a} \right)_{a \in I_{n}} \in \mathfrak{D}_{n + 1,\chi}.$$

This is the causal realization relation. For any compatible representative peer *a*,

$$\mathcal{C}_{n,a}$$

is one local realization of that enclosing occurrence.

When the completed peer closure is read from $B_{n + 1}$, it is reclassified according to the enclosing occurrence to which it belongs:

$$\mathcal{C}_{n,g}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.$$

This is recursive carry. The carry arrow does **not** state that

$$\mathcal{C}_{n,a}$$

causes or constructs

$$\chi_{n + 1}^{(r)}.$$

Rather,

$$\begin{aligned}
\text{causal~realization:}\quad\quad & \chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,g}, \\
\text{recursive~carry:}\quad\quad & \mathcal{C}_{n,g}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.
\end{aligned}$$

The arrows have opposite mathematical orientations because they answer different questions.

The first asks: Which local realizations are compatible with this enclosing occurrence?

The second asks: How is this completed local realization classified when read from the enclosing boundary?

Thus, recursive carry is reclassification across a boundary, not bottom-up causation. When multiple peer closures are equivalent relative to the enclosing occurrence, one representative peer closure may express the local relation without implying that it alone generates the enclosing occurrence.

### A.3 Theorems of Recursive Multiplicity

**Theorem 1 --- Microstate Relabeling Invariance**

A permutation of formal microstate labels that preserves macrostate classification leaves multiplicity unchanged.

Let

$$\sigma_{n}:\mathfrak{M}_{n} \rightarrow \mathfrak{M}_{n}$$

be a bijection satisfying

$$\pi_{n} \circ \sigma_{n} = \pi_{n}.$$

Then for every macrostate $i$,

$$\sigma_{n}\left( \pi_{n}^{-1}(i) \right) = \pi_{n}^{-1}(i).$$

Therefore,

$$\left| \sigma_{n}\left( \pi_{n}^{-1}(i) \right) \right| = \left| \pi_{n}^{-1}(i) \right| = W_{n,i}.$$

Multiplicity therefore depends on the cardinality of the compatible joint realizations assigned to a macrostate, not on arbitrary labels assigned to those realizations.

**Theorem 2 --- Macrostate Partition of the Formal Microstate Domain**

The macrostate classification map

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}$$

partitions the formal microstate domain into mutually disjoint macrostate fibers:

$$\mathfrak{M}_{n} = \bigsqcup_{i \in \mathcal{M}_{n}}\pi_{n}^{-1}(i).$$

Therefore,

$$\Theta_{n} = \sum_{i \in \mathcal{M}_{n}}W_{n,i}.$$

Proof

By definition, $B_{n}$ assigns every formal microstate

$$\mu_{n} \in \mathfrak{M}_{n}$$

to one readable macrostate

$$i \in \mathcal{M}_{n}.$$

Therefore, for distinct macrostates

$$i \neq k,$$

their fibers are disjoint:

$$\pi_{n}^{-1}(i) \cap \pi_{n}^{-1}(k) = \varnothing.$$

Every formal microstate has one macrostate classification, so the union of all fibers exhausts the formal microstate domain:

$$\mathfrak{M}_{n} = \bigsqcup_{i \in \mathcal{M}_{n}}\pi_{n}^{-1}(i).$$

Taking cardinalities gives

$$\left| \mathfrak{M}_{n} \right| = \sum_{i \in \mathcal{M}_{n}}\left| \pi_{n}^{-1}(i) \right|.$$

Using Definition 10,

$$\Theta_{n} = \left| \mathfrak{M}_{n} \right|,$$

and the definition of macrostate multiplicity,

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|,$$

we obtain

$$\Theta_{n} = \sum_{i \in \mathcal{M}_{n}}W_{n,i}.$$

Thus, mutually exclusive macrostate alternatives add.

This addition is a theorem of boundary-defined classification, whereas multiplicative compatible composition is the primitive composition rule supplied by Axiom 5.

The resulting hierarchy is especially clean:

$$\begin{aligned}
\text{Definition~10:}\quad\quad & \Theta_{n} = \left| \mathfrak{M}_{n} \right|, \\
\text{Axiom~5:}\quad\quad & \text{compatible~joint~possibilities~compose~multiplicatively}, \\
\text{Theorem~2:}\quad\quad & \Theta_{n} = \sum_{i}W_{n,i}.
\end{aligned}$$

The compact principle: compatible joint possibilities multiply while mutually exclusive alternatives add. The two halves have different and explicit logical status: **multiplication is the composition axiom; addition is derived from classification into disjoint fibers.**

**Theorem 3 --- Boundary-State Nonidentity**

A state defined at $B_{n}$ does not acquire identity as the same state at $B_{n + 1}$ merely by recursive reclassification.

At $B_{n}$,

$$\mathfrak{M}_{n} \subseteq \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a},$$

whereas at $B_{n + 1}$,

$$\mathfrak{M}_{n + 1} \subseteq \prod_{b \in I_{n}}\mathfrak{X}_{n,b}.$$

These are boundary-indexed realization domains with independent classification maps

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}$$

and

$$\pi_{n + 1}:\mathfrak{M}_{n + 1} \rightarrow \mathcal{M}_{n + 1}.$$

Therefore, no canonical identity map

$$\mathfrak{M}_{n} \rightarrow \mathfrak{M}_{n + 1}$$

is defined by the R²D architecture. Thus,

$$\mu_{n} \not\equiv \mu_{n + 1}$$

as boundary-defined state identities, even if two state spaces happen to have equal cardinality or an abstract mathematical isomorphism.

**Theorem 4 --- Multiplicity Is Boundary-Specific**

At adjacent boundaries,

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|,$$

whereas

$$W_{n + 1,j} = \left| \pi_{n + 1}^{-1}(j) \right|.$$

The two cardinalities belong to different boundary-defined formal microstate domains.

Therefore,

$$W_{n,i} \not\equiv W_{n + 1,j}$$

as count objects.

They may have the same numerical value,

$$W_{n,i} = W_{n + 1,j},$$

without counting the same possibilities. Thus, multiplicity is not recursively carried as an unchanged object. Each boundary defines its own multiplicity through its own compatible realization domain and classification map.

**Theorem 5 --- Logarithmic Additivity Under Unrestricted Compatible Composition**

For unrestricted compatible composition,

$W_{joint} = \prod_{a = 1}^{m}W_{a}$.

Therefore,

$S_{joint} = \ln W_{joint} = \sum_{a = 1}^{m}\ln W_{a} = \sum_{a = 1}^{m}S_{a}$.

Thus, logarithmic addition is the additive reading of multiplicative composition.

**Theorem 6 --- Possibility Is an Across-Boundary Entropy Difference**

From Definition 20,

$P_{n,i} = \ln\left( \frac{\Theta_{n + 1 \mid n,i}}{W_{n,i}} \right)$.

Therefore,

$$P_{n,i} = S_{n + 1 \mid n,i}^{comp} - S_{n,i}.$$

Proof

Substitute

$$S_{n + 1 \mid n,i}^{comp} = \ln \Theta_{n + 1 \mid n,i}$$

and

$$S_{n,i} = \ln W_{n,i}.$$

Then

$$P_{n,i} = \ln \Theta_{n + 1 \mid n,i} - \ln W_{n,i}.$$

Theorem 7 --- Directional Enclosing-Multiplicity Identity

For a readable transition $i \rightarrow k$,

$\Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} = \ln\left( \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} \right)$.

Proof

Using

$$\Delta P = \ln\left( \frac{\Theta_{n + 1 \mid n,k}/W_{n,k}}{\Theta_{n + 1 \mid n,i}/W_{n,i}} \right)$$

and

$\Delta S = \ln\left( \frac{W_{n,k}}{W_{n,i}} \right)$,

the local multiplicity factors cancel, leaving the enclosing multiplicity ratio.

**Theorem 8 --- Uniform Enclosing Extension Produces No Directional Possibility**

If two local macrostates have equal compatible enclosing extension multiplicity,

$$K_{n + 1 \mid n,i} = K_{n + 1 \mid n,k},$$

then

$$\Delta P_{n,i \rightarrow k} = 0.$$

Proof

By definition,

$$\Delta P_{n,i \rightarrow k} = \ln\left( \frac{K_{n + 1 \mid n,k}}{K_{n + 1 \mid n,i}} \right).$$

If the extension multiplicities are equal,

$$\Delta P_{n,i \rightarrow k} = \ln 1 = 0.$$

Conversely, for positive extension multiplicities,

$$\Delta P_{n,i \rightarrow k} = 0$$

implies

$$K_{n + 1 \mid n,i} = K_{n + 1 \mid n,k}.$$

Therefore, enclosing multiplicity supplies possibility while unequal enclosing compatibility supplies direction.

**Theorem 9 --- Reconstruction of Enclosing Multiplicity**

If the compatibility fibers

$$\left\lbrace\mathcal{E}_{n + 1 \mid n,i} \right\rbrace_{i \in \mathcal{M}_{n}}$$

form a disjoint partition of the enclosing possibility domain, then

$\Theta_{n + 1} = \sum_{i}\Theta_{n + 1 \mid n,i}$.

Because

$$\Theta_{n + 1 \mid n,i} = W_{n,i}K_{n + 1 \mid n,i} = W_{n,i}e^{P_{n,i}},$$

it follows that

$\Theta_{n + 1} = \sum_{i}W_{n,i}e^{P_{n,i}}$.

The summation index is local, but every term is an enclosing multiplicity.

**Theorem 10 --- Multiplicity Invariance Under Realization**

Occurrence and occupancy do not change native multiplicity while the boundary classification remains fixed.

Proof

Multiplicity is

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|.$$

Changes in

$$\nu_{n,i}$$

or

$$c_{n,i}$$

do not change the classification map $\pi_{n}$ or its preimage unless the boundary itself is redefined. Therefore,

$$\delta W_{n,i} = 0$$

under realization within a fixed native landscape.

**Theorem 11 --- Exact Multiplicity Closure**

For any completed local return

$$i_{0} \rightarrow i_{1} \rightarrow \cdots \rightarrow i_{m} = i_{0},$$

the net entropic change is

$$\Delta S_{n,\mathcal{C}} = 0.$$

Proof

The multiplicity ratios telescope:

$\prod_{r = 0}^{m - 1}\frac{W_{n,i_{r + 1}}}{W_{n,i_{r}}} = 1$.

Taking the logarithm gives

$\sum_{r = 0}^{m - 1}\Delta S_{n,i_{r} \rightarrow i_{r + 1}} = 0$.

Thus possible local multiplicity closes exactly.

**Theorem 12 --- Asymmetric Possibility Need Not Close**

For

$$i \rightarrow k$$

under enclosing condition H,

$$\Delta P_{H} = \ln\left( \frac{K_{k}^{H}}{K_{i}^{H}} \right).$$

For the return

$$k \rightarrow i$$

under enclosing condition L,

$$\Delta P_{L} = \ln\left( \frac{K_{i}^{L}}{K_{k}^{L}} \right).$$

Therefore,

$$\Delta P_{\mathcal{C}} = \ln\left( \frac{K_{k}^{H}K_{i}^{L}}{K_{i}^{H}K_{k}^{L}} \right).$$

Thus,

$$\Delta S_{\mathcal{C}} = 0$$

does not imply

$$\Delta P_{\mathcal{C}} = 0.$$

Possibility closes only when

$$K_{k}^{H}K_{i}^{L} = K_{i}^{H}K_{k}^{L}.$$

**Theorem 13 --- Local Path Non-recoverability Under Recursive Carry**

Suppose two distinguishable local closures

$$\mathcal{C}_{n,a} \neq \mathcal{C}_{n,b}$$

are both compatible realizations of the same enclosing occurrence

$$\chi_{n + 1}^{(r)}.$$

Recursive carry classifies both according to that enclosing occurrence:

$$\kappa_{n}\left( \mathcal{C}_{n,a} \right) = \chi_{n + 1}^{(r)},$$

and

$$\kappa_{n}\left( \mathcal{C}_{n,b} \right) = \chi_{n + 1}^{(r)}.$$

Therefore,

$$\kappa_{n}^{-1}\left( \chi_{n + 1}^{(r)} \right)$$

contains more than one subordinate realization.

The enclosing occurrence alone therefore does not uniquely determine which peer-source closure or internal local path was realized. Thus, recursive carry can preserve count meaning while removing recoverable local path identity.

**Theorem 14 --- Occurrence-Count Loss Identity**

For an oriented two-leg closure, define

$$\eta_{n,a,\mathcal{C}} = \frac{\nu_{na,L}}{\nu_{n,a,H}},$$

with orientation chosen such that

$$0 < \eta_{n,a,\mathcal{C}} \leq 1.$$

The logarithmic occurrence-count loss is

$$L_{\tau,n,a,\mathcal{C}} = - {\ln\eta}_{n,a,\mathcal{C}}.$$

Because

$$0 < \eta_{n,a,\mathcal{C}} \leq 1,$$

it follows that

$$L_{\tau,n,a,\mathcal{C}} \geq 0.$$

Equality holds exactly when

$$\nu_{n,a,L} = \nu_{n,a,H}.$$

Thus,

$$L_{\tau,n,a,\mathcal{C}} = 0 \Longleftrightarrow \eta_{n,a,\mathcal{C}} = 1.$$

and

$$L_{\tau,n,a,\mathcal{C}} > 0 \Longleftrightarrow 0 < \eta_{n,a,\mathcal{C}} < 1.$$

**Theorem 15 --- Accumulated Count-Geometry Identity**

For positive adjacent recurrence ratios between $B_{n}$ and $B_{N}$,

$$\boxed{H_{N \mid n} = \ln\left\lbrack \frac{\left| \lambda_{N} \right|/\left| \lambda_{n} \right|}{\prod_{j = n}^{N - 1}\rho_{j + 1 \mid j}} \right\rbrack.}$$

If one recurrence-comparison domain jointly counts the recurrence classes across the chain, then

$$\prod_{j = n}^{N - 1}\rho_{j + 1 \mid j} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{N} \right)}{N_{\mathcal{D}_{R}}\left( \chi_{n} \right)},$$

and therefore

$$H_{N \mid n} = \ln\left( \frac{\left| \lambda_{N} \right|}{\left| \lambda_{n} \right|} \right) - \ln\left( \frac{N_{\mathcal{D}_{R}}\left( \chi_{N} \right)}{N_{\mathcal{D}_{R}}\left( \chi_{n} \right)} \right).$$

**Proof**

By Definition 37,

$$H_{N \mid n} = \Lambda_{N \mid n} - \Gamma_{N \mid n}.$$

Substituting the definitions of $\Lambda$ and $\Gamma$ gives the first expression. The second follows because the product of adjacent recurrence-count ratios telescopes when every ratio is defined over one common recurrence-comparison domain.

### A.4 Postulates of Recursive Realization

**Postulate 1 --- Proportional Occurrence Realization**

For a fixed realization relation at $B_{n}$, and for a sufficiently resolved realization domain, realized occurrence count proportionally realizes the native multiplicity landscape.

For readable macrostates $i$ and $k$,

$$\frac{\nu_{n,k}}{\nu_{n,i}} \approx \frac{W_{n,k}}{W_{n,i}}.$$

Equivalently,

$$\Delta\tau_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k}.$$

This is a proportional relation, not an identity:

$$\nu_{n,i} \neq W_{n,i}.$$

The postulate states that native multiplicity determines the **relative occurrence-count structure** within a specified realization relation. It does not require vanishing local asymmetry:

$$\Delta A_{n,i \rightarrow k}\text{~}\text{need~not~equal}\text{~}0.$$

Local asymmetry enters separately through the occupancy-realization postulate:

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}.$$

Therefore, under proportional occurrence realization,

$$\boxed{\Delta G_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}.}$$

Using

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k},$$

gives

$$\Delta G_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k}.$$

Thus, native multiplicity structures relative occurrence realization, while enclosing asymmetry biases the occupancy produced by that occurrence relation.

This distinction is central:

$$\begin{aligned}
\Delta S & \longrightarrow \text{relative~occurrence~structure}, \\
\Delta A & \longrightarrow \text{occupancy~bias}.
\end{aligned}$$

Postulate 1 therefore does not state that an enclosing directional bias changes the native relative occurrence-count relation itself.

**Postulate 2 --- Asymmetry-Biased Occupancy Realization**

For a readable transition

$$i \rightarrow k$$

at $B_{n}$, local asymmetry determines how the realized occurrence relation is expressed as occupancy. R²D postulates

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}.$$

Using

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k},$$

this becomes

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} - {R\Delta}_{n,i \rightarrow k}.$$

For a fixed occurrence relation,

$$\Delta\tau_{n,i \rightarrow k} = \text{constant},$$

a change in enclosing-defined local asymmetry produces the corresponding change in relative occupancy:

$$\delta\left( \Delta G_{n,i \rightarrow k} \right) = \delta\left( \Delta A_{n,i \rightarrow k} \right).$$

This is the immediate local realization postulate of R²D.

It does not state that occupancy generates asymmetry. The causal ordering remains

$$\text{enclosing~compatibility~and~constraint} \Longrightarrow \Delta A_{n} \Longrightarrow \text{local~occupancy~realization}.$$

**Postulate 3 --- Finite-Count Directional Efficiency Under Asymmetric Closure**

A finite asymmetric closure can realize its opposed legs with unequal occurrence-count efficiency. For a binary local realization with finite positive counts

$$N_{i} > 0,\quad\quad N_{k} > 0,$$

define the opposed finite-count realization factors

$$\epsilon_{H} = \frac{N_{i}}{N_{k} + 1},$$

and

$$\epsilon_{L} = \frac{N_{k}}{N_{i} + 1}.$$

Their product is

$$\epsilon_{H}\epsilon_{L} = \frac{N_{i}N_{k}}{\left( N_{i} + 1 \right)\left( N_{k} + 1 \right)}.$$

For finite positive counts,

$$0 < \epsilon_{H}\epsilon_{L} < 1.$$

This inequality is a derived finite-count result. R²D postulates that under asymmetric closure this product gives the directional occurrence-count efficiency of the completed cycle:

$$\eta_{n,a,\mathcal{C}} = \epsilon_{H}\epsilon_{L}.$$

Thus,

$$\frac{\nu_{n,a,L}}{\nu_{n,a,H}} = \frac{N_{i}N_{k}}{\left( N_{i} + 1 \right)\left( N_{k} + 1 \right)}.$$

The corresponding logarithmic occurrence-count loss is then, by the occurrence-count loss theorem,

$$L_{\tau,n,a,\mathcal{C}} = - {\ln\eta}_{n,a,\mathcal{C}}.$$

or

$$L_{\tau,n,a,\mathcal{C}} = \ln\left\lbrack \frac{\left( N_{i} + 1 \right)\left( N_{k} + 1 \right)}{N_{i}N_{k}} \right\rbrack.$$

The finite-count product is derived. Its identification with directional occurrence-count efficiency is postulated. No count destruction is implied. The postulate states that finite asymmetric realization produces nonreciprocal occurrence-count efficiency around closure.

**Postulate 4 --- The R2D Law**

Consider one realized enclosing occurrence associated with readable transition

$$\chi_{n + 1}:j \rightarrow k.$$

The enclosing occurrence defines the compatible peer closures through which it is locally realized:

$$\chi_{n + 1}^{(r)} \Rightarrow \left( \mathcal{C}_{n,a} \right)_{a \in I_{n}} \in \mathfrak{D}_{n + 1,\chi}.$$

Let

$$\mathcal{C}_{n,a}$$

be one representative peer closure from an equivalent peer class associated with that enclosing occurrence.

Its net closure asymmetry is

$$\Delta A_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}} - \Delta R_{n,a,\mathcal{C}}.$$

Within a common recurrence-comparison domain $\mathcal{D} _ {R}$, define

$$\rho_{n + 1 \mid n,a} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)}.$$

At $B_{n + 1}$, the same recursively organized occurrence is read through distinguishability

$$\lambda_{n + 1}$$

and total enclosing constraint

$$C_{n + 1} = C_{n + 1}^{out} + C_{n + 1}^{\Phi}.$$

R2D postulates

$$\boxed{\Delta A_{n,a,\mathcal{C}} = \left( C_{n + 1}^{out} + C_{n + 1}^{\Phi} \right)\lambda_{n + 1}\rho_{n + 1 \mid n,a}.}$$

Equivalently,

$$\boxed{\Delta P_{n,a,\mathcal{C}} - \Delta R_{n,a,\mathcal{C}} = C_{n + 1}\lambda_{n + 1}\rho_{n + 1 \mid n,a}.}$$

Or, without forming the ratio,

$$\boxed{\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = C_{n + 1}\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right).}$$

The two sides are different boundary-specific count expressions. On the left, closure asymmetry contains local retention defined only by the productive component of enclosing constraint. On the right, the full enclosing constraint, including both productive and background-associated components, multiplies enclosing distinguishability and enclosing recurrence.

The postulate therefore does **not** state

$$\mathcal{C}_{n,a} \Rightarrow \chi_{n + 1}^{(r)}.$$

The causal relation is instead

$$\chi_{n + 1}^{(r)} \Rightarrow \mathcal{C}_{n,a}.$$

Recursive carry,

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)},$$

is the complementary cross-boundary reclassification.

The R2D law postulates an invariant recurrence-weighted relation between these two boundary-specific readings of one recursively organized occurrence. It assigns no physical time unit to either recurrence count.

If the relevant peer closures are not equivalent, the peer index $a$ must remain explicit and no representative-peer reduction is assumed.

**Postulate 5 --- The Second Law of Recursive Counting**

For an oriented representative peer closure, occurrence-count loss is defined by

$$L_{\tau,n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right) \geq 0.$$

This relation is derived from the definition of directional occurrence-count efficiency and is not itself the second-law postulate.

Let

b~n+1~^-^

and

b~n+1~^+^

be the enclosing background counts before and after the corresponding realization relation, with

δ~C~ Φ~n+1~ = ln(b~n+1~^+^/b~n+1~^-^).

R²D postulates

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

Therefore,

$$\delta_{\mathcal{C}}\Phi_{n + 1} = - \Delta\tau_{n,a,\mathcal{C}} \geq 0.$$

This equality is between logarithmic count coordinates.

It does not assert arithmetic equality between raw occurrence counts and raw background counts.

Rather, the postulate identifies two boundary-specific readings of one recursively organized realization:

$$\begin{aligned}
B_{n,a}: & \quad\text{unequal~directional~occurrence-count~efficiency}, \\
B_{n + 1}: & \quad\text{background~increment}.
\end{aligned}$$

Thus,

$$\text{occurrence-count~loss~at~the~representative~peer}\mspace{6mu} \longleftrightarrow \mspace{6mu}\text{enclosing~background~increment}.$$

Nothing is destroyed. The primitive irreversible relation is the correspondence between nonreciprocal local occurrence-count realization and enclosing nondirectional background.

The quantitative relation between

$$C_{n + 1}^{\Phi}\lambda_{n + 1}$$

and

$$\delta_{\mathcal{C}}\Phi_{n + 1}$$

is not separately postulated in Part I.

**Postulate 6 --- Terminal Limits and Causal Orientation**

R²D postulates a lower and upper realized limit to the recursive hierarchy. The smallest realized boundary is

$$B_{\alpha}.$$

It defines primitive distinguishable recurrence within the realized hierarchy. No realized subordinate boundary

$$B_{\alpha - 1}$$

is required.

The largest presently realized boundary is

$$B_{\omega}.$$

Its realized macrostate path is open:

$$\mathcal{O}_{\omega}:i_{\omega,0} \rightarrow i_{\omega,1} \rightarrow \cdots \rightarrow i_{\omega,m},$$

with

$$i_{\omega,m} \neq i_{\omega,0}.$$

Therefore,

$$\mathcal{O}_{\omega} \neq \mathcal{C}_{\omega}.$$

No completed terminal closure exists for recursive reclassification into a presently realized :

$$\mathcal{C}_{\omega}\overset{\kappa_{\omega}}{\mapsto}B_{\omega + 1}\quad\text{is~not~defined~within~the~presently~realized~hierarchy}.$$

For every nonterminal boundary,

$$B_{n} < B_{\omega},$$

local directional asymmetry is defined by an enclosing relation:

$$\Delta A_{n} = \Delta P_{n} - {\Delta R}_{n}.$$

At $B_{\omega}$, no further realized enclosing boundary is available from which to define the terminal orientation by another relation. R²D therefore postulates that the unresolved nonclosure of the open terminal path supplies the causal orientation of the realized hierarchy.

Denote this unresolved terminal asymmetry by

$${\Delta A}_{\omega,\mathcal{O}}.$$

It is not defined as

$${\Delta P}_{\omega} - {\Delta R}_{\omega},$$

because that would require a presently realized $\mathcal{C} _ {\omega}$.

Thus,

$$\text{terminal~}\text{nonclosure} \Longrightarrow \text{causal~orientation~of~subordinate~enclosing~relations}.$$

The lower and upper limits therefore have different roles:

$$B_{\alpha} = \text{primitive~recurrence},$$

while

$$B_{\omega} = \text{terminal~open~realization}.$$

Local closure provides the recurring realization structure of the hierarchy.

Terminal nonclosure supplies its unresolved causal orientation.

### A.5 Corollaries and Derived Consequences

**Corollary 1 --- Constrained Occupancy Relation**

From the definition of local asymmetry,

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k},$$

and the asymmetry-biased occupancy-realization postulate,

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k},$$

it follows that

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k}.$$

Thus, relative occupancy is determined by the realized occurrence relation together with enclosing-defined possibility and retention. This relation is exact conditional on Postulate 2.

**Corollary 2 --- Occupancy Under Proportional Realization**

Under proportional realization,

$$\Delta\tau_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k}.$$

Therefore,

$$\Delta G_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k}.$$

Using the directional enclosing-multiplicity identity,

$$\Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} = \ln\left( \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} \right),$$

gives

$$\Delta G_{n,i \rightarrow k} \approx \ln\left( \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} \right) - {\Delta R}_{n,i \rightarrow k}.$$

Equivalently,

$$\frac{c_{n,k}}{c_{n,i}} \approx \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}}e^{- R_{n,i \rightarrow k}}.$$

In the absence of retention,

$${\Delta R}_{n,i \rightarrow k} = 0,$$

so

$$\frac{c_{n,k}}{c_{n,i}} \approx \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}}.$$

Thus, in the proportional-realization limit, relative local occupancy reproduces the relative enclosing multiplicity compatible with the local alternatives.

This is the formal meaning of the statement: **possibility pulls occupancy**.

The causal meaning is enclosing-to-local: unequal enclosing compatibility defines the local occupancy bias.

**Corollary 3 --- Mode-Exchange Relation**

At the threshold between two candidate structural macrostates $i$ and $k$,

$$c_{n,i} = c_{n,k}.$$

Therefore,

$$\Delta G_{n,i \rightarrow k} = 0.$$

By Postulate 2,

$$\Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k} = 0.$$

Hence,

$$\Delta A_{n,i \rightarrow k} = - \Delta\tau_{n,i \rightarrow k}.$$

Under proportional realization,

$$\Delta\tau_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k},$$

so

$$\Delta A_{n,i \rightarrow k} \approx - \Delta S_{n,i \rightarrow k}.$$

Using

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k},$$

the mode-exchange condition becomes

$${\Delta R}_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k}.$$

Therefore,

$$\Delta R_{n,i \rightarrow k} \approx \ln\left( \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} \right).$$

Local structural exchange occurs when retention offsets the complete enclosing-compatible multiplicity difference between the competing states.

**Corollary 4 --- Possible Multiplicity Closure Does Not Imply Reciprocal Occurrence Realization**

For every completed local closure,

$$\Delta S_{n,a,\mathcal{C}} = 0.$$

When

$$L_{\tau,n,a,\mathcal{C}} > 0,$$

we have

$$\Delta S_{n,a,\mathcal{C}} = 0$$

Thus, exact possible-count closure does not imply reciprocal occurrence-count realization. Multiplicity and occurrence therefore have distinct closure conditions.

The distinction is possible multiplicity can close exactly while occurrence-count efficiency need not be reciprocal.

**Corollary 5 --- The Second-Law Background Increment Is Nonnegative**

From the occurrence-count loss theorem,

$$L_{\tau,n,a,\mathcal{C}} \geq 0.$$

Postulate 5 gives

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

Therefore,

$$\delta_{\mathcal{C}}\Phi_{n + 1} \geq 0.$$

Moreover,

$$\delta_{\mathcal{C}}\Phi_{n + 1} = 0$$

if and only if

$$L_{\tau,n,a,\mathcal{C}} = 0,$$

which occurs if and only if

$$\eta_{n,a,\mathcal{C}} = 1.$$

Thus,

$$\delta_{\mathcal{C}}\Phi_{n + 1} = 0 \Longleftrightarrow \eta_{n,a,\mathcal{C}} = 1,$$

and

$$\delta_{\mathcal{C}}\Phi_{n + 1} > 0 \Longleftrightarrow 0 < \eta_{n,a,\mathcal{C}} < 1.$$

A positive background increment is therefore the enclosing reading of nonreciprocal occurrence-count efficiency at the representative peer closure.

**Corollary 6 --- Distinguishability Does Not Require Productive Constraint**

Distinguishability is defined by the readable interval

$$\lambda_{n + 1}.$$

Its existence is not defined by productive constraint. Therefore,

$$C_{n + 1}^{out} = 0 \not\Rightarrow \lambda_{n + 1} = 0.$$

If background-associated constraint remains nonzero,

$$C_{n + 1}^{\Phi} > 0,$$

then the R2D law becomes

$$\Delta A_{n,a,\mathcal{C}} = C_{n + 1}^{\Phi}\lambda_{n + 1}\rho_{n + 1 \mid n,a}.$$

Thus zero productive constraint does not imply zero enclosing distinguishability or zero recursive realization. Productive constraint is the component that defines local retention and whose enclosing read remains distinguishable output; it does not define whether enclosing distinguishability itself exists.

**Corollary 7 --- Representative-Peer Invariance of the R2D Relation**

Let peer closures

$$\mathcal{C}_{n,a}$$

and

$$\mathcal{C}_{n,b}$$

belong to the same equivalent peer class relative to one enclosing transition class $\chi_{n + 1}$.

Applying the R2D law to representative peer $a$ gives

$$\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = C_{n + 1}\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right),$$

and to representative peer $b$,

$$\Delta A_{n,b,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,b} \right) = C_{n + 1}\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right).$$

Therefore,

$$\boxed{\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = \Delta A_{n,b,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,b} \right).}$$

Equivalently, for positive recurrence ratios,

$$\boxed{\frac{\Delta A_{n,a,\mathcal{C}}}{\rho_{n + 1 \mid n,a}} = \frac{\Delta A_{n,b,\mathcal{C}}}{\rho_{n + 1 \mid n,b}} = C_{n + 1}\lambda_{n + 1}.}$$

Thus equivalent representative peer closures share the same recurrence-weighted R2D relation. No sum or average over peers is implied. The result does not apply to peers that are nonequivalent under the enclosing compatibility relation.

**Corollary 8 --- Stable Enclosing Compatibility Produces Deterministic Peer Correlation**

Let the compatible joint peer-closure relation associated with repeated realizations of enclosing occurrence $\chi$ satisfy

$$\mathfrak{D}_{n + 1,\chi}^{(1)} = \mathfrak{D}_{n + 1,\chi}^{(2)} = \cdots.$$

Then the same classes of peer realizations remain jointly compatible across repeated occurrences. Therefore,

$$\text{stable~enclosing~compatibility} \Longrightarrow \text{persistent~correlation~among~peer~realizations}.$$

R²D identifies this stable within-scale correlation as deterministic law. The correlated peer realizations need not directly cause one another. Their common organization is supplied by the enclosing occurrence relation.

**Corollary 9 --- Background Is Not a Third Directed Coordinate**

Across-boundary readability geometry is defined by two recursively comparable relations: distinguishability scaling and recurrence scaling. The latter is built from the adjacent recurrence ratios

$$\rho_{j + 1 \mid j}.$$

Background is nondirectional within the boundary at which it is background:

$$\Delta\Phi_{n,i \rightarrow k} = 0.$$

Occurrence-count loss may be related to a background increment through

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}},$$

but neither $L_{\tau}$ nor $\Phi$ is independently inserted into the accumulated horizon geometry

$$H_{N \mid n} = \Lambda_{N \mid n} - \Gamma_{N \mid n}.$$

Thus background is not a third directed recurrence coordinate. It is the nondirectional enclosing read of nonreciprocal occurrence realization under the Second Law.

**Corollary 10 --- Two Opposite Readability Horizons**

From the accumulated count-geometry identity,

$$H_{N \mid n} = \Lambda_{N \mid n} - \Gamma_{N \mid n},$$

with

$$\Lambda_{N \mid n} = \ln\left( \frac{\left| \lambda_{N} \right|}{\left| \lambda_{n} \right|} \right)$$

and

$$\Gamma_{N \mid n} = \sum_{j = n}^{N - 1}\ln\rho_{j + 1 \mid j}.$$

The distinguishability-dominant limit is

$$H_{N \mid n} \rightarrow + \infty.$$

When distinguishability remains readable while recursive recurrence becomes unresolved, this defines the distinguishability horizon.

The recurrence-dominant limit is

$$H_{N \mid n} \rightarrow - \infty.$$

When recurrence remains readable while distinguishability becomes unresolved, this defines the recurrence horizon.

At finite relative geometry,

$$\left| H_{N \mid n} \right| < \infty,$$

both relations may remain readable. When they do, closure remains jointly readable.

A mathematical limit alone is not sufficient. The appropriate boundary-relative readability condition must also be satisfied.

**Corollary 11 --- Passive Turbine Architecture**

At every nonterminal boundary, the enclosing occurrence defines the compatible local closure:

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,g}.$$

The local multiplicity landscape determines how that occurrence can be realized through closure.

Recursive carry gives the complementary count reading:

$$\mathcal{C}_{n,g}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.$$

The latter is reclassification, not reverse causation. Thus, enclosing relation determines why, and recursive carry determines how the completed realization is read across boundaries. The turbine is therefore locally active while remaining causally passive with respect to the origin of the enclosing occurrence and its direction.

---
r2d_id: "canon-p1-app-b"
section_title: "Part I — Appendix B: Worked Coin Example"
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
pdf_page_start: 173
pdf_page_end: 194
semantic_amendment: "2026-09-25-causal-architecture-logical-status"
review_status: "authoritative"
---



---

[← Previous](part-i-03.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-05.md)
