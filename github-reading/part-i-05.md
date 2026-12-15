# R²D Canon · Part I · Appendix B · Worked coin example

[← Previous](part-i-04.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-06.md)

## Appendix B: Worked Coin Example

### B.0 Purpose

The coin ensemble provides a finite exact construction of boundary-indexed recursive counting.

The example is not a model of the mechanics of a physical coin toss. No probability, force, energy, trajectory, physical space, or physical time is assumed. The coins supply only finite distinguishable states whose compatible multiplicities can be counted exactly.

The purpose of the construction is to separate four relations that are easily conflated: **possible structure, realization, recursive replacement, and enclosing compatibility.** Three adjacent count levels are used.

At $B_{n - 1}$, one coin has two readable states:

$$H,\quad\quad T.$$

At , $B_{n}$ ten peer $B_{n - 1}$ boundaries are replaced by one new eleven-state multiplicity landscape.

At , $B_{n + 1}$ ten peer $B_{n}$ landscapes are replaced by one new enclosing landscape.

Thus, the recursion is

$$10 \times B_{n - 1} \longrightarrow B_{n},\quad\quad 10 \times B_{n} \longrightarrow B_{n + 1}$$

The second step is especially important.

$B_{n + 1}$ does **not** directly count one hundred unreplaced H/T states. It counts ten already-defined $B_{n}$ landscapes. The fact that the resulting enclosing multiplicity can be written in the familiar closed form

$$\binom{100}{J}$$

is a combinatorial identity obtained from the recursive composition of those ten landscapes. It does not restore the one hundred individual coin states as primitive states at $B_{n + 1}$.

### B.1 The Primitive Coin Boundary

For this construction, $B_{n - 1}$ is taken as the primitive subordinate coin boundary.

At one peer boundary $B_{n - 1,a}$,

$$\mathcal{M}_{n - 1,a} = \left\lbrace H,T \right\rbrace.$$

No nontrivial entropic landscape is assigned beneath the individual coin.

Now let $B_{n}$ contain ten peer coin boundaries:

$$\left\lbrace B_{n - 1,a} \right\rbrace_{a = 1}^{10}.$$

One joint realization of those peers is

$$\mu_{n} = \left( x_{n - 1,1},x_{n - 1,2},\ldots,x_{n - 1,10} \right),\quad\quad x_{n - 1,a} \in \left\lbrace H,T \right\rbrace.$$

The unrestricted formal microstate domain is therefore:

$$\mathfrak{M}_{n} = \left\lbrace H,T \right\rbrace^{10}.$$

Boundary $B_{n}$ does not retain the ten binary state spaces as ten separate readable macrostate systems. It defines a new whole-system classification. Let

$$i = N_{T}$$

be the total number of tails in the joint realization. Then

$$i \in \left\lbrace0,1,\ldots,10 \right\rbrace.$$

The readable macrostate set at $B_{n}$ is

$$\mathcal{M}_{n} = \left\lbrace0,1,\ldots,10 \right\rbrace.$$

Thus, ten two-state peer boundaries have not become twenty macrostates. They have been replaced by one eleven-state landscape.

$$10 \times \left\lbrace H,T \right\rbrace\neq \mathcal{M}_{n}.$$

Rather,

$$\left\lbrace B_{n - 1,a} \right\rbrace_{a = 1}^{10} \longrightarrow \mathcal{M}_{n} = \left\lbrace0,\ldots,10 \right\rbrace.$$

The eleven-state landscape belongs to $B_{n}$.

### **B.2 Formal Microstates and the** $B_{n}$ **Multiplicity Landscape**

Boundary $B_{n}$ classifies each formal microstate by

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}$$

with

$$\pi_{n}\left( \mu_{n} \right) = N_{T}\left( \mu_{n} \right).$$

For example,

$$\mu_{n} = (H,H,T,H,T,T,H,H,T,H)$$

is one formal microstate and satisfies

$$\pi_{n}\left( \mu_{n} \right) = 4.$$

The multiplicity of macrostate $i$ is therefore

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right| = \binom{10}{i}.$$

Its logarithmic coordinate is

$$S_{n,i} = \ln W_{n,i} = \ln\binom{10}{i}.$$

The native multiplicity landscape is

