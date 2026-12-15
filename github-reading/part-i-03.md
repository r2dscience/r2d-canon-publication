# R²D Canon · Part I · Appendix A · Notation and definitions

[← Previous](part-i-02.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-04.md)

## Appendix A: Formalism of Dimensionless Recursive Counting

### A.0 Notation and Logical Conventions

A recursive count boundary is denoted

$B_{n}$,

where $n$ indexes the boundary relative to which a quantity is defined or read.

The smallest realized count boundary is denoted

$$B_{\alpha},$$

and the largest presently realized count boundary is denoted

$$B_{\omega}.$$

Thus,

$$\alpha \leq n \leq \omega.$$

The indices $\alpha$ and $\omega$ are reserved for these two limits of the realized hierarchy.

A macrostate readable at $B_{n}$ is denoted

$$i_{n} \in \mathcal{M}_{n}.$$

When the boundary is already clear, the shorter notation $i$ is used.

A readable macrostate transition at $B_{n}$ is denoted

$$i_{n} \rightarrow k_{n}.$$

A finite readable macrostate path that returns to its initial macrostate is denoted

$$\mathcal{O}_{n}.$$

A return that is compatible with recursive carry into the enclosing boundary is a closure,

$$\mathcal{C}_{n}.$$

A quantity indexed by

$$n,i \rightarrow k$$

belongs to one readable transition at $B_{n}$.

A quantity indexed by

$$n,\mathcal{C}$$

is accumulated around one closure at $B_{n}$.

A conditional quantity such as

$$\Theta_{n + 1 \mid n,i}$$

belongs to the enclosing boundary $B_{n + 1}$ but is conditioned on macrostate $i$ at $B_{n}$.

The enclosing constraint

$$C_{n + 1}$$

is defined on scale $n + 1$. It opposes readable macrostate change at $B_{n}$ and, after recursive carry, acts on the corresponding occurrence relation at $B_{n + 1}$.

No state identity, transition identity, multiplicity, occurrence count, occupancy, or closure identity is assumed to persist independently of the boundary relative to which it is defined.

### A.1 Definitions

#### A.1.1 Boundary, State, and Microstate Structure

**Definition 1 --- Count Boundary**

A count boundary

$$B_{n}$$

defines a count domain.

Relative to $B_{n}$, there may be multiple peer subordinate boundaries

$$\left\lbrace B_{n - 1,a} \right\rbrace_{a \in I_{n - 1}}.$$

Boundary $B_{n}$ determines:

- which joint realizations of its peer subordinate boundaries are compatible;

- which compatible joint realizations belong to the same readable macrostate;

- which differences between macrostates are distinguishable;

- which macrostate transitions are readable;

- which peer-source distinctions are unresolved from.

A boundary need not be a material surface. It is the relation that defines what is distinguishable, what is equivalent, and what is being counted.

The enclosing boundary $B_{n + 1}$ separately determines which realizations and closures at scale $n$ are compatible with its own occurrences.

Thus, each boundary defines the count domain immediately subordinate to itself.

**Definition 2 --- Macrostate**

The readable macrostate set at $B_{n}$ is

$$\mathcal{M}_{n}.$$

A macrostate

$$i \in \mathcal{M}_{n}$$

is one distinguishable state within that count domain.

A macrostate is a boundary-defined classification. It is not itself a microstate occurrence, an occurrence count, or an occupancy.

**Definition 3 --- Readable Macrostate Transition**

For two distinguishable macrostates

$$i,k \in \mathcal{M}_{n},$$

a readable macrostate transition at $B_{n}$ is

$$\chi_{n,i \rightarrow k}:i \rightarrow k.$$

The transition is readable at $B_{n}$ because the distinction between $i$ and $k$ is readable there

**Definition 4 --- Peer Subordinate Realization Domain**

Let

$$\mathfrak{X}_{n - 1,a}$$

denote the possible realization domain of peer subordinate boundary $B_{n - 1,a}$.

A joint peer realization relative to $B_{n}$ is a tuple

$$\mathbf{x}_{n - 1} = \left( x_{n - 1,a} \right)_{a \in I_{n - 1}},\quad\quad x_{n - 1,a} \in \mathfrak{X}_{n - 1,a}.$$

The unrestricted joint realization space is

$$\prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a}.$$

Boundary $B_{n}$ need not permit every element of this product. It defines a compatible subset.

