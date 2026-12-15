# R²D Canon · Part I · Appendix C · Symbol summary

[← Previous](part-i-05.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-ii-01.md)

## Appendix C: Symbol Summary

### C.1 Indexing and Logical Conventions

| **Symbol** | **Meaning** |
|:--------------------|:--------------------------------------------------|
| $n$ | Generic recursive boundary level. |
| $B_{n}$ | Count boundary at recursive level $n$. |
| $B_{n - 1,a}$ | Peer boundary immediately subordinate to $B_{n}$. |
| $B_{n + 1}$ | Boundary immediately enclosing $B_{n}$. |
| $a,b$ | Generic peer indices at one recursive level. Either may be used to distinguish peers. |
| $I_{n}$ | Index set of peer boundaries at recursive level $n$. |
| $i,j,k$ | Readable macrostate labels within one boundary-defined count domain. |
| $N > n$ | Generic larger boundary used for accumulated scaling relations. |
| $\alpha$ | Index reserved for the smallest realized recursive boundary. |
| $\omega$ | Index reserved for the largest presently realized recursive boundary. |
| $^{(r)}$ | Optional label for one realized occurrence. The label $r$ is not a recursive boundary index. |
| $H,L$ | Opposed oriented legs of a minimal two-leg closure. |
| $\Delta$ | Oriented difference between states or accumulated oriented difference along a path. |
| $\delta_{\mathcal{C}}$ | Increment associated with one specified realized closure. |
| $n + 1 \mid n$ | Quantity defined or read at $B_{n + 1}$ conditional on a relation at $B_{n}$. |
| $^{tot}$ | Total quantity within one boundary-defined count domain. |
| $^{comp}$ | Quantity associated with compatible enclosing multiplicity. |
| $^{out}$ | Productive or distinguishable-output component. |
| $^{\Phi}$ | Background-associated or dissipative component. |

**Peer-index convention**

The indices $a$ and $b$ identify ordinary peers. No special representative-peer index is required.

When one peer from an equivalent class is selected for the R2D law, retain its ordinary peer index:

$$\mathcal{C}_{n,a}.$$

If peers $a$ and $b$ are equivalent under the relevant enclosing compatibility relation, either may be selected. Their recurrence-weighted R2D readings satisfy

$$\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = \Delta A_{n,b,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,b} \right).$$

Equivalently, for positive recurrence ratios,

$$\frac{\Delta A_{n,a,\mathcal{C}}}{\rho_{n + 1 \mid n,a}} = \frac{\Delta A_{n,b,\mathcal{C}}}{\rho_{n + 1 \mid n,b}}.$$

No averaging over peers is implied.

### C.2 Boundary, State, and Readability Symbols

| **Symbol** | **Meaning** |
|:---------------------------|:-------------------------------------------|
| $B_{n}$ | Count boundary defining the count domain at recursive level $n$. |
| $\mathfrak{X} _ {n - 1,a}$ | Possible realization domain of subordinate peer $B_{n - 1,a}$. |
| $\prod_{a \in I_{n - 1}}\mathfrak{X} _ {n - 1,a}$ Unr | estricted joint peer-realization space subordinate to $B_{n}$. |
| $\mathfrak{M} _ {n}$ | Formal microstate domain at $B_{n}$: the compatible subset of joint peer realizations. |
| $\mu_{n}$ | One formal microstate at $B_{n}$. |
| $\mathcal{M} _ {n}$ | Set of readable macrostates at $B_{n}$. |
| $i \in \mathcal{M} _ {n}$ | One readable macrostate at $B_{n}$. |
| $\pi_{n}$ | Macrostate classification map defined by $B_{n}$. |
| $\mu_{n} \sim_{n}\mu_{n}'$ | Macrostate equivalence of two formal microstates at $B_{n}$. |
| $\pi_{n}^{-1}(i)$ F | iber of compatible formal microstates classified as macrostate $i$. |
| $\chi_{n,i \rightarrow k}$ | Readable macrostate transition $i \rightarrow k$ at $B_{n}$. |
| $\mu_{n} \rightarrow \mu_{n}'$ | Microstate transition relative to $B_{n}$. |
| $\mathcal{R} _ {n}$ | Finite readable macrostate path returning to its initial macrostate. |
| $\mathcal{C} _ {n}$ | Closure: a local return compatible with an enclosing occurrence. |
| $\mathcal{C} _ {n,a}$ | Closure at specified peer $a$. |

The formal microstate domain is

$$\mathfrak{M}_{n} \subseteq \prod_{a \in I_{n - 1}}\mathfrak{X}_{n - 1,a}.$$

A formal microstate is