$$\mathcal{W}_{n} = \left\lbrace\binom{10}{i} \right\rbrace_{i = 0}^{10}.$$

The total multiplicity is

$$\Theta_{n} = \left| \mathfrak{M}_{n} \right| = 2^{10}.$$

The mutually exclusive macrostate fibers partition the formal microstate domain:

$$2^{10} = \sum_{i = 0}^{10}\binom{10}{i}.$$

This displays the two primitive count operations: compatible possibilities multiply while mutually exclusive alternatives add.

The ten binary peer domains compose multiplicatively:

$$2^{10} = \prod_{a = 1}^{10}{2.}$$

The resulting mutually exclusive whole-system states add:

$$\Theta_{n} = \sum_{i = 0}^{10}W_{n,i}.$$

The whole is therefore not the arithmetic sum of ten-coin state spaces. It is a newly classified multiplicity of compatible joint realizations.

### B.3 Realization Does Not Create the Multiplicity Landscape

The distinction between possible structure and realization can now be made exact. Before any particular joint realization occurs,

$$W_{n,i} = \binom{10}{i}$$

is already fixed by the boundary-defined classification. For example,

$$W_{n,0} = 1,$$

whereas

$$W_{n,5} = 252.$$

A transition of one subordinate coin may change which formal microstate is realized and may therefore change which macrostate is occupied. It does not change either of these multiplicities. Thus

$$\text{subordinate~transition} \longrightarrow \text{change~of~realization},$$

but

$$\text{subordinate~transition}\not\longrightarrow\text{creation~of~}W_{n,i}.$$

The multiplicity landscape belongs to the boundary-defined possibility domain. The subordinate events realize that landscape. They do not generate it. This is the first causal distinction exposed by the coin construction.

### B.4 Boundary-Relative Transitions

At peer boundary $B_{n - 1,a}$,

$$H_{a} \rightarrow T_{a}$$

is a readable macrostate transition. Relative to $B_{n}$, however, the same change is a transition between formal microstates:

$$\mu_{n} = \left( x_{1},\ldots,H_{a},\ldots,x_{10} \right)$$

to

$$\mu_{n}' = \left( x_{1},\ldots,T_{a},\ldots,x_{10} \right).$$

Hence

$$\mu_{n} \rightarrow \mu_{n}'$$

is a microstate transition relative to $B_{n}$.

If the initial formal microstate contains $i$ tails, $B_{n}$ reads the consequence

$$i \rightarrow i + 1.$$

It need not read which peer supplied the transition. Therefore,

$$\text{macrostate~transition~at~}B_{n - 1,a} = \text{microstate~transition~relative~to~}B_{n}.$$

Resolving the subordinate transition changes the count boundary.

It does not reveal the same transition at finer resolution while preserving the same state classification.

### **B.5 Native Direction Within the** $B_{n}$ **Landscape**

Consider the adjacent $B_{n}$ transition

$$i \rightarrow i + 1.$$

The native multiplicity ratio is

$$\frac{W_{n,i + 1}}{W_{n,i}} = \frac{\binom{10}{i + 1}}{\binom{10}{i}} = \frac{10 - i}{i + 1}.$$

Therefore,

$$\Delta S_{n,i \rightarrow i + 1} = \ln\left( \frac{10 - i}{i + 1} \right).$$

For

$$5 \rightarrow 6,$$

this gives

$$\Delta S_{n,5 \rightarrow 6} = \ln\left( \frac{5}{6} \right) < 0.$$

The native $B_{n}$ landscape therefore contains greater multiplicity at $i = 5$ than at $i = 6$.

Nothing about this result refers yet to an enclosing boundary.

### **B.6 The Second Replacement: Ten** $B_{n}$ Landscapes Define $B_{n + 1}$

Now introduce ten equivalent peer $B_{n}$ boundaries:

$$\left\lbrace B_{n,a} \right\rbrace_{a = 1}^{10}.$$

Each peer has its own eleven-state landscape

$$\mathcal{M}_{n,a} = \left\lbrace0,\ldots,10 \right\rbrace,$$

with

$$W_{n,a,i_{a}} = \binom{10}{i_{a}}.$$