Compatibility is therefore a property of the boundary-defined whole, not a relation independently supplied by the peers.

**Definition 5 --- Formal Microstate**

The formal microstate space at $B_{n}$ is the set of compatible joint peer realizations:

$$\mathfrak{M}_{n} \subseteq \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a}$$

A formal microstate is one element

$$\mu_{n} = \left( x_{n - 1,a} \right)_{a \in I_{n - 1}} \in \mathfrak{M}_{n}.$$

Thus, a formal microstate is one complete compatible joint realization of the peer subordinate boundaries counted by $B_{n}$.

Its complete peer-resolved identity is formally defined but need not be individually readable from $B_{n}$.

**Definition 6 --- Microstate Transition**

A microstate transition relative to $B_{n}$ is a change

$$\mu_{n} \rightarrow \mu_{n}'.$$

An elementary microstate transition may arise from a readable macrostate transition at one peer boundary $B_{n - 1,a}$:

$$B_{n - 1,a}:\quad\quad i \rightarrow k.$$

Relative to $B_{n}$, the same change is a microstate transition.

Thus, a macrostate transition at $B_{n - 1,a}$ is a microstate transition relative to $B_{n}.$

The peer label $a$ is readable from $B_{n - 1,a}$ but need not be distinguishable from its peers at $B_{n}$.

A microstate transition is therefore formally definable at $B_{n}$ without being individually readable there.

**Definition 7 --- Macrostate Classification**

Boundary $B_{n}$ defines the classification map

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}.$$

The relation

$$\pi_{n}\left( \mu_{n} \right) = i$$

means that formal microstate $\mu_{n}$ is classified as readable macrostate $i$.

Two formal microstates are macrostate-equivalent when

$$\mu_{n} \sim_{n}\mu_{n}'\quad \Longleftrightarrow \quad\pi_{n}\left( \mu_{n} \right) = \pi_{n}\left( \mu_{n}' \right).$$

Thus,

$$\pi_{n}^{-1}(i)$$

is the complete set of compatible formal microstates classified as macrostate $i$.

The map $\pi_{n}$ is a classification relation. It is not a causal arrow from microstate to macrostate.

**Definition 8 --- Multiplicity**

The multiplicity of macrostate $i$ at $B_{n}$ is

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|.$$

Multiplicity is therefore the number of compatible joint peer realizations classified as macrostate $i$.

It is possible-count structure and is defined prior to any particular realization.

#### A.1.2 Multiplicity, Entropy, Occurrence, and Occupancy

**Definition 9 --- Entropy**

The dimensionless entropy of macrostate $i$ is

$$S_{n,i} = \ln W_{n,i}.$$

For a readable transition

$$i \rightarrow k,$$

the entropic difference is

$$\Delta S_{n,i \rightarrow k} = S_{n,k} - S_{n,i} = \ln\left( \frac{W_{n,k}}{W_{n,i}} \right).$$

In Part I, entropy is only logarithmic possible count. It is not yet thermodynamic entropy.

**Definition 10 --- Total Boundary Multiplicity**

The total possible multiplicity at boundary $B_{n}$ is the cardinality of its formal microstate domain:

$$\Theta_{n} = \left| \mathfrak{M}_{n} \right|.$$

Thus, $\Theta_{n}$ counts all compatible joint peer realizations contained in the count domain defined by $B_{n}$, before classification into readable macrostates.

Because

$$\mathfrak{M}_{n} \subseteq \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a},$$

is the cardinality of the boundary-defined compatible subset of the unrestricted joint peer-realization space.

No summation over macrostates is included in this definition. That relation follows from the macrostate partition theorem.

**Definition 11 --- Total Boundary Entropy**

The total boundary entropy is

$$S_{n}^{tot} = \ln \Theta_{n}.$$

This is distinct from the entropy $S_{n,i}$ of one macrostate and from the transition difference $\Delta S_{n,i \rightarrow k}$.

**Definition 12 --- Native Multiplicity and Entropic Landscapes**

The native multiplicity landscape at $B_{n}$ is

$$\mathcal{W}_{n} = \left\lbrace W_{n,i} \right\rbrace_{i \in \mathcal{M}_{n}}.$$

The corresponding entropic landscape is

$$\mathcal{S}_{n} = \left\lbrace S_{n,i} \right\rbrace_{i \in \mathcal{M}_{n}}.$$

These landscapes define possible-count structure.