$$\mu_{n} = \left( x_{n - 1,a} \right)_{a \in I_{n - 1}} \in \mathfrak{M}_{n}.$$

The macrostate classification map is

$$\pi_{n}:\mathfrak{M}_{n} \rightarrow \mathcal{M}_{n}.$$

Macrostate equivalence is

$$\mu_{n} \sim_{n}\mu_{n}' \Longleftrightarrow \pi_{n}\left( \mu_{n} \right) = \pi_{n}\left( \mu_{n}' \right).$$

The fundamental boundary-relative transition relation is

$$\text{macrostate~transition~at~}B_{n - 1,a} = \text{microstate~transition~relative~to~}B_{n}.$$

A microstate transition is therefore formally definable relative to $B_{n}$ without being individually readable as a microstate transition from $B_{n}$.

### C.3 Native Multiplicity and Entropy

| **Symbol** | **Meaning** |
|:---------------------|:-------------------------------------------------|
| $W_{n,i}$ | Native multiplicity of macrostate $i$: number of compatible formal microstates classified as $i$. |
| $S_{n,i}$ | Dimensionless logarithmic possible-count coordinate of macrostate $i$. |
| $\Delta S_{n,i \rightarrow k}$ | Native logarithmic multiplicity difference across readable transition $i \rightarrow k.$ |
| $\Theta_{n}$ | Total possible multiplicity of boundary $B_{n}$. |
| $S_{n}^{tot}$ | Logarithm of total boundary multiplicity. |
| $\mathcal{W} _ {n}$ | Native multiplicity landscape at $B_{n}$. |
| $\mathcal{S} _ {n}$ | Native entropic landscape at $B_{n}$. |

Multiplicity is

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|.$$

Entropy is

$$S_{n,i} = \ln W_{n,i}.$$

The native transition difference is

$$\Delta S_{n,i \rightarrow k} = S_{n,k} - S_{n,i} = \ln\left( \frac{W_{n,k}}{W_{n,i}} \right).$$

Total boundary multiplicity is

$$\Theta_{n} = \left| \mathfrak{M}_{n} \right|.$$

Because the macrostate fibers partition the formal microstate domain,

$$\Theta_{n} = \sum_{i \in \mathcal{M}_{n}}W_{n,i}.$$

Total boundary entropy is

$$S_{n}^{tot} = \ln \Theta_{n}.$$

The native landscapes are

$$\mathcal{W}_{n} = \left\lbrace W_{n,i} \right\rbrace_{i \in \mathcal{M}_{n}},\quad\quad\mathcal{S}_{n} = \left\lbrace S_{n,i} \right\rbrace_{i \in \mathcal{M}_{n}}.$$

For unrestricted compatible composition,

$$W_{joint} = \prod_{a}W_{a},$$

so

$$\ln W_{joint} = \sum_{a}\ln W_{a}.$$

Thus,

$$\text{compatible~joint~possibilities~multiply;}\quad\quad\text{mutually~exclusive~alternatives~add}.$$

### C.4 Enclosing Compatibility and Possibility

| **Symbol** | **Meaning** |
|:--------------------|:--------------------------------------------------|
| $\mathcal{E} _ {n + 1 \mid n,a,i}$ | Enclosing compatibility fiber: enclosing formal microstates compatible with peer $a$ being locally classified as $i$. |
| $\Theta_{n + 1 \mid n,a,i}$ | Multiplicity of the enclosing compatibility fiber. |
| $K_{n + 1 \mid n,a,i}$ | Mean compatible enclosing extension multiplicity per local possibility. |
| $P_{n,a,i}$ | Logarithmic compatible enclosing extension associated with local macrostate $i$. |
| $\Delta P_{n,a,i \rightarrow k}$ | Directional possibility difference between local alternatives $i$ and $k$. |
| $S_{n + 1 \mid n,a,i}^{comp}$ | Compatible enclosing entropy conditioned on the local classification $i$. |

When the peer is already clear, the index $a$ may be suppressed.

The enclosing compatibility fiber is

$$\mathcal{E}_{n + 1 \mid n,a,i} = \left\lbrace\mu_{n + 1} \in \mathfrak{M}_{n + 1}:\mu_{n + 1}\text{~is~compatible~with~peer~}a\text{~locally~classified~as~}i \right\rbrace.$$

Its multiplicity is

$$\Theta_{n + 1 \mid n,a,i} = \left| \mathcal{E}_{n + 1 \mid n,a,i} \right|.$$

The compatible enclosing extension multiplicity is

$$K_{n + 1 \mid n,a,i} = \frac{\Theta_{n + 1 \mid n,a,i}}{W_{n,a,i}}.$$