At this point the individual $H/T$ states at $B_{n - 1}$ have already been replaced as the readable state classification of each $B_{n}$ peer. The objects entering the next recursive composition are therefore **ten** $B_{n}$ **landscapes**, not one hundred individually readable coins.

Let the enclosing boundary classify a joint peer macrostate tuple

$$\left( i_{1},i_{2},\ldots,i_{10} \right)$$

by

$$J = \sum_{a = 1}^{10}i_{a}.$$

Then

$$J \in \left\lbrace0,1,\ldots,100 \right\rbrace,$$

and

$$\mathcal{M}_{n + 1} = \left\lbrace0,1,\ldots,100 \right\rbrace.$$

This is another replacement:

$$10 \times \mathcal{M}_{n} \longrightarrow \mathcal{M}_{n + 1}.$$

The enclosing state $J$ is a new classification of the ten $B_{n}$ peer states. It is not a direct re-reading of one hundred primitive $H/T$ variables.

### B.7 Enclosing Multiplicity Is a Sum of Compatible Products

For one specified peer-state tuple

$$\left( i_{1},\ldots,i_{10} \right),$$

the multiplicities of the ten compatible $B_{n}$ landscapes multiply:

$$W_{tuple} = \prod_{a = 1}^{10}W_{n,a,i_{a}} = \prod_{a = 1}^{10}\binom{10}{i_{a}}.$$

An enclosing macrostate $J$ permits every mutually exclusive peer-state tuple satisfying

$$i_{1} + \cdots + i_{10} = J.$$

Those alternatives add. Therefore, the enclosing multiplicity is defined recursively as

$$W_{n + 1,J} = \sum_{\begin{array}{r}
i_{1} + \cdots + i_{10} = J
\end{array}}{\prod_{a = 1}^{10}W_{n,a,i_{a}}}.$$

For the ten equivalent coin landscapes,

$$W_{n + 1,J} = \sum_{\begin{array}{r}
i_{1} + \cdots + i_{10} = J
\end{array}}{\prod_{a = 1}^{10}\binom{10}{i_{a}}}.$$

The multivariate Vandermonde identity then gives

$$W_{n + 1,J} = \binom{100}{J}.$$

The logical order matters. The primitive recursive definition is

$$W_{n + 1,J} = \sum_{\text{compatible~}B_{n}\text{~tuples}}{\prod_{a}W_{n,a,i_{a}}}.$$

The expression

$$\binom{100}{J}$$

is its closed-form evaluation.

It does **not** mean that $B_{n + 1}$ has restored one hundred unreplaced coin states as its primitive constituents. Thus, recursive replacement preserves the correct count consequence without preserving subordinate state identity. Subordinate identity is replaced. Subordinate multiplicity remains consequential. The total unrestricted multiplicity follows in the same way:

$$\Theta_{n + 1} = \prod_{a = 1}^{10}\Theta_{n,a} = \left( 2^{10} \right)^{10} = 2^{100}.$$

Again, $2^{100}$ is the result of recursively multiplying ten $B_{n}$ landscape multiplicities.

### **B.8 A Representative** $\mathbf{B} _ {\mathbf{n}}$ **Landscape Inside** $\mathbf{B} _ {\mathbf{n + 1}}$

Select one representative peer $g$ and let its local macrostate be $i$.

For fixed enclosing state $J$, the other nine $B_{n}$ landscapes must jointly satisfy

$$\sum_{a \neq g}i_{a} = J - i.$$

The compatible enclosing multiplicity associated with local state $i$ is therefore

$$\Theta_{n + 1 \mid n,g,i}^{(J)} = W_{n,g,i}\sum_{\begin{array}{r}
\sum_{a \neq g}i_{a} = J - i
\end{array}}{\prod_{a \neq g}W_{n,a,i_{a}}}.$$

Using

$$W_{n,a,i_{a}} = \binom{10}{i_{a}},$$

gives

$$\Theta_{n + 1 \mid n,g,i}^{(J)} = \binom{10}{i}\sum_{\begin{array}{r}
\sum_{a \neq g}i_{a} = J - i
\end{array}}{\prod_{a \neq g}\binom{10}{i_{a}}}.$$

The nine-landscape sum evaluates by Vandermonde to

$$\binom{90}{J - i}.$$

Hence

$$\Theta_{n + 1 \mid n,g,i}^{(J)} = \binom{10}{i}\binom{90}{J - i}.$$