Realization occupies this structure but does not create or alter the native multiplicity while the boundary classification remains fixed.

**Definition 13 --- Microstate Occurrence**

A microstate occurrence at $B_{n}$ is one realized instance of a formally possible microstate:

$$\mu_{n}^{(r)} \in \mathfrak{M}_{n}.$$

If

$$\pi_{n}\left( \mu_{n}^{(r)} \right) = i,$$

then that realization contributes one occurrence associated with macrostate $i$.

The complete peer-resolved identity of $\mu_{n}$ need not be readable from $B_{n}$. What $B_{n}$ reads is its macrostate classification.

A microstate occurrence is therefore one realized count of a formally possible joint peer realization.

**Definition 14 --- Microstate-Occurrence Count**

Let

$$\nu_{n,i}$$

denote the number of realized microstate occurrences classified as macrostate $i$ within a specified finite realization domain. Its logarithmic occurrence coordinate is

$$\tau_{n,i} = \ln \nu_{n,i}.$$

For a readable transition

$$i \rightarrow k,$$

the net occurrence-count difference is

$$\Delta\tau_{n,i \rightarrow k} = \tau_{n,k} - \tau_{n,i} = \ln\left( \frac{\nu_{n,k}}{\nu_{n,i}} \right).$$

The realization domain is a finite domain of count. It is not assumed to be a time interval. The logarithmic occurrence coordinate is an occurrence statistic, not a closure recurrence count.

**Definition 15 --- Macrostate Occupancy**

Let

$$c_{n,i}$$

denote the realized occupancy of macrostate $i$ in a specified realized configuration. Its logarithmic occupancy coordinate is

$$G_{n,i} = \ln c_{n,i}.$$

For a readable transition

$$i \rightarrow k,$$

the occupancy difference is

$$\Delta G_{n,i \rightarrow k} = G_{n,k} - G_{n,i} = \ln\left( \frac{c_{n,k}}{c_{n,i}} \right).$$

**Definition 16 --- Structural Macrostate**

The structural macrostate at $B_{n}$ is the macrostate of maximum occupancy:

$$i_{n}^{\ast } = {\ast {\arg\ \max}}_{i \in \mathcal{M}_{n}}c_{n,i}.$$

Because the logarithm is monotonic,

$$i_{n}^{\ast } = {\ast {\arg\ \max}}_{i \in \mathcal{M}_{n}}G_{n,i}.$$

**Definition 17 --- Structural Macrostate Transition**

A structural macrostate transition is a readable change in occupancy mode:

$$i_{n}^{\ast } \rightarrow k_{n}^{\ast }.$$

It is the net structural change in the occupancy landscape.

It does not identify one particular microstate transition or peer-source trajectory.

#### A.1.3 Enclosing Compatibility and Possibility

**Definition 18 --- Enclosing Compatibility Fiber**

Consider a specified local boundary $B_{n}$ contained within $B_{n + 1}$.

Let

$$\mathfrak{M}_{n + 1}$$

be the possible formal microstate domain at the enclosing boundary.

For local macrostate

$$i \in \mathcal{M}_{n},$$

define the enclosing compatibility fiber

$$\mathcal{E}_{n + 1 \mid n,i} = \left\lbrace\mu_{n + 1} \in \mathfrak{M}_{n + 1}:\mu_{n + 1}\text{~}\text{is~compatible~with~local~classification}\text{~}i \right\rbrace.$$

Its multiplicity is

$$\Theta_{n + 1 \mid n,i} = \left| \mathcal{E}_{n + 1 \mid n,i} \right|.$$

Thus, $\Theta_{n + 1 \mid n,i}$ counts the possible enclosing realizations at $B_{n + 1}$ that are compatible with local macrostate classification $i$ at $B_{n}$.

The conditional index

$$n + 1 \mid n,i$$

means that the **enclosing count is conditioned on a local classification**. It does not imply that macrostate $i$ persists as the same state at $B_{n + 1}$.

When multiple peer boundaries at scale $n$ must be distinguished, retain the peer index explicitly:

$$\mathcal{E}_{n + 1 \mid n,a,i},\quad\quad\Theta_{n + 1 \mid n,a,i}.$$

**Definition 19 --- Enclosing Extension Multiplicity**

For local macrostate

$$i \in \mathcal{M}_{n},$$

let

$$W_{n,i}$$

be its local multiplicity and