Possibility is

$$P_{n,a,i} = \ln K_{n + 1 \mid n,a,i}.$$

Directional possibility is

$$\Delta P_{n,a,i \rightarrow k} = P_{n,a,k} - P_{n,a,i} = \ln\left( \frac{K_{n + 1 \mid n,a,k}}{K_{n + 1 \mid n,a,i}} \right).$$

Compatible enclosing entropy is

$$S_{n + 1 \mid n,a,i}^{comp} = \ln \Theta_{n + 1 \mid n,a,i}.$$

Therefore,

$$P_{n,a,i} = S_{n + 1 \mid n,a,i}^{comp} - S_{n,a,i}.$$

The directional enclosing-multiplicity identity is

$$\Delta S_{n,a,i \rightarrow k} + \Delta P_{n,a,i \rightarrow k} = \ln\left( \frac{\Theta_{n + 1 \mid n,a,k}}{\Theta_{n + 1 \mid n,a,i}} \right).$$

Uniform enclosing extension satisfies

$$K_{n + 1 \mid n,a,i} = K_{n + 1 \mid n,a,k} \Longleftrightarrow \Delta P_{n,a,i \rightarrow k} = 0.$$

Thus,

$$\text{enclosing~multiplicity~supplies~possibility;}\quad\quad\text{unequal~enclosing~compatibility~supplies~direction}.$$

### C.5 Occurrence, Occupancy, and Structural Realization

| **Symbol** | **Meaning** |
|:--------------------|:--------------------------------------------------|
| $\mu_{n}^{(r)}$ | One realized formal microstate at $B_{n}$. |
| $\nu_{n,i}$ | Number of realized microstate occurrences classified as macrostate $i$ within a specified finite realization domain. |
| $\tau_{n,i}$ | Logarithmic occurrence coordinate associated with macrostate $i$. |
| $\Delta\tau_{n,i \rightarrow k}$ | Occurrence-coordinate difference between macrostates $i$ and $k$. |
| $c_{n,i}$ | Realized occupancy of macrostate $i$. |
| $G_{n,i}$ | Logarithmic occupancy coordinate. |
| $\Delta G_{n,i \rightarrow k}$ | Logarithmic occupancy difference across transition $i \rightarrow k$. |
| $i_{n}^{\ast }$ | Structural macrostate: macrostate of maximum occupancy. |

One realized microstate is

$$\mu_{n}^{(r)} \in \mathfrak{M}_{n}.$$

If

$$\pi_{n}\left( \mu_{n}^{(r)} \right) = i,$$

that realization contributes one occurrence associated with macrostate $i$.

For positive occurrence count,

$$\tau_{n,i} = \ln \nu_{n,i}.$$

For a readable transition,

$$\Delta\tau_{n,i \rightarrow k} = \tau_{n,k} - \tau_{n,i} = \ln\left( \frac{\nu_{n,k}}{\nu_{n,i}} \right).$$

For positive occupancy,

$$G_{n,i} = \ln c_{n,i}.$$

The occupancy difference is

$$\Delta G_{n,i \rightarrow k} = G_{n,k} - G_{n,i} = \ln\left( \frac{c_{n,k}}{c_{n,i}} \right).$$

The structural macrostate is

$$i_{n}^{\ast } = {\ast {arg\  max}}_{i \in \mathcal{M}_{n}}c_{n,i}.$$

The three primary count types are

$$W_{n,i} = \text{possible~count},$$

and

$$c_{n,i} = \text{realized~occupancy}.$$

Their logarithmic coordinates are

$$S_{n,i},\quad\quad\tau_{n,i},\quad\quad G_{n,i}.$$

These are distinct count types.

### C.6 Distinguishability, Constraint, Retention, and Asymmetry

| **Symbol** | **Meaning** |
|:-------------------|:---------------------------------------------------|
| $\lambda_{n,i \rightarrow k}$ | Oriented readable distinguishability interval between macrostates $i$ and $k$. |
| $C_{n + 1}$ | Total enclosing constraint on the enclosing occurrence; decomposed into productive and background-associated components. Only the productive component enters local retention. |
| $\Delta R_{n,i \rightarrow k}$ | Retention across the readable transition, defined by the productive component of enclosing constraint. |
| $\Delta A_{n,i \rightarrow k}$ | Net local asymmetry across the transition. |
| $C_{n + 1}^{out}$ | Productive/output component of enclosing constraint; defines local retention and remains readable as productive enclosing output. |
| $C_{n + 1}^{\Phi}$ | Background-associated or dissipative component of enclosing constraint; contributes to the total enclosing read but not to local retention. |