Again, the factor

$$\binom{90}{J - i}$$

is the closed-form count of the compatible compositions of **nine** $B_{n}$ **landscapes**.

It should not be interpreted as $B_{n + 1}$ directly resolving ninety individual coins.

The compatible enclosing extension multiplicity per local possibility is

$$K_{n + 1 \mid n,g,i}^{(J)} = \frac{\Theta_{n + 1 \mid n,g,i}^{(J)}}{W_{n,g,i}}.$$

Therefore,

$$K_{n + 1 \mid n,g,i}^{(J)} = \binom{90}{J - i}.$$

and

$$P_{n,g,i}^{(J)} = \ln\binom{90}{J - i}.$$

Possibility is therefore not the native size of the selected $B_{n}$ macrostate. It is the logarithmic multiplicity of compatible enclosing realization available per local possibility.

### B.9 Uniform Enclosing Extension Produces No Direction

Remove the restriction to one fixed enclosing macrostate $J$. For every formal possibility belonging to the selected $B_{n}$ peer, the other nine $B_{n}$ landscapes are unrestricted. Therefore,

$$K_{n + 1 \mid n,g,i} = \prod_{a \neq g}\Theta_{n,a}.$$

Since

$$\Theta_{n,a} = 2^{10},$$

we obtain

$$K_{n + 1 \mid n,g,i} = \left( 2^{10} \right)^{9} = 2^{90}$$

for every $i$. Therefore,

$$P_{n,g,i} = 90\ln 2$$

for every $i$, and

$$\Delta P_{n,g,i \rightarrow k} = 0.$$

Thus, large enclosing multiplicity alone does not create direction. Direction requires unequal enclosing compatibility:

$$K_{n + 1 \mid n,g,i} \neq K_{n + 1 \mid n,g,k}.$$

### B.10 Directional Possibility Under a Fixed Enclosing State

For the adjacent local alternative

$$i \rightarrow i + 1$$

under fixed enclosing state $J$,

$$\Delta P_{n,g,i \rightarrow i + 1}^{(J)} = \ln\left( \frac{K_{n + 1 \mid n,g,i + 1}^{(J)}}{K_{n + 1 \mid n,g,i}^{(J)}} \right).$$

Using the exact extension multiplicities,

$$\Delta P_{n,g,i \rightarrow i + 1}^{(J)} = \ln\left\lbrack \frac{\binom{90}{J - i - 1}}{\binom{90}{J - i}} \right\rbrack.$$

Therefore,

$$\Delta P_{n,g,i \rightarrow i + 1}^{(J)} = \ln\left( \frac{J - i}{91 - J + i} \right).$$

This is an exact enclosing-defined directional count difference. No realization postulate has been used.

### B.11 Exact Reversal of Native Local Bias

Let

$$J = 60$$

and consider the local transition

$$5 \rightarrow 6.$$

The native $B_{n}$ landscape gives

$$\Delta S_{n,5 \rightarrow 6} = \ln\left( \frac{5}{6} \right) \approx - 0.1823.$$

The native landscape therefore favors $i = 5$.

The enclosing compatibility difference is

$$\Delta P_{n,5 \rightarrow 6}^{(60)} = \ln\left( \frac{55}{36} \right) \approx 0.4238.$$

The enclosing relation therefore favors $i = 6$.

The complete compatible-count difference is

$$\Delta S + \Delta P = \ln\left( \frac{5}{6} \right) + \ln\left( \frac{55}{36} \right),$$

so

$$\Delta S + \Delta P = \ln\left( \frac{275}{216} \right) \approx 0.2415 > 0.$$

Equivalently,

$$\frac{\Theta_{n + 1 \mid n,6}^{(60)}}{\Theta_{n + 1 \mid n,5}^{(60)}} = \frac{275}{216} > 1.$$

**Thus, native** $\mathbf{B} _ {\mathbf{n}}$ **multiplicity favors 5 while enclosing-compatible multiplicity favors 6.**

Nothing about

$$W_{n,i} = \binom{10}{i}$$

has changed.

Only the enclosing compatibility relation has changed.

**Therefore, changing only enclosing compatibility can create, eliminate, or reverse local directional possibility.**