$$\Theta_{n + 1 \mid n,i}$$

the multiplicity of enclosing realizations compatible with that local classification.

Define the **mean compatible enclosing extension multiplicity per local possibility** as

$$K_{n + 1 \mid n,i} = \frac{\Theta_{n + 1 \mid n,i}}{W_{n,i}}.$$

Thus,

$$K_{n + 1 \mid n,i}$$

is the mean number of compatible realizations at $B_{n + 1}$ available per formal microstate at $B_{n + 1}$ classified as macrostate $i$.

If every formal microstate

$$\mu_{n} \in \pi_{n}^{-1}(i)$$

has the same number of compatible enclosing extensions, then

$$K_{n + 1 \mid n,i}$$

is that common extension count.

In general, $K_{n + 1 \mid n,i}$ is a **multiplicity**, not a probability or normalized fraction. It measures how extensively a local possibility can participate in compatible realizations of the enclosing count domain.

**Definition 20 --- Possibility**

The possibility associated with local macrostate $i$ is

$$P_{n,i} = \ln K_{n + 1 \mid n,i} = \ln\left( \frac{\Theta_{n + 1 \mid n,i}}{W_{n,i}} \right).$$

Possibility is therefore defined from compatible enclosing multiplicity.

It is not an independent primitive force or local occupancy variable.

For a readable local transition

$$i \rightarrow k,$$

the directional possibility difference is

$$\Delta P_{n,i \rightarrow k} = P_{n,k} - P_{n,i} = \ln\left( \frac{K_{n + 1 \mid n,k}}{K_{n + 1 \mid n,i}} \right).$$

Direction requires unequal enclosing compatibility:

$$K_{n + 1 \mid n,k} \neq K_{n + 1 \mid n,i}.$$

**Definition 21 --- Compatible Enclosing Entropy**

The compatible enclosing entropy conditioned on local macrostate $i$ is

$$S_{n + 1 \mid n,i}^{comp} = \ln \Theta_{n + 1 \mid n,i}.$$

Therefore,

$$P_{n,i} = S_{n + 1 \mid n,i}^{comp} - S_{n,i}.$$

Possibility is thus an across-boundary logarithmic possible-count difference.

#### A.1.4 Distinguishability, Constraint, Retention, and Asymmetry

**Definition 22 --- Distinguishability**

For a readable transition

$$i \rightarrow k$$

at $B_{n}$, the distinguishable interval is

$$\lambda_{n,i \rightarrow k}$$

It is oriented:

$$\lambda_{n,k \rightarrow i} = - \lambda_{n,i \rightarrow k}.$$

Its magnitude

$$\left| \lambda_{n,i \rightarrow k} \right|$$

is the distinguishable size of the transition.

No primitive spatial, mechanical, energetic, or temporal interpretation is assumed.

**Definition 23 --- Enclosing Constraint**

The enclosing constraint associated with a local realization at $B_{n}$ is

$C_{n + 1} \geq 0$.

It is defined by the enclosing count relation at Bₙ₊₁. The total constraint can be decomposed into productive and background-associated components. Only the productive component participates in retention against local distinguishability at Bₙ; the complete constraint enters the enclosing recurrence read of the R2D law.

When constraint differs between branches, conditions, or peer realizations, the appropriate additional index is retained.

**Definition 24 --- Retention**

For the readable transition

$$i \rightarrow k,$$

retention is

$${\Delta R}_{n,i \rightarrow k} = C_{n + 1}^{out}\lambda_{n,i \rightarrow k}.$$

Because $C_{n + 1}^{out} > 0$ retention inherits the orientation of $\lambda_{n,i \rightarrow k}$:

$${\Delta R}_{n,k \rightarrow i} = - \Delta R_{n,i \rightarrow k}.$$

**Definition 25 --- Net Local Asymmetry**

The net local asymmetry associated with transition

$$i \rightarrow k$$

is the directional possibility remaining after retention:

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k}.$$

This defines what local asymmetry is.

Its effect on occupancy is specified separately by the asymmetric occupancy-realization postulate.

#### A.1.5 Return, Closure, and Occurrence-Count Loss

**Definition 26 --- Macrostate Return**

A macrostate return at $B_{n}$ is a finite readable path

$$\mathcal{R}_{n}:i_{0} \rightarrow i_{1} \rightarrow \cdots \rightarrow i_{m}$$

such that

$i_{m} = i_{0}$.