Distinguishability is oriented:

$$\lambda_{n,k \rightarrow i} = - \lambda_{n,i \rightarrow k}.$$

Retention is a transition-defined quantity determined by productive constraint:

$$\Delta R_{n,i \rightarrow k} = C_{n + 1}^{out}\lambda_{n,i \rightarrow k}.$$

Hence,

$$\Delta R_{n,k \rightarrow i} = - \Delta R_{n,i \rightarrow k}.$$

Local asymmetry is likewise transition-defined:

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - \Delta R_{n,i \rightarrow k}.$$

The occupancy-realization postulate is

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}.$$

Under proportional occurrence realization,

$$\Delta\tau_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k},$$

so

$$\Delta G \approx \Delta S + \Delta P - \Delta R.$$

The total enclosing constraint is separately decomposed as

$$C_{n + 1} = C_{n + 1}^{out} + C_{n + 1}^{\Phi}.$$

### C.7 Return, Closure, Recurrence, and Occurrence Nonreciprocity

| **Symbol** | **Meaning** |
|:---------------------------|:-------------------------------------------|
| $\mathcal{R} _ {n}$ | Finite readable macrostate return at $B_{n}$. |
| $\mathcal{C} _ {n,a}$ | Closure at peer $a$: a local return compatible with an enclosing occurrence. |
| $\Delta S_{n,a,\mathcal{C}}$ | Net native logarithmic multiplicity difference around the closure. |
| $\Delta P_{n,a,\mathcal{C}}$ | Accumulated directional possibility around the closure. |
| $\Delta R_{n,a,\mathcal{C}}$ | Accumulated retention around the closure. |
| $\Delta A_{n,a,\mathcal{C}}$ | Net enclosing-defined asymmetry remaining around the closure. |
| $N_{\mathcal{D} _ {R}}\left( \mathcal{C} _ {n,a} \right)$ | Number of completed local closure recurrences in recurrence-comparison domain $\mathcal{D} _ {R}$. |
| $N_{\mathcal{D} _ {R}}\left( \chi_{n + 1} \right)$ | Number of completed enclosing transition recurrences in the same comparison domain. |
| $\rho_{n + 1 \mid n,a}$ | Enclosing recurrence count divided by representative local closure recurrence count. |
| $\nu_{n,a,H}$ | Number of completed realizations of oriented closure leg $H$. |
| $\nu_{n,a,L}$ | Number of completed realizations of opposed closure leg $L$. |
| $\eta_{n,a,\mathcal{C}}$ | Directional occurrence-count efficiency of the completed closure. |
| $\Delta\tau_{n,a,\mathcal{C}}$ | Logarithmic opposed-leg occurrence difference, $\ln\eta_{n,a,\mathcal{C}}$. |
| $L_{\tau,n,a,\mathcal{C}}$ | Logarithmic nonreciprocity of the opposed leg-realization counts. |
| $\epsilon_{H},\epsilon_{L}$ | Finite-count realization factors for the opposed closure legs. |
| $N_{i},N_{k}$ | Finite positive counts entering the finite-count directional-efficiency construction. |

Closure possibility is

$$\Delta P_{n,a,\mathcal{C}} = \sum_{\chi \in \mathcal{C}_{n,a}}\Delta P_{n,a,\chi}.$$

Closure retention is

$$\Delta R_{n,a,\mathcal{C}} = \sum_{\chi \in \mathcal{C}_{n,a}}\Delta R_{n,a,\chi}.$$

Closure asymmetry is

$$\Delta A_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}} - \Delta R_{n,a,\mathcal{C}}.$$

Complete retention satisfies

$$\Delta A_{n,a,\mathcal{C}} = 0,$$

or equivalently,

$$\Delta P_{n,a,\mathcal{C}} = \Delta R_{n,a,\mathcal{C}}.$$

Native multiplicity closes exactly:

$$\Delta S_{n,a,\mathcal{C}} = 0.$$

**Closure recurrence**

Within a common recurrence-comparison domain $\mathcal{D} _ {R}$,

$$\rho_{n + 1 \mid n,a} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)}.$$

This ratio is distinct from state occurrence and from opposed-leg occurrence efficiency.

**Complete leg occurrence counts**

The quantities

$$\nu_{n,a,H}$$

and

$$\nu_{n,a,L}$$

count complete realizations of the two opposed ordered closure paths.

Directional occurrence-count efficiency is

$$\eta_{n,a,\mathcal{C}} = \frac{\nu_{n,a,L}}{\nu_{n,a,H}},\quad\quad 0 < \eta_{n,a,\mathcal{C}} \leq 1.$$