This is an exact combinatorial result.

It also strengthens the separation between structure and realization. The subordinate transition neither creates the native landscape nor defines the enclosing relation capable of reversing its directional significance.

### B.12 Reconstruction of the Fixed Enclosing State

The compatibility fibers associated with one selected $B_{n}$ peer partition the fixed enclosing macrostate $J$. Therefore,

$$W_{n + 1,J} = \sum_{i}\Theta_{n + 1 \mid n,i}^{(J)}.$$

For the coin construction,

$$\binom{100}{J} = \sum_{i}\binom{10}{i}\binom{90}{J - i}.$$

Because

$$e^{P_{n,i}^{(J)}} = \binom{90}{J - i},$$

the same identity is

$$W_{n + 1,J} = \sum_{i}W_{n,i}e^{P_{n,i}^{(J)}}.$$

The enclosing state is reconstructed from mutually exclusive local classifications multiplied by their compatible enclosing extensions.

B.13 Productive Constraint and Occupancy: The First R2D Realization Postulate

Everything above is exact combinatorics. Now introduce an R²D realization relation. For

$$5 \rightarrow 6,$$

choose

$$\lambda_{n,5 \rightarrow 6} = 1.$$

Let the productive component of enclosing constraint satisfy

$$C_{n + 1}^{out} \geq 0$$

This productive component defines retention across the distinguishable step:

$$\Delta R_{n,5 \rightarrow 6} = C_{n + 1}^{out}\lambda_{n,5 \rightarrow 6}.$$

Hence

$$\Delta R_{n,5 \rightarrow 6} = C_{n + 1}^{out}.$$

The local transition asymmetry is

$$\Delta A_{n,5 \rightarrow 6} = \Delta P_{n,5 \rightarrow 6}^{(60)} - \Delta R_{n,5 \rightarrow 6}.$$

R²D then postulates

$$\Delta G_{n,5 \rightarrow 6} = \Delta\tau_{n,5 \rightarrow 6} + \Delta A_{n,5 \rightarrow 6}.$$

Under proportional occurrence realization,

$$\Delta\tau_{n,5 \rightarrow 6} \approx \Delta S_{n,5 \rightarrow 6}.$$

Therefore,

$$\Delta G_{n,5 \rightarrow 6} \approx \Delta S_{n,5 \rightarrow 6} + \Delta P_{n,5 \rightarrow 6}^{(60)} - \Delta R_{n,5 \rightarrow 6}.$$

For the unit distinguishability chosen here,

$$\Delta G_{n,5 \rightarrow 6} \approx \ln\left( \frac{275}{216} \right) - C_{n + 1}^{out}.$$

Thus

$$\frac{c_{n,6}}{c_{n,5}} \approx \frac{275}{216}e^{- C_{n + 1}^{out}}.$$

The combinatorics determine the enclosing-compatible bias. The productive constraint determines local retention, while the occupancy response remains an R2D realization prediction.

### B.13 Local Closure Under Changing Enclosing Compatibility

Now consider the local return

$$\mathcal{C}_{n,g}:5 \rightarrow 6 \rightarrow 5.$$

Let the forward leg occur under

$$J_{H} = 60.$$

Then

$$\Delta P_{H} = \ln\left( \frac{55}{36} \right).$$

Let the return leg occur under

$$J_{L} = 40.$$

For the reverse transition $6 \rightarrow 5$,

$$\Delta P_{L} = \ln\left( \frac{56}{35} \right).$$

The accumulated enclosing possibility difference around the local closure is therefore

$$\Delta P_{n,g,\mathcal{C}} = \Delta P_{H} + \Delta P_{L},$$

giving

$$\Delta P_{n,g,\mathcal{C}} = \ln\left( \frac{55}{36}\frac{56}{35} \right) = \ln\left( \frac{154}{63} \right) > 0.$$

The native $B_{n}$ multiplicity closes exactly:

$$\Delta S_{n,g,\mathcal{C}} = \ln\left( \frac{5}{6} \right) + \ln\left( \frac{6}{5} \right),$$

so

$$\Delta S_{n,g,\mathcal{C}} = 0.$$

Thus,

$$\Delta S_{n,g,\mathcal{C}} = 0\quad\quad\text{while}\quad\quad\Delta P_{n,g,\mathcal{C}} > 0.$$