A return is defined entirely by local path completion.

**Definition 27 --- Closure**

A macrostate return at $B_{n}$ is a closure relative to $B_{n + 1}$ when it is compatible with at least one enclosing occurrence at $B_{n + 1}$.

The closure is denoted

$$\mathcal{C}_{n,a}$$

when the peer label $a$ must be retained.

The path is readable locally from $B_{n}$.

From $B_{n + 1}$, its peer-source identity and internal macrostate path need not remain readable as the same objects.

Thus, return is local path completion whereas closure is local return compatible with an enclosing occurrence. This definition leaves open how many such paths are permissible, which are realized together and in what order. A local return can occur before the enclosing relationship returns.

**Definition 28 --- Asymmetric Closure**

A closure is asymmetric when its opposed structural legs are realized under different enclosing compatibility and/or constraint relations.

For a minimal two-leg closure, label the opposed legs H and L.

Their directional possibilities and retentions may satisfy

$$\Delta P_{n,a,H} \neq - \Delta P_{n,a,L},$$

and/or

$${\Delta R}_{n,a,H} \neq - {\Delta R}_{n,a,L}.$$

Thus, the local macrostate path may close even though the enclosing relations organizing its two legs are not recursive inverses.

**Definition 29 --- Closure Possibility, Retention, and Asymmetry**

For a completed closure at peer $a$,

$$\mathcal{C}_{n,a},$$

let

$$\chi \in \mathcal{C}_{n,a}$$

denote the readable transitions belonging to that closure.

The accumulated directional possibility around the closure is

$$\Delta P_{n,a,\mathcal{C}} = \sum_{\chi \in \mathcal{C}_{n,a}}\Delta P_{n,a,\chi}.$$

The accumulated retention around the closure is

$${\Delta R}_{n,a,\mathcal{C}} = \sum_{\chi \in \mathcal{C}_{n,a}}{\Delta R}_{n,a,\chi}.$$

The **net closure asymmetry** is then

$${\Delta A}_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}} - {\Delta R}_{n,a,\mathcal{C}}.$$

Thus, ${\Delta A} _ {n,a,\mathcal{C}}$ measures the enclosing-defined directional asymmetry that remains after possibility and retention have been accumulated around the completed local closure.

Complete retention around the closure satisfies

$${\Delta A}_{n,a,\mathcal{C}} = 0,$$

or equivalently,

$$\Delta R_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}}.$$

A completed local return does **not** require this condition. The native multiplicity may close exactly while the enclosing-defined closure asymmetry remains nonzero.

**Definition 30 --- Closure Recurrence Count**

Let $\mathcal{D} _ {R}$ be a finite recurrence-comparison domain. For completed closure $\mathcal{C} _ {n,a}$, define

$$N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)$$

as the number of completed recurrences of that closure within $\mathcal{D} _ {R}$.

This is a whole-closure recurrence count. It is distinct from the state occurrence counts $\nu_{n,i}$ and from the opposed-leg occurrence counts $\nu_{n,a,H}$ and $\nu_{n,a,L}$.

No physical time interval is assumed. The recurrence-comparison domain is a finite domain of count.

**Definition 31 --- Occurrence-Count Efficiency and Occurrence-Count Loss**

For an oriented two-leg closure, let

$$\nu_{n,a,H}$$

denote the occurrence count associated with one leg and

$$\nu_{n,a,L}$$

the occurrence count associated with completion of the opposed leg.

Define the directional occurrence-count efficiency of the completed closure as

$$\eta_{n,a,\mathcal{C}} = \frac{\nu_{n,a,L}}{\nu_{n,a,H}}.$$

Choose the closure orientation such that

$$0 < \eta_{n,a,\mathcal{C}} \leq 1.$$

Reciprocal occurrence realization satisfies

$$\eta_{n,a,\mathcal{C}} = 1.$$

Nonreciprocal realization satisfies

$$0 < \eta_{n,a,\mathcal{C}} < 1.$$

Define the logarithmic occurrence-count loss as

$$L_{\tau,n,a,\mathcal{C}} = - {\ln\eta}_{n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right).$$

Reversible occurrence closure satisfies

$$L_{\tau,n,a,\mathcal{C}} = 0.$$

Irreversible occurrence closure satisfies

$$L_{\tau,n,a,\mathcal{C}} > 0.$$