The logarithmic opposed-leg difference is

$$\Delta\tau_{n,a,\mathcal{C}} = \ln \eta_{n,a,\mathcal{C}},$$

and occurrence-count loss is

$$L_{\tau,n,a,\mathcal{C}} = - \Delta\tau_{n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right).$$

Thus $\rho$ describes cross-boundary recurrence, whereas $L_{\tau}$ describes local opposed-leg nonreciprocity. These are different quantities.

**Finite-count realization factors**

$$\epsilon_{H} = \frac{N_{i}}{N_{k} + 1},\quad\quad\epsilon_{L} = \frac{N_{k}}{N_{i} + 1}.$$

Therefore,

$$0 < \epsilon_{H}\epsilon_{L} = \frac{N_{i}N_{k}}{\left( N_{i} + 1 \right)\left( N_{k} + 1 \right)} < 1.$$

R2D postulates

$$\eta_{n,a,\mathcal{C}} = \epsilon_{H}\epsilon_{L}.$$

### C.8 Enclosing Occurrence, Recursive Carry, and Causal Direction

| **Symbol** | **Meaning** |
|:------------------------|:----------------------------------------------|
| $\chi_{n + 1}$ | Readable enclosing macrostate transition at $B_{n + 1}$. |
| $\chi_{n + 1}^{(r)}$ | One realized occurrence associated with the enclosing transition. |
| $\mathfrak{D} _ {n + 1,\chi}$ | Set of joint peer closures compatible with one enclosing occurrence. |
| $\mathcal{C} _ {n,a}$ | Closure at selected peer a compatible with the enclosing occurrence. |
| $\kappa_{n}$ | Recursive reclassification under change from $B_{n}$ to $B_{n + 1}$. |

The enclosing compatible-closure set is

$$\mathfrak{D}_{n + 1,\chi} = \left\lbrace\left( \mathcal{C}_{n,a} \right)_{a \in I_{n}}:\left( \mathcal{C}_{n,a} \right)_{a \in I_{n}}\text{~}\text{is~jointly~compatible~with}\text{~}\chi_{n + 1}^{(r)} \right\rbrace.$$

The causal realization relation is

$$\chi_{n + 1}^{(r)} \Longrightarrow \left( \mathcal{C}_{n,a} \right)_{a \in I_{n}} \in \mathfrak{D}_{n + 1,\chi}.$$

For one selected compatible peer $a$,

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,a}.$$

Recursive carry is

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.$$

Thus,

$$\begin{aligned}
\text{causal~definition}\text{:}\quad\quad & \chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,a}, \\
\text{recursive~readout}\text{:}\quad\quad & \mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.
\end{aligned}$$

Recursive carry is reclassification, not reverse causation.

### C.9 Background and the Second Law

| **Symbol** | **Meaning** |
|:------------------------|:----------------------------------------------|
| $b_{n}$ | Realized nondirectional background count at $B_{n}$. |
| $\Phi_{n}$ | Logarithmic background coordinate. |
| b~n+1~^-^ | Enclosing background count before one specified realization relation. |
| b~n+1~^+^ | Enclosing background count after one specified realization relation. |
| $\delta_{\mathcal{C}}\Phi_{n + 1}$ | Enclosing background increment associated with closure $\mathcal{C}$. |
| $\Delta\Phi_{n + 1 \mid n,a:b}$ | Enclosing comparison between background counts associated with peers $a$ and $b$. |

Background is

$$\Phi_{n} = \ln b_{n}.$$

Background is nondirectional relative to the boundary at which it is background:

$$\Delta\Phi_{n,i \rightarrow k} = 0.$$

Peer backgrounds may nevertheless define an enclosing distinction:

$$\Delta\Phi_{n + 1 \mid n,a:b} = \Phi_{n,a} - \Phi_{n,b} = \ln\left( \frac{b_{n,a}}{b_{n,b}} \right).$$

The enclosing background increment is

δ~C~ Φ~n+1~ = ln(b~n+1~^+^/b~n+1~^-^).

The Second Law of Recursive Counting is

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

This relation equates boundary-specific logarithmic count readings. It does not describe bottom-up transport or destruction of count.

### C.10 Recurrence Ratio and the R2D Law

| **Symbol** | **Meaning** |
|:----------------------------|:------------------------------------------|
| $N_{\mathcal{D} _ {R}}\left( \mathcal{C} _ {n,a} \right)$ | Completed representative local closure recurrences in one recurrence-comparison domain. |
| $N_{\mathcal{D} _ {R}}\left( \chi_{n + 1} \right)$ | Completed enclosing transition recurrences in the same domain. |
| $\rho_{n + 1 \mid n,a}$ | Adjacent recurrence ratio, enclosing recurrence divided by local closure recurrence. |
| $\Delta A_{n,a,\mathcal{C}}$ | Net closure asymmetry per local closure recurrence. |
| $C_{n + 1}\lambda_{n + 1}$ | Constrained distinguishability per enclosing recurrence. |