The local landscape returns. The enclosing compatibility relation does not compose with its reciprocal. This is exact combinatorics. If retention is also specified around the closure, define

$$\Delta R_{n,g,\mathcal{C}} = \sum_{\chi \in \mathcal{C}_{n,g}}\Delta R_{n,g,\chi}$$

and

$$\Delta A_{n,g,\mathcal{C}} = \Delta P_{n,g,\mathcal{C}} - \Delta R_{n,g,\mathcal{C}}.$$

Neither $\Delta A_{n,g,\mathcal{C}}$ nor $\Delta R_{n,g,\mathcal{C}}$ follows from the coin combinatorics alone.

### B.14 An Open Enclosing Path Organizes All Equivalent Peers

Let the enclosing boundary follow an open state path

$$\mathcal{O}_{n + 1}:J_{0} \rightarrow J_{1} \rightarrow \cdots \rightarrow J_{m},$$

with

$$J_{m} \neq J_{0.}$$

For a selected $B_{n}$ peer and local alternative

$$i \rightarrow i + 1,$$

each enclosing state $J$ defines

$$\Delta P_{n,i \rightarrow i + 1}^{\left( J_{r} \right)} = \ln\left( \frac{J_{r} - i}{91 - J_{r} + i} \right).$$

For example, with $i = 5$,

$$60 \rightarrow 61 \rightarrow 62$$

gives

$$\Delta P^{(60)} = \ln\left( \frac{55}{36} \right),\Delta P^{(61)} = \ln\left( \frac{56}{35} \right),$$

and

$$\Delta P^{(62)} = \ln\left( \frac{57}{34} \right).$$

Because the ten $B_{n}$ landscapes are equivalent under the enclosing classification,

$$K_{n + 1 \mid n,a,i}^{(J)} = K_{n + 1 \mid n,b,i}^{(J)}$$

for equivalent peers $a$ and $b$.

Hence

$$\Delta P_{n,a,i \rightarrow i + 1}^{(J)} = \Delta P_{n,b,i \rightarrow i + 1}^{(J)}.$$

One enclosing compatibility relation therefore simultaneously defines the same directional possibility relation for every equivalent peer. The peer transitions do not have to communicate that organization laterally. They share the same enclosing compatibility relation. Whether realized occupancy follows that changing possibility relation is an R²D realization postulate.

### B.15 Enclosing Occurrence and Recursive Carry

The static multiplicity construction also clarifies the distinction between causal definition and recursive readout. Consider a realized enclosing occurrence

$$\chi_{n + 1}^{(r)}.$$

R²D proposes that it defines the compatible set of peer closures through which it is locally realized:

$$\chi_{n + 1}^{(r)} \Longrightarrow \left( \mathcal{C}_{n,a} \right)_{a = 1}^{10} \in \mathfrak{D}_{n + 1,\chi}.$$

For a representative peer,

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,g}.$$

This is the causal realization relation.

After the local closure is completed, reading that same realization from $B_{n + 1}$ changes its count meaning:

$$\mathcal{C}_{n,g}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.$$

The second relation does not mean that the local closure causes the enclosing occurrence. It is recursive reclassification. Thus,

$$\begin{aligned}
\text{causal~definition:}\quad\quad & \chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,g}, \\
\text{recursive~readout:}\quad\quad & \mathcal{C}_{n,g}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.
\end{aligned}$$

The static coin combinatorics demonstrate that adjacent boundaries possess different state classifications of recursively related count structure.

The realized causal and carry relations remain R²D propositions.

### B.16 Occurrence Realization and Closure Recurrence

Occurrence realization introduces distinctions not contained in static multiplicity. Let the two opposed ordered legs of a closure be

$$\mathcal{H}_{n,a}$$

and

$$\mathcal{L}_{n,a}.$$

Within a specified finite realization domain $\mathcal{D}$, define

$$\nu_{n,a,H} = N_{\mathcal{D}}\left( \mathcal{H}_{n,a} \right)$$

and

$$\nu_{n,a,L} = N_{\mathcal{D}}\left( \mathcal{L}_{n,a} \right).$$

These are path occurrence counts. They count completed realizations of the entire opposed legs. They are not sums of the state occurrence counts of their constituent transitions.