Occurrence-count loss is not destruction or annihilation of count. It is the logarithmic count consequence of unequal directional efficiency between the opposed legs of a completed closure.

#### A.1.6 Enclosing Occurrence, Recursive Carry, and Background

**Definition 32 --- Enclosing Occurrence, Recurrence Ratio, and Recursive Carry**

Consider one realized occurrence at $B_{n + 1}$ associated with readable enclosing transition

$$\chi_{n + 1}:j \rightarrow k.$$

Denote one such enclosing occurrence by

$$\chi_{n + 1}^{(r)}.$$

Let the peer boundaries at scale $n$ be

$$\lbrace B_{n,a}\rbrace_{a \in I_{n}}.$$

The enclosing occurrence defines the compatible joint peer-closure set

$$\mathfrak{D}_{n + 1,\chi}.$$

The causal realization relation is therefore

$$\chi_{n + 1}^{(r)} \Rightarrow \left( \mathcal{C}_{n,a} \right)_{a \in I_{n}} \in \mathfrak{D}_{n + 1,\chi}.$$

The enclosing occurrence defines the compatible peer closures through which it is locally realized. The peer closures do not combine causally to generate the enclosing occurrence.

Within the same recurrence-comparison domain $\mathcal{D} _ {R}$ used in Definition 30, define

$$N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)$$

as the number of completed recurrences of the enclosing transition class. For a representative peer closure with $N_{\mathcal{D} _ {R}}\left( \mathcal{C} _ {n,a} \right) > 0$, the adjacent recurrence ratio is

$$\boxed{\rho_{n + 1 \mid n,a} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)}.}$$

This ratio does not imply a one-to-one event correspondence. It compares the recurrence counts of two boundary-specific readings over one common count domain.

For a compatible peer $a$,

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$$

denotes recursive carry.

Recursive carry is a cross-boundary reclassification relation. It states that a completed local closure, when read from the enclosing boundary, is counted according to the enclosing occurrence to which it belongs. It is not a causal arrow from $B_{n}$ to $B_{n + 1}$.

**Definition 33 --- Background Count**

Let

$$b_{n} > 0$$

denote realized count at $B_{n}$ whose subordinate directional classification is not readable there.

R²D calls this nondirectional realized count **background**.

Its logarithmic coordinate is

$$\Phi_{n} = \ln b_{n}.$$

Within one local landscape, background is common to the readable macrostates:

$$\Delta\Phi_{n,i \rightarrow k} = 0.$$

Background is realized count. It is not enclosing possibility. Thus, no identity

$$\Phi_{n} = P_{n}$$

is assumed.

Background is boundary-relative. Two quantities that are separately background at peer boundaries $B_{n,a}$ and $B_{n,b}$ may define a distinguishable relation from $B_{n + 1}$:

$$\Delta\Phi_{n + 1 \mid n,a:b} = \Phi_{n,a} - \Phi_{n,b}.$$

If this difference is nonzero, it is an enclosing distinction, not local background.

**Definition 34 --- Background Increment**

For a specified realized relation, let

bₙ⁻

and

bₙ⁺

denote background count immediately before and after that realization.

The logarithmic background increment is

δΦₙ = ln(bₙ⁺/bₙ⁻).

For an increment associated specifically with representative closure $\mathcal{C} _ {n + 1}$ and read at $B_{n + 1}$, write

$$\delta_{\mathcal{C}}\Phi_{n + 1}.$$

This is a logarithmic before/after ratio. It does not assert additive composition of raw background counts.

**Definition 35 --- Productive and Dissipative Constraint**

The total enclosing constraint may be decomposed as

$$C_{n + 1} = C_{n + 1}^{out} + C_{n + 1}^{\Phi}.$$

The productive component

$$C_{n + 1}^{out}$$

is the component that defines local retention at Bₙ and whose enclosing realization remains readable as distinguishable output.

The dissipative component

$$C_{n + 1}^{\Phi}$$

does not enter local retention. It contributes to the same total enclosing constrained occurrence, and its realized contribution is read after realization as background-associated.

The corresponding constrained distinguishabilities are

$$C_{n + 1}^{out}\lambda_{n + 1}$$

and

$$C_{n + 1}^{\Phi}\lambda_{n + 1}.$$

They are not separate transitions or separate occurrence pathways.

#### A.1.7 Recurrence and Readability Horizons

**Definition 36 --- Adjacent Recurrence Scaling**