The adjacent recurrence ratio is

$$\rho_{n + 1 \mid n,a} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)}.$$

The R2D law is

$$\boxed{\Delta A_{n,a,\mathcal{C}} = C_{n + 1}\lambda_{n + 1}\rho_{n + 1 \mid n,a}.}$$

Equivalently,

$$\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = C_{n + 1}\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right).$$

With productive and background-associated constraint explicitly separated,

$$\Delta A_{n,a,\mathcal{C}} = \left( C_{n + 1}^{out} + C_{n + 1}^{\Phi} \right)\lambda_{n + 1}\rho_{n + 1 \mid n,a}.$$

For equivalent peers $a$ and $b$,

$$\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = \Delta A_{n,b,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,b} \right).$$

No sum or average over peers is implied.

### C.11 Accumulated Count Geometry and Readability Horizons

| **Symbol** | **Meaning** |
|:------------------------|:----------------------------------------------|
| $\Lambda_{N \mid n}$ | Accumulated logarithmic distinguishability scaling from $B_{n}$ to $B_{N}$. |
| $\Gamma_{N \mid n}$ | Accumulated logarithmic recurrence scaling from $B_{n}$ to $B_{N}$. |
| $H_{N \mid n}$ | Accumulated count-geometry imbalance. |

Define

$$\Lambda_{N \mid n} = \ln\left( \frac{\left| \lambda_{N} \right|}{\left| \lambda_{n} \right|} \right),$$

and

$$\Gamma_{N \mid n} = \sum_{j = n}^{N - 1}\ln\rho_{j + 1 \mid j}.$$

Then

$$\boxed{H_{N \mid n} = \Lambda_{N \mid n} - \Gamma_{N \mid n}.}$$

Equivalently,

$$H_{N \mid n} = \ln\left\lbrack \frac{\left| \lambda_{N} \right|/\left| \lambda_{n} \right|}{\prod_{j = n}^{N - 1}\rho_{j + 1 \mid j}} \right\rbrack.$$

| **Regime** | **Condition** | **Meaning** |
|:-----------------|:-----------------|:----------------------------------|
| Distinguishability-dominant | $H \rightarrow + \infty$ | Distinguishability grows relative to recurrence. |
| Recurrence-dominant | $H \rightarrow - \infty$ | Recurrence grows relative to distinguishability. |
| Jointly readable closure | $\lvert H\rvert < \infty$ | Both relations may remain jointly readable when both remain resolved. |

A mathematical limit alone is not a readability horizon. A horizon additionally requires loss of resolution of one count relation while the other remains readable.

### C.12 Recursive Limits

| **Symbol** | **Meaning** |
|:-----------------------|:----------------------------------------------|
| $B_{\alpha}$ | Smallest realized count boundary. |
| $B_{\omega}$ | Largest presently realized count boundary. |
| $\mathcal{O} _ {\omega}$ | Presently open macrostate path at $B_{\omega}.$ |
| $\mathcal{C} _ {\omega}$ | Completed terminal closure; presently not realized under the terminal postulate. |
| $\Delta A_{\omega,\mathcal{O}}$ | Unresolved directional asymmetry of the terminal open path. |

The lower realized limit is

$$B_{\alpha}.$$

No realized boundary

$$B_{\alpha - 1}$$

is required for primitive distinguishable recurrence.

The upper realized path is

$$\mathcal{O}_{\omega}:i_{\omega,0} \rightarrow \cdots \rightarrow i_{\omega,m},\quad\quad i_{\omega,m} \neq i_{\omega,0}.$$

Therefore,

$$\mathcal{O}_{\omega} \neq \mathcal{C}_{\omega}.$$

No completed terminal closure is presently available for recursive reclassification into a realized $B_{\omega + 1}$.

The unresolved terminal asymmetry is

$$\Delta A_{\omega,\mathcal{O}}.$$

It is not defined by

$$\Delta A_{\omega,\mathcal{O}} = \Delta P_{\omega} - \Delta R_{\omega}$$

because that construction would require a presently realized enclosing boundary $B_{\omega + 1}$.

### C.13 Type Summary

This table makes explicit **where each quantity is defined**.