Define the directional leg-realization efficiency

$$\eta_{n,a,\mathcal{C}} = \frac{\nu_{n,a,L}}{\nu_{n,a,H}},$$

with orientation chosen so that

$$0 < \eta_{n,a,\mathcal{C}} \leq 1.$$

Reciprocal realization satisfies

$$\eta_{n,a,\mathcal{C}} = 1,$$

while nonreciprocal realization satisfies

$$0 < \eta_{n,a,\mathcal{C}} < 1.$$

The logarithmic opposed-leg occurrence difference is

$$\Delta\tau_{n,a,\mathcal{C}} = \ln \eta_{n,a,\mathcal{C}},$$

and the occurrence-count loss is

$$L_{\tau,n,a,\mathcal{C}} = - \Delta\tau_{n,a,\mathcal{C}} = - \ln \eta_{n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right).$$

This should not be confused with closure recurrence.

Choose a finite recurrence-comparison domain $\mathcal{D} _ {R}$. Define

$$N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)$$

as the number of completed recurrences of the local closure and

$$N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)$$

as the number of recurrences of the corresponding enclosing transition class in the same domain. Their adjacent recurrence ratio is

$$\boxed{\rho_{n + 1 \mid n,a} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)}.}$$

The static coin construction does not determine this ratio. It is a realization quantity entering the R2D law.

Thus the occurrence quantities answer different questions:

$$\begin{matrix}
\Delta\tau_{n,i \rightarrow k} & :\quad\text{relative state occurrence}, \\
L_{\tau,n,a,\mathcal{C}} & :\quad\text{opposed-leg occurrence nonreciprocity}, \\
\rho_{n + 1 \mid n,a} & :\quad\text{recurrence of the enclosing transition relative to local closure recurrence}.
\end{matrix}$$

No physical time is assumed in any of these definitions.

### B.17 Finite-Count Directional Efficiency

The static coin construction does not determine the directional efficiency of realized occurrence. R²D introduces a separate finite-count postulate.

Let

$$N_{i} > 0,\quad\quad N_{k} > 0$$

be the finite counts entering the two opposed realization factors.

Define

$$\epsilon_{H} = \frac{N_{i}}{N_{k} + 1},$$

and

$$\epsilon_{L} = \frac{N_{k}}{N_{i} + 1}.$$

Then

$$\epsilon_{H}\epsilon_{L} = \frac{N_{i}N_{k}}{\left( N_{i} + 1 \right)\left( N_{k} + 1 \right)}.$$

For finite positive counts,

$$0 < \epsilon_{H}\epsilon_{L} < 1.$$

For the symmetric example

$$N_{i} = N_{k} = 5,$$

we obtain

$$\epsilon_{H} = \epsilon_{L} = \frac{5}{6},$$

and therefore

$$\epsilon_{H}\epsilon_{L} = \frac{25}{36}.$$

R²D postulates

$$\eta_{n,g,\mathcal{C}} = \epsilon_{H}\epsilon_{L}.$$

Thus the complete leg-realization counts must satisfy

$$\frac{\nu_{n,g,L}}{\nu_{n,g,H}} = \frac{25}{36}.$$

The corresponding occurrence-count loss is

$$L_{\tau,n,g,\mathcal{C}} = \ln\left( \frac{36}{25} \right).$$

The inequality of the finite-count product is mathematical. Its identification with directional leg-realization efficiency is an R²D postulate.

### B.18 Second-Law Readout

R²D's Second Law proposes

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,g,\mathcal{C}}.$$

For the finite example,

$$\delta_{\mathcal{C}}\Phi_{n + 1} = \ln\left( \frac{36}{25} \right).$$

If

δ~C~ Φ~n+1~ = ln(b~n+1~^+^/b~n+1~^-^),

then

b~n+1~^+^/b~n+1~^-^ = 36/25.

The local reading is

$$\eta_{n,g,\mathcal{C}} = \frac{25}{36},$$

while the enclosing-background reading is

b~n+1~^+^/b~n+1~^-^ = 36/25.

No count is transported or destroyed. The relation is between two boundary-specific logarithmic count readings linked by the R²D Second-Law postulate. The coin construction does not identify a physical object corresponding to $b_{n + 1}$. It specifies the count relation that any later physical mapping must satisfy.