For adjacent boundaries with positive recurrence ratio,

$$\rho_{n + 1 \mid n,a} > 0,$$

define the logarithmic adjacent recurrence scaling

$$\gamma_{n + 1 \mid n,a} = \ln \rho_{n + 1 \mid n,a}.$$

No physical rate or elapsed time is assumed.

**Definition 37 --- Accumulated Count-Geometry Scaling**

For two readable boundaries

$$B_{n},\quad B_{N},\quad\quad N > n,$$

define the accumulated distinguishability scaling

$$\Lambda_{N \mid n} = \ln\left( \frac{\left| \lambda_{N} \right|}{\left| \lambda_{n} \right|} \right),$$

and the accumulated recurrence scaling

$$\Gamma_{N \mid n} = \sum_{j = n}^{N - 1}\ln\rho_{j + 1 \mid j}.$$

The accumulated count-geometry imbalance is

$$\boxed{H_{N \mid n} = \Lambda_{N \mid n} - \Gamma_{N \mid n}.}$$

Equivalently,

$$H_{N \mid n} = \ln\left\lbrack \frac{\left| \lambda_{N} \right|/\left| \lambda_{n} \right|}{\prod_{j = n}^{N - 1}\rho_{j + 1 \mid j}} \right\rbrack.$$

A readability horizon requires this relative scaling together with a boundary-relative loss of resolution of one count relation while the other remains readable. Divergence of $H$ alone does not define a horizon.

**Definition 38 --- Determinism**

For repeated realizations of enclosing transition $\chi$, let

$$\mathfrak{D}_{n + 1,\chi}^{(r)}$$

denote the compatible joint peer-closure relation associated with realization.

When the enclosing compatibility relation remains stable,

$$\mathfrak{D}_{n + 1,\chi}^{(1)} = \mathfrak{D}_{n + 1,\chi}^{(2)} = \cdots,$$

the same classes of peer realizations remain jointly compatible with the same enclosing occurrence relation.

R²D calls the resulting persistent correlation among peer realizations **determinism**. Thus,

$$\text{stable~enclosing~compatibility} \Longrightarrow \text{stable~peer~correlation}.$$

Determinism is a within-scale reading of stable enclosing organization. It does not require primitive causal interaction among the peer realizations themselves.

**Definition 39 --- Across-Scale Coherence**

Let

$$\mathcal{R}_{n}$$

be a relation among compatible subordinate realizations at scale $B_{n}$.

Let

$$\kappa_{n}\left\lbrack \mathbf{x}_{n} \right\rbrack$$

denote the enclosing reclassification of the compatible realization under recursive carry.

The relation is coherent across

$$B_{n} \rightarrow B_{n + 1}$$

when there exists an enclosing relation

$$\mathcal{R}_{n + 1}$$

such that

$$\mathcal{R}_{n}\left( \mathbf{x}_{n} \right) \Longleftrightarrow \mathcal{R}_{n + 1}\left( \kappa_{n}\left\lbrack \mathbf{x}_{n} \right\rbrack \right)$$

for the compatible realizations under consideration. Coherence therefore does not preserve subordinate state identity, peer-source identity, or local path identity.

It preserves relational organization through a boundary at which those constituent identities change count meaning or become unreadable. Thus, state identity may be replaced while relational organization remains coherent.

Determinism and coherence are distinct:

$$\begin{aligned}
\text{determinism} & = \text{stable~correlation~among~peers}, \\
\text{coherence} & = \text{preserved~relational~organization~across~recursive~reclassification}.
\end{aligned}$$

#### A.1.9 Limits of Recursive Realization

**Definition 40 --- Smallest Realized Boundary**

The smallest realized count boundary is denoted

$$B_{\alpha}.$$

It is the lowest boundary at which primitive distinguishable recurrence is defined within the realized R²D hierarchy.

No realized boundary

$$B_{\alpha - 1}$$

is required.

**Definition 41 --- Largest Presently Realized Boundary**

The largest presently realized count boundary is denoted

$$B_{\omega}.$$

Its presently realized path is

$$\mathcal{O}_{\omega}:i_{\omega,0} \rightarrow i_{\omega,1} \rightarrow \cdots \rightarrow i_{\omega,m}.$$

Its openness and causal status are specified by the terminal postulate.

No assumption of a presently realized $B_{\omega + 1}$ is contained in this definition.



---

[← Previous](part-i-02.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-04.md)