| **Count relation** | **State-defined quantity** | **Transition-defined quantity** | **Closure / across-boundary quantity** |
|:----------------|:----------------|:----------------|:--------------------|
| Native multiplicity | $W_{n,i}, S_{n,i}$ | $\Delta S_{n,i \rightarrow k}$ | $\Delta S_{n,a,\mathcal{C}} = 0$ |
| Enclosing possibility | $P_{n,a,i}$ | $\Delta P_{n,a,i \rightarrow k}$ | $\Delta P_{n,a,\mathcal{C}}$ |
| State occurrence | $\nu_{n,i}, \tau_{n,i}$ | $\Delta\tau_{n,i \rightarrow k}$ | --- |
| Closure recurrence | --- | --- | $N_{\mathcal{D} _ {R}}\left( \mathcal{C} _ {n,a} \right), \rho_{n + 1 \mid n,a}$ |
| Occupancy | $c_{n,i}, G_{n,i}$ | $\Delta G_{n,i \rightarrow k}$ | --- |
| Distinguishability | --- | $\lambda_{n,i \rightarrow k}$ | $\lambda_{n + 1}$ when read enclosingly |
| Retention | --- | $\Delta R_{n,i \rightarrow k}$ | $\Delta R_{n,a,\mathcal{C}}$ |
| Asymmetry | --- | $\Delta A_{n,i \rightarrow k}$ | $\Delta A_{n,a,\mathcal{C}}$ |
| Complete leg realization | --- | --- | $\nu_{n,a,H}, \nu_{n,a,L}$ |
| Leg nonreciprocity | --- | --- | $\eta_{n,a,\mathcal{C}}, \Delta\tau_{n,a,\mathcal{C}}, L_{\tau,n,a,\mathcal{C}}$ |
| Background | $b_{n}, \Phi_{n}$ | $\Delta\Phi_{n + 1 \mid n,a:b}$ when read enclosingly | $\delta_{\mathcal{C}}\Phi_{n + 1}$ |

The most important distinctions are:

$$\Delta\tau_{n,i \rightarrow k} = \ln\left( \frac{\nu_{n,k}}{\nu_{n,i}} \right)$$

is a **state occurrence difference**;

$$L_{\tau,n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right)$$

is the **nonreciprocity of complete opposed-leg realizations**; and

$$\rho_{n + 1 \mid n,a} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)}$$

is the **across-boundary recurrence ratio**.

These three quantities are not interchangeable.

Likewise,

$$P_{n,a,i} = \text{state-defined enclosing extension coordinate},$$

whereas

$$\Delta P_{n,a,i \rightarrow k} = \text{transition-defined directional possibility}.$$

Finally, the principal recursive distinction remains

$$\chi_{n + 1}^{(r)} \Rightarrow \mathcal{C}_{n,a}$$

for causal realization, versus

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$$

for recursive reclassification.

The first specifies which subordinate realization belongs to the enclosing occurrence. The second specifies how that completed realization is counted when the boundary changes.

---
r2d_id: "canon-p1-references"
section_title: "Part I — References"
source_type: "canon"
authority: "canonical"
indexable: false
part: 1
canon_revision: "2026-09-25"
source_format: "authoritative_markdown"
unit: "section"
source_canon_snapshot: "2026-09-14"
machine_revision: "2026-09-25-authoritative-md-v1"
prose_source: "R2D Part I v14 freeze constraint decomposition.docx; checked against R2D 9-14-2026 Part I retrieval units"
equation_source: "R2D Part I v14 freeze constraint decomposition.docx (OMML)"
math_representation: "LaTeX"
pdf_page_start: 210
pdf_page_end: 211
semantic_amendment: "none"
review_status: "authoritative"
---

1.  Boltzmann, L. 1877. Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften. *Wien* 76.

2.  Zwanzig, R. 2001. Nonequilibrium Statistical Mechanics. Oxford University Press.

3.  Jaynes, E.T. 1957. Information Theory and Statistical Mechanics. *Phys. Rev.* 106.

4.  Gibbs, J. 1902. Elementary Principles in Statistical Mechanics Developed with Especial Reference to the Rational Foundation of Thermodynamics.

5.  Brown, H.R., W.C. Myrvold, and J. Uffink. 2009. Boltzmann's H-Theorem, Its Discontents, and the Birth of Statistical Mechanics. *Studies in History and Philosophy of Science Part B Studies in History and Philosophy of Modern Physics* 40:174--191, doi: 10.1016/j.shpsb.2009.03.003.

6.  Cooke, R. 1997. Actomyosin interaction in striated muscle. *Physiol. Rev.* 77:671--97.

7.  Hill, A.V. 1938. The heat of shortening and the dynamic constants of muscle. *Proceedings of the Royal Society of London. Series B* 126:136--195.