### B.19 What the Coin Construction Establishes

The coin construction separates exact mathematics from R²D realization and causal claims.

**Exact combinatorial results:**

A new boundary replaces subordinate state spaces with a new classification.

At $B_{n}$,

$$\mathcal{M}_{n} = \left\lbrace0,\ldots,10 \right\rbrace.$$

At $B_{n + 1}$,

$$\mathcal{M}_{n + 1} = \left\lbrace0,\ldots,100 \right\rbrace.$$

The $B_{n + 1}$ landscape is recursively defined from ten $B_{n}$ landscapes:

$$W_{n + 1,J} = \sum_{\sum_{a}i_{a} = J}{\prod_{a}W_{n,a,i_{a}}}.$$

For the coin construction this evaluates to

$$W_{n + 1,J} = \binom{100}{J}.$$

The equality does not imply that one hundred $B_{n - 1}$ coin states remain primitive at $B_{n + 1}$.

It shows that recursive replacement preserves their multiplicity consequence.

The example further establishes that subordinate transitions change realization but do not create native multiplicity. Uniform enclosing extension produces no directional possibility. Unequal enclosing compatibility produces directional possibility. And changing only enclosing compatibility can reverse local directional support.

For the explicit case,

$$\Delta S_{5 \rightarrow 6} = \ln\left( \frac{5}{6} \right) < 0,$$

while

$$\Delta P_{5 \rightarrow 6}^{(60)} = \ln\left( \frac{55}{36} \right) > 0,$$

and

$$\Delta S + \Delta P = \ln\left( \frac{275}{216} \right) > 0.$$

The example also proves that a local multiplicity path may close while enclosing possibility does not:

$$\Delta S_{n,g,\mathcal{C}} = 0\quad\quad\text{with}\quad\quad\Delta P_{n,g,\mathcal{C}} \neq 0.$$

These are mathematical results.

**What requires R²D realization postulates:**

The combinatorics do not establish

$$\Delta G = \Delta\tau + \Delta A.$$

They do not establish proportional occurrence realization,

$$\Delta\tau \approx \Delta S.$$

They do not establish

$$\eta_{n,g,\mathcal{C}} = \epsilon_{H}\epsilon_{L}.$$

They do not establish the R²D law, or

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,g,\mathcal{C}}.$$

Those are realization propositions applied to the exact count architecture.

**What the coins establish about causal agency:**

The coin construction does establish something stronger than simple statistical dependence.

A subordinate transition cannot be the origin of the multiplicity landscape whose occupancy it changes because that landscape is already defined independently of the particular realization.

Likewise, a $B_{n}$ transition cannot by itself define the $B_{n + 1}$ compatibility relation that can reverse the directional significance of that transition. Thus, the local event realizes structure it does not generate.

That is an exact consequence of the recursive count construction. The enclosing-to-local causal ordering is not an additional assumption appended to that construction. It is the formal consequence of two facts already established above: the compatible subordinate realization has microstate meaning only relative to the enclosing state definition, and the subordinate transition cannot define the enclosing compatibility relation that can change its directional significance.

For a realized enclosing occurrence and one compatible local closure, this ordering is written

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,g}.$$

The arrow does not introduce a new source of causal structure. It records which compatible local realization belongs to the enclosing occurrence. Physical claims about how particular systems realize this relation remain domain-specific and testable.

Recursive carry is separately

$$\mathcal{C}_{n,g}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.$$

The second arrow is boundary-relative reclassification, not bottom-up causal production.

The coin ensemble therefore demonstrates the formal distinction at the center of R²D:

**Possible structure is defined by the boundary.**

**Enclosing compatibility defines directional support.**

**Subordinate events realize that structure.**

**Recursive replacement preserves count consequence without preserving subordinate state identity.**

This is the exact mathematical architecture. The additional empirical burden belongs to realization postulates and domain-specific physical mappings, not to a separately imported top-down causal assumption.

---
r2d_id: "canon-p1-app-c"
section_title: "Part I — Appendix C: Symbol Summary"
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
pdf_page_start: 195
pdf_page_end: 209
semantic_amendment: "none"
review_status: "authoritative"
---



---

[← Previous](part-i-04.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-06.md)