8.  Hill, A. 1964. The efficiency of mechanical power development during muscular shortening and its relation to load. *Proc. R. Soc. Lond. B Biol. Sci.* 159:319--324.

9.  Baker, J.E., L.E.W. LaConte, I. Brust-Mascher, and D.D. Thomas. 1999. Mechanochemical coupling in spin-labeled, active, isometric muscle. *Biophys. J.* 77:2657--64, doi: 10.1016/S0006-3495(99)77100-6.

10. Baker, J.E., I. Brust-Mascher, S. Ramachandran, L.E. LaConte, and D.D. Thomas. 1998. A large and distinct rotation of the myosin light chain domain occurs upon muscle contraction. *Proc. Natl. Acad. Sci. U. S. A.* 95:2944--9.

11. Baker, J.E., and D.D. Thomas. 2000. A thermodynamic muscle model and a chemical basis for A.V. Hill's muscle equation. *J Muscle Res Cell Motil.* 21:335--344.

12. Baker, J.E., and D.D. Thomas. 2000. Thermodynamics and kinetics of a molecular motor ensemble. *Biophys. J.* 79:1731--6, doi: 10.1016/S0006-3495(00)76425-3.

13. Baker, J.E. 2023. Cells Solved the Gibbs Paradox by Learning How to Contain Entropic Forces. *Sci Rep* 13:16604, doi: 10.1038/s41598-023-43532-w.

14. Baker, J.E. 2023. Within-Scale Irreversible Kinetics of Thermal Turbines. *BioRxiv*, doi: 10.1101/2023.09.20.558706.

15. Baker, J.E. 2024. Across Thermal Scales: Nested Entropic Wells, Scale Creation, and the Relativity of Irreversibility. *BioRxiv*, doi: 10.1101/2024.02.15.580422.

16. Ellsworth, J.A., and J.E. Baker. 2025. Scaling in Biological Systems: A Molecular-Ensemble Dichotomy. *bioRxiv* 2025.01.31.635926, doi: 10.1101/2025.01.31.635926.

17. Wilson, C. 1974. Newton and Some Philosophers on Kepler's "Laws." *J. Hist. Ideas* 35:231, doi: 10.2307/2708760.

18. Carnot, S. 2005. Reflections on the Motive Power of Fire. Dover: New York.

19. Clausius, R. 1865. The Mechanical Theory of Heat: with its Applications to the Steam Engine and to Physical Properties of Bodies. John van Voorst: London.

20. Huxley, A.F. 1957. Muscle structure and theories of contraction. *Prog. Biophys. Biophys. Chem.* 7:255--318.

21. Hill, T.L. 1974. Theoretical formalism for the sliding filament model of contraction of striated muscle. Part I. *Prog. Biophys. Mol. Biol.* 28:267--340.

22. Cercignani, C. 1998. Ludwig Boltzmann: The Man Who Trusted Atoms. Oxford University Press.

23. Kadanoff, L.P. 1966. Scaling laws for ising models near Tc. *Physics Physique Fizika* 2:263--272, doi: 10.1103/PhysicsPhysiqueFizika.2.263.

24. Wilson, K.G. 1971. Renormalization Group and Critical Phenomena. I. Renormalization Group and the Kadanoff Scaling Picture. *Phys. Rev. B* 4:3174--3183, doi: 10.1103/PhysRevB.4.3174.

25. Appelquist, T., and J. Carazzone. 1975. Infrared singularities and massive fields. *Physical Review D* 11:2856--2861, doi: 10.1103/PhysRevD.11.2856.

26. Anderson, P.W. 1972. More Is Different: Broken symmetry and the nature of the hierarchical structure of science. *Science (1979).* 177.

27. Laughlin, R.B., and D. Pines. 2000. The theory of everything. *Proc. Natl. Acad. Sci. U. S. A.* 97:28--31, doi: 10.1073/pnas.97.1.28.

28. Cao, T.Y., and S.S. Schweber. 1993. The conceptual foundations and the philosophical aspects of renormalization theory. *Synthese* 97:33--108, doi: 10.1007/BF01255832.

29. Baker, J.E. 2024. What is the Power Stroke Mechanism of Muscle Contraction? *ArXiv*, doi: https://doi.org/10.48550/arXiv.2410.07193.

30. Baker, J.E. 2023. The Problem with Inventing Molecular Mechanisms to Fit Thermodynamic Equations of Muscle. *Int. J. Mol. Sci.* 24, doi: https://doi.org/10.3390/ijms242015439.

---

[← Previous](part-i-05.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-ii-01.md)
