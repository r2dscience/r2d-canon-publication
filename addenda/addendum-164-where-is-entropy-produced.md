---
r2d_id: "addendum-164"
title: "Addendum 164 — Where Is Entropy Produced?"
subtitle: "Stochastic Thermodynamics, Recursive Closure, and Enclosing Background"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 164
text_status: "authoritative"
review_status: "author_approved"
publication_status: "approved_pending_deployment"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-09"
revision_date: "2026-12-09"
canon_revision: "2026-09-25"
approval_date: "2026-12-09"
promotion_basis: "explicit_author_authorization_2026-12-09"
---

# R²D Addendum 164 — Where Is Entropy Produced?

*Stochastic Thermodynamics, Recursive Closure, and Enclosing Background*

**Status:** Author-approved for canon publication — December 9, 2026  
**Canonical basis:** R²D Part I, §§3.3–3.10; Part II, Chapters 6–7, 11 and 16; Addenda 004–006, 100, 105, 107, 120, 122, 125, 158–162.  
**Scope:** Native multiplicity and stochastic entropy; entropy production along a trajectory; physical location of irreversible change; stationary closure and enclosing occurrence; actomyosin motility and chemical turnover; reference-renewal curvature; experimentally independent thermal, mechanical and chemical reads.

## Abstract

Stochastic thermodynamics extends thermodynamic entropy production to individual trajectories and relates it to forward–reverse probability asymmetry. While this is a mathematically meaningful measure of irreversibility, it raises a more fundamental question: where is the quantity called entropy production physically readable? An actin filament driven repeatedly around a circular motility surface returns to its original configuration. Its chemical reactions continue, its surroundings change, and completed revolutions may be retained as an enclosing count. A preparation of nonmotile actin fragments can sustain chemical turnover without realizing the same enclosing mechanical occurrences. Matched chemical turnover and complete thermodynamic accounting can therefore give identical total entropy production in systems whose enclosing occurrences differ.

R²D distinguishes native logarithmic multiplicity, realized occurrence, recurrence, retained constraint, and nondirectional background. A completed state can preserve its native entropy while irreversible realization is read as an increment in its enclosing background. Stochastic state entropy and native multiplicity entropy count different relationships. On a uniformly weighted finite domain they are complementary logarithmic coordinates, not competing evaluations of the same object. A finite two-channel stochastic construction establishes that the complete trajectory law of a stationary two-state occupancy read need not determine the entropy production of the chemical cycle. A second construction shows that even a chemically resolved cycle law does not determine an encompassing displacement without an additional mechanical correspondence.

The mathematical relation between stochastic entropy production and R²D background production is conditional on the comparison of the same complete realization under independently defined boundaries and calibrations. The finite-count irreversibility expression of Part I is further identified as discrete native entropic curvature. Reference renewal supplies an admissible geometry connecting curvature to background production; the author's 2022 chemical thermodynamic analysis of a force clamp provides an independently specified mechanical analogue. Neither curvature nor loss of subordinate identity alone requires irreversibility. A proposed experiment distinguishes reference-renewal-associated thermal production from the complete chemical background read using spectroscopy, phosphate production, calorimetry and mechanics. The addendum locates the physical referents of familiar thermodynamic measurements without positing an independently produced entropic substance.

## 164.1. The physical question

Consider an enzyme that completes a chemical reaction cycle. Its recognizable state returns. Suppose a large ensemble of these enzymes sustains a mechanical process while the ensemble's state distribution remains stationary. The surrounding chemical composition and thermal conditions can nevertheless change, and a larger mechanical distinction can be realized.

The question is not whether entropy production can be calculated. Conventional thermodynamics and stochastic thermodynamics provide thermodynamically consistent methods of calculation. The question is what physical relation the calculation describes, and which boundary owns its count.

Part I distinguishes the native multiplicity of possibilities, actual realized occurrences and realized occupancy. Its Second Law relates nonreciprocal occurrence realization to an enclosing background increment. Part II locates the familiar irreversible thermodynamic entropy-production read in that increment, while preserving the entropy coordinate of the native system as a state coordinate.

This addendum examines whether stochastic thermodynamics provides an independent physical object corresponding to the produced entropy, or instead provides a useful probability-based representation of relationships that R²D already distinguishes by their enclosing count domains.

The criticism concerns the reification of a mathematical quantity, not an accusation that stochastic thermodynamics explicitly postulates a material entropy substance. There is no need to deny the thermodynamic entropy of a reservoir or the empirical success of fluctuation theorems. The issue is whether the irreversible quantity requires an additional primitive entity beyond the physically identifiable changes and their count relationships.

## 164.2. Entropy of a native state and entropy of its observation

At a specified native boundary, let $X_i$ be the set of distinct compatible possibilities classified as macrostate $i$. The primitive native entropy is

$$
W_i=|X_i|,qquad S_i=\ln W_i.
\qquad\text{(164.1)}
$$

The entropy landscape is defined by the enclosing compatibility and native identification, not by the history of individual distinguishable objects. It is a dimensionless possible-count landscape. Its value may change as a different native state or a different boundary is selected; it is not a quantity carried through a trajectory.

A stochastic thermodynamic description of observed states with probabilities $p_i(t)$ assigns a dimensionless stochastic entropy

$$
s_i(t)=-\ln p_i(t).
\qquad\text{(164.2)}
$$

The observed state may also have intrinsic entropy accounting for internal degrees of freedom. Stochastic thermodynamics expressly distinguishes these contributions [1–3]. The difference between (164.1) and (164.2) is therefore not a claim that stochastic thermodynamics omits multiplicity.

For a finite domain with uniformly weighted native possibilities, let

$$
\Theta=\sum_i W_i,\qquad p_i=\frac{W_i}{\Theta}.
$$

Then

$$
\boxed{s_i=\ln\Theta-S_i.}
\qquad\text{(164.3)}
$$

For ten binary distinctions, $\Theta=2^{10}$. Some native classes have the following values:

| Occupancy | $W_i$ | Native entropy $S_i$ | Stochastic entropy $s_i$ |
|---|---:|---:|---:|
| 10:0 | 1 | 0 | 6.931 |
| 8:2 | 45 | 3.807 | 3.125 |
| 6:4 | 210 | 5.347 | 1.584 |
| 5:5 | 252 | 5.529 | 1.402 |

Native entropy counts compatible possibilities; stochastic entropy is the logarithmic improbability of the observed classification. Their sum is constant in this uniformly weighted example. Under more general weights, intrinsic entropy need not be simply the logarithm of an unweighted cardinality, and (164.3) need not hold.

In R²D, probability is a normalized read of a specified possible or sampled count domain. It does not supply the primitive compatibility or the causal priority of the enclosing relation (Addendum 107). The stochastic description is mathematically legitimate, but its probability coordinate must not be substituted for the native possible-count coordinate.

## 164.3. Where stochastic thermodynamics assigns entropy production

For a forward path $\gamma$ and its appropriate time-reversed counterpart $\widetilde{\gamma}$, stochastic thermodynamics defines the dimensionless total entropy-production functional, under the thermodynamic consistency conditions of the model, by

$$
\Sigma[\gamma]
=\frac{\Delta S_{\mathrm{tot}}[\gamma]}{k_B}
=\ln\frac{\mathbb P_F[\gamma]}
{\mathbb P_R[\widetilde{\gamma}]}.
\qquad\text{(164.4)}
$$

The reverse experiment, its preparation and the reversal of the relevant variables must be specified. For general continuous paths, this ratio is understood in terms of path measures or their densities [1–3].

With a simple thermal reservoir, and no additional intrinsic or chemical entropy terms, the corresponding thermodynamic accounting is

$$
\Delta S_{\mathrm{tot}}=\Delta S_{\mathrm{sys}}+\frac{Q_{\mathrm{bath}}}{T},
\qquad\text{(164.5)}
$$

where heat delivered to the bath is positive. In the case of enzyme chemistry, the intrinsic entropy and exchange with chemical reservoirs must also be accounted for [3]. These terms should not be counted twice by using a heat definition that already incorporates the same transfers.

The system coordinate is evaluated from its state and distribution. The medium or reservoir coordinate is evaluated from environmental changes. The total production is a process quantity. It is not an additional state variable carried by the molecule and is not stored in the brain of an observer who counts its trajectory.

The distinction can be made precise:

| Mathematical or physical read | Where it is specified or measured |
|---|---|
| Native state entropy | The compatible native state domain |
| Stochastic state entropy | The specified observable and its probability distribution |
| Local trajectory entropy-production contribution | A transition in a thermodynamically calibrated stochastic description |
| Thermal entropy exchange | Heat transfer at the selected thermal boundary |
| Chemical reservoir changes | Changes in chemical activities and retained material counts |
| Total process entropy production | A complete forward–reverse or thermodynamic accounting |

Thus, stochastic thermodynamics does have physical referents for the changes in its entropy balance. Its trajectory functional, however, is not an independently existing entity that can be found within a snapshot of a closed native state. R²D asks whether those referents already exhaust the relevant physical relationships.

## 164.4. Circular motility: closure without an accumulated native displacement

Consider a motility surface organized so that myosin supports the circulation of a single actin filament around a track of radius $r$. Suppose that its complete mechanically readable configuration returns after each revolution. Take one snapshot before movement and another following twenty-five completed revolutions.

The net displacement of the filament between these snapshots is zero. Its accumulated signed arc displacement, if each revolution is directed in the same orientation, is

$$
x=25(2\pi r).
\qquad\text{(164.6)}
$$

Where in the two configurations is the number twenty-five readable?

It is not a native state coordinate. A circular angular classification distinguishes position modulo $2\pi$. Its initial and final values may be identical. An unwrapped angular coordinate retains an additional winding count; introducing it changes the information retained by the comparison. A camera recording successive passages, an electronic counter or a mechanically coupled larger gear supplies such an enclosing record. Those records are not assumed to reside within the instantaneous filament configuration.

This is not a claim that the revolutions did not occur in the absence of observation. The encompassing compatibility defines the mechanical occurrence. An observing instrument may retain that occurrence as a distinction. The instrument does not create the underlying actin motion by counting it.

At steady state a completed chemically and mechanically readable return has

$$
\Delta S_{\mathrm{native}}=0.
$$

For the corresponding stochastic state in a stationary distribution, $\Delta s_{\mathrm{sys}}=0$ as well, including any unchanged intrinsic state entropy. The chemical reservoirs may have supplied ATP and received products, the environment may have received heat, and a separately specified mechanical receiver may have retained displacement or work. Those are different physical reads.

The accumulated stochastic trajectory entropy production can be positive even though the native state closes. But entropy production does not itself supply the winding count. In particular, the ratio in (164.4) cannot be evaluated merely from the two endpoint configurations. It needs a specified comparison of path measures, or independent thermodynamic accounting.

## 164.5. Actin fragments: chemical recurrence without encompassing transport

Now replace the long filament by fragments that are too short, under the specified surface conditions, to sustain continuous directed gliding, but retain the relevant actin–myosin chemistry.

This is an experimentally motivated comparison, not a claim that every short fragment is immotile or that every preparation preserves the same ATPase rate. A published surface-motility study distinguished arrested, intermittently motile and continuously motile length regimes under its particular conditions [4]. The comparison proposed here would independently verify chemical turnover and the absence of sustained transport in the selected fragments.

Suppose the intact filament and the nonmotile fragments realize the same net number $M$ of ATP hydrolyses at the same maintained chemical activities and temperature. Let $B_{\mathrm{ATP}}>0$ denote the available chemical free energy per net hydrolysis. Assume no net retained free-energy storage, no other net chemical reactions, and no productive mechanical output crossing the complete accounting boundary. Then the complete isothermal thermodynamic accounting yields

$$
\frac{S_{\mathrm{gen}}^{\mathrm{th}}}{k_B}
=\frac{M B_{\mathrm{ATP}}}{k_BT}
\qquad\text{(164.7)}
$$

in either preparation. If the activities change appreciably during an experiment, the chemical free-energy losses must instead be integrated over the reaction extent. Equality of the total calorimetric heat also requires corresponding enthalpy changes, no other uncompensated inputs or outputs, and complete energetic accounting. Heat and free energy are not interchangeable.

The distinction is nevertheless exact under these stated comparison conditions:

| Physical read | Intact circular filament | Nonmotile fragments |
|---|---|---|
| Native chemical return | Repeated | Repeated |
| Net chemical turnover | $M$ | $M$ |
| Total entropy-generation read | $M B_{\mathrm{ATP}}/T$ | $M B_{\mathrm{ATP}}/T$ |
| Net displacement at selected endpoints | Zero | Zero |
| Directed enclosing revolutions | 25 | 0 |

The two systems can differ profoundly in mechanical function without differing in total entropy generation. This is not an inconsistency of stochastic thermodynamics: total entropy production quantifies irreversibility in the relevant accounting, not the identity of productive or exported movement.

For R²D the result is particularly illuminating. It separates the recurrence-weighted constraint relation from the occurrence-nonreciprocity relation. Equal chemical background production does not determine which encompassing occurrence is realized. The mechanical distinction belongs to the enclosing compatible organization, not to the chemical count in isolation.

If a larger mechanical receiver retains work from the intact filament, it supplies an additional independently readable physical change. The free-energy accounting then includes that output, and the comparison of total production changes accordingly. One should not insert an accumulated conserved potential into a local chemical state that has returned, merely because a displacement has occurred in an external apparatus.

## 164.6. A constructive limitation of trajectory statistics

### 164.6.1. Identical observed trajectories with different chemical irreversibility

A stationary attachment–detachment ensemble has no net accumulation of attached motors. Its integrated difference between the counts of attachments and detachments equals the change in attached occupancy. This difference is bounded in a fixed finite ensemble even during sustained chemical turnover or shortening.

The following explicit stochastic construction demonstrates the associated identifiability problem. Let $D$ and $A$ be the two observed states, with two separately resolved transition channels, $H$ and $L$. Choose positive rates $a$ and $b$:

| Channel | $D\rightarrow A$ | $A\rightarrow D$ |
|---|---:|---:|
| $H$ | $a$ | $b$ |
| $L$ | $b$ | $a$ |
| Unresolved total | $a+b$ | $a+b$ |

The observed two-state process is a symmetric Markov process. Its stationary probabilities are $1/2$ and $1/2$. At fixed $a+b$, its entire stationary occupancy trajectory law is identical, including waiting times and all multi-time occupancy statistics. Its observed time-reversal asymmetry vanishes.

In the channel-resolved description, the oriented cycle current and affinity are

$$
J_{\mathrm{cyc}}=\frac{a-b}{2},
\qquad
\mathcal A=2\ln\frac{a}{b}.
$$

The dimensionless total entropy-production rate for the resolved network is

$$
\boxed{
\frac{\dot S_{\mathrm{tot}}}{k_B}
=(a-b)\ln\frac{a}{b}.
}
\qquad\text{(164.8)}
$$

This follows either by multiplying the cycle current and cycle affinity or by summing the two channel flux–affinity products. The rates are thermodynamically admissible when the independently specified affinity corresponds to their ratio. Different ratios $a/b$ may require different chemical reservoir driving; the construction does not claim that fixed chemical activities allow arbitrary changes of affinity.

For $a=b$ the resolved production vanishes. For $a\ne b$ it is positive. Neither difference is readable from the unresolved two-state trajectories when $a+b$ is held fixed.

**Result 1.** Even complete statistics of a stationary two-state occupancy trajectory do not in general determine the irreversibility of the chemically resolved recurrence.

This is a limitation of the observable, not a contradiction of the stochastic formulation. Stochastic thermodynamics is aware of the issue and develops methods for inferring irreversibility from partial trajectory information [5,6]. Some partial reads may retain directional waiting-time or other statistical signatures. The explicit construction above shows that no method based solely on the specified occupancy law can recover a distinction that this law does not possess.

### 164.6.2. Identical chemical cycle statistics with different mechanical occurrences

Even after chemical channels have been resolved, their recurrence statistics do not necessarily determine an encompassing displacement.

Take one thermodynamically consistent chemical reaction network with complete oriented cycle counts, each net chemical cycle consuming one ATP molecule. At zero imposed productive load, its chemical affinity is fixed by $B_{\mathrm{ATP}}/(k_BT)$.

Consider two enclosing mechanical representations of that same native chemical recurrence:

$$
\Delta x_{\mathrm{filament}}=d_{\mathrm{eff}}m,
\qquad
\Delta x_{\mathrm{fragment}}=0,
\qquad\text{(164.9)}
$$

where $m$ is the net signed completed cycle count and $d_{\mathrm{eff}}$ is an independently assigned encompassing displacement interval. In the first representation the displacement may be accumulated on an unwrapped circular track. In the second there is no corresponding sustained transport. Here the mechanical assignments are deliberately explicit: they are two different enclosing correspondences, not deductions from the native transition kernel.

For an explicit finite realization, let the chemical network be a reversible cycle graph on chemical states $\mathcal I$, with rates satisfying local detailed balance at the prescribed chemical affinity. Enlarge the state presentation to $\mathcal I\times\mathbb Z_L$, where the second label records one of $L$ equal positions on a circular track. On one selected chemical link, the forward transition increments the track label modulo $L$ and its reverse decrements it; on every other link, the track label is unchanged. Use the original chemical rates at each track position. The fragment comparison uses the same chemical transitions without the track-label change. The ring positions are assigned equal free energy and no imposed productive load, so the local detailed balance ratios are unchanged. With stationary chemical distribution $p_i$ and uniform track weights, the enlarged stationary distribution is $p_i/L$. In each channel the forward and reverse fluxes acquire the same factor $1/L$, so their ratio is unchanged and summing over $L$ track positions gives the original total entropy-production rate. The projected chemical path law is exactly the original law. The track transitions retain a directed winding read that is absent from the fragment comparison.

These two zero-productive-load descriptions therefore have the same complete chemical path measure, the same ATP turnover and the same total entropy-production read, while their encompassing mechanical correspondence differs. They are finite consistency constructions, not physical models specifying the kinetics of actual filament gliding. Under nonzero imposed load, the mechanical work exchanged with the receiver must be included in the independently specified affinity, and identical chemical kinetics cannot simply be assumed.

**Result 2.** Chemical trajectory statistics, even when mutually equivalent at the complete specified chemical comparison, cannot by themselves determine an encompassing mechanical read. A displacement correspondence is necessary.

Equality of net chemical turnover in an experiment is not proof of equality of complete chemical trajectory measures. The construction establishes mathematical underdetermination; it is not an assertion that actual intact filaments and fragments have identical kinetics.

In R²D the extra correspondence is a native comparison owned by the encompassing boundary. In stochastic thermodynamics it may be represented through an expanded set of observable coordinates, marked transitions or mechanical couplings. The mathematical representation is permissible. It does not establish that the enlarged record was a hidden property of the original chemical state.

## 164.7. Probability asymmetry and the background coordinate

Part I, §3.10, defines the occurrence-count efficiency of a specified representative closure from opposed complete-leg counts:

$$
\eta_{\mathcal C}=\frac{\nu_L}{\nu_H},\qquad
0<\eta_{\mathcal C}\leq 1.
$$

Its Second Law postulates

$$
\boxed{
\delta_{\mathcal C}\Phi
=\ln\frac{\nu_H}{\nu_L}
=-\ln\eta_{\mathcal C}.
}
\qquad\text{(164.10)}
$$

Here $\Phi=\ln b$ is the enclosing logarithmic background count. The two counts are occurrences of complete oriented realization classes in a specified realization domain. They are not sums of state occupancies, raw possible-count cardinalities or necessarily the counts of one-to-one paired attachment and detachment steps. Background is nondirectional relative to the boundary at which it is background; it may distinguish a relation when compared from another boundary.

The logarithmic ratio in (164.10) resembles (164.4). To relate them, the two path ensembles must implement the same comparison. For example, if independently normalized occurrence counts estimate forward and conjugate reverse class probabilities with a common exposure normalization, a class ratio may satisfy

$$
\ln\frac{\nu_H}{\nu_L}
\quad\longleftrightarrow\quad
\ln\frac{P_F(H)}{P_R(\widetilde H)}.
\qquad\text{(164.11)}
$$

This is a conditional read, not an identity of the framework definitions. The opposed R²D legs need not be exact time inverses. A stochastic trajectory contribution is signed and may be negative on particular fluctuations; the R²D representative closure comparison is oriented so that the loss is nonnegative. A probability ratio for a whole class also need not reproduce the individual ratios within that class. These differences prohibit identifying the two expressions merely because their logarithms have a similar form.

The limitation of a native observation can be stated independently of kinetics. Let $P$ and $Q$ be forward and time-reverse comparison measures on a common finite path domain. Let $y=q(\gamma)$ be a coarser retained record, and let $P_y$ and $Q_y$ be the corresponding marginal measures. For common support, the relative-entropy chain rule gives

$$
D(P\Vert Q)
=D(P_y\Vert Q_y)
+\sum_y P_y(y)D(P(\cdot\mid y)\Vert Q(\cdot\mid y)).
\qquad\text{(164.12)}
$$

This is obtained by factoring each joint probability into its marginal probability and conditional probability on the read fiber. Both terms on the right are nonnegative. Coarse observation therefore gives at most the full relative-entropy read. It preserves it exactly when the forward and reverse conditional measures agree on the retained fibers (up to zero-weight classes).

The theorem describes a loss of statistical readability under a declared projection. It does not assert that the missing read is a physically existing entropy substance or that removing an observational record produces physical heat. Nor does it prove that arbitrary changes of boundary obey the same projection: R²D requires an independently specified native identification and complete enclosing compatibility (Addenda 120 and 122).

Part II's thermodynamic calibration gives

$$
S_{\mathrm{gen},\mathcal C}^{\mathrm{th}}=k_B\delta_{\mathcal C}\Phi.
\qquad\text{(164.13)}
$$

When (164.11) has been independently established for the same complete physical comparison, the stochastic and R²D irreversibility coordinates can have the same value. This equality would establish a mapping between count reads, not a common primitive ontology.

## 164.8. Mechanical retention, chemical maintenance and shortening heat

At active isometric stall, the selected productive binding–retention relationship satisfies

$$
P_M=R_M,\qquad A_M=0,
\qquad F_0d_M=B_M.
\qquad\text{(164.14)}
$$

Here $B_M$ is the favorable actin–myosin binding free-energy read and $d_M$ its conjugate mechanical interval under the selected ensemble normalization (Addendum 158). The ATP-supported asymmetric chemical background sustains native recurrence. Its free energy is not substituted for the binding free energy that calibrates the stall relation.

Force and chemical turnover remain readable at stall. Zero net shortening does not eliminate reversible force fluctuations or irreversible chemical background production. In a complete steady isothermal accounting with ATP as the only chemical free-energy input and with no change in storage, the total production at stall and during loaded shortening is

$$
\begin{aligned}
\dot S_{\mathrm{gen},0}^{\mathrm{th}}
&=J_0 B_{\mathrm{ATP}}/T,\\
\dot S_{\mathrm{gen},V}^{\mathrm{th}}
&=(J_V B_{\mathrm{ATP}}-FV)/T.
\end{aligned}
\qquad\text{(164.15)}
$$

Other chemical reservoirs, work ports and storage must be included if present. These are total free-energy dissipation reads, not a direct identification of all calorimetric heat with entropy generated.

Muscle energetics distinguishes heat associated with force maintenance from shortening-associated heat [7]. The latter admits Hill's physical read in its constant-coefficient representation,

$$
\dot Q_H=a_H V.
\qquad\text{(164.16)}
$$

It vanishes at mechanical stall while maintenance heat can persist. An experimentally meaningful shortening-associated contribution requires a matched comparison accounting for changes in force, chemical turnover, activation and internal work. At equal ATP consumption without output, a possible change of dissipation partition cannot be added as an extra total energetic loss.

The construction in §164.6 establishes that native chemical trajectory statistics do not determine (164.16) without a specified encompassing mechanical correspondence. A stochastic thermodynamic model with independently calibrated mechanical coupling, force, trajectory and bath relations can represent such heat; the framework does not prohibit this. The issue is the independent determination of that coupling and the attribution of the dissipative contribution.

The reported maximum of a trajectory-inferred dissipation read in a stable, noncontractile actomyosin network [8] is especially informative in this respect. That work concerns resolved actin bending modes in a driven material, not an independent measure of all chemical entropy production in isometric muscle. It illustrates the importance of distinguishing the absence of net directed deformation from the absence of irreversible realization.

## 164.9. Reference renewal: a physical location for a finite-count contribution

### 164.9.1. The force-clamp construction

The author's pre-R²D analysis of motor enzymes distinguished a reversible binding-coupled elastic displacement $d$ from a macroscopically realized displacement $x$ [9]. These may be numerically equal in a force-clamp experiment yet have different physical meanings.

Figure 3B of that paper (p. 1189) identifies an enclosing feedback controller that renews the elastic reference after each working step. Let $z$ denote the spring displacement before a step and let $U(z)=\tfrac12\kappa_{\mathrm{trap}}z^2$, with $F=\kappa_{\mathrm{trap}}z$. The forward working step changes the elastic energy by

$$
w_+=U(z+d)-U(z)=Fd+\tfrac12\kappa_{\mathrm{trap}}d^2.
$$

If the spring were not reset, its exact mechanical reversal would recover that increment. Instead, the feedback apparatus renews the force reference before the opposed chemical step. Its signed elastic-energy change is then

$$
w_-=U(z-d)-U(z)=-Fd+\tfrac12\kappa_{\mathrm{trap}}d^2.
$$

Consequently,

$$
\boxed{
w_++w_-=U(z+d)+U(z-d)-2U(z)
=\kappa_{\mathrm{trap}}d^2.
}
\qquad\text{(164.17)}
$$

The motor and reference force can return while the apparatus has received a net energetic contribution. The derivation identifies **where** the contribution is read: the enclosing apparatus that restores the reference. If it is fully irreversibly thermalized in that apparatus at temperature $T$, its generated-entropy read is $\kappa_{\mathrm{trap}}d^2/T$. If instead it is stored or recoverable elsewhere, that additional relationship must be included. The energy transfer alone does not prove irreversible thermalization.

The earlier paper's critique of conserved $\text{chemical-}Fx$ potentials is relevant to the location of the accumulated read. A genuine retained mechanical potential must have a physically identifiable receiver; cumulative work need not be a potential within the returning enzyme. This addendum does not equate all stochastic thermodynamics with the particular $\text{chemical-}Fx$ model. A thermodynamically complete stochastic model can include the feedback controller, elastic variable and dissipative receiver explicitly.

### 164.9.2. The finite-count entropic analogue

Part I, §3.6.8, gives a finite-count realization postulate for a selected opposed-branch comparison:

$$
\eta=\frac{N_1N_2}{(N_1+1)(N_2+1)}.
$$

For a binary native domain with $N_1=N-n$, $N_2=n$, and $0<n<N$,

$$
W(n)=\binom{N}{n}.
$$

The ratio is exactly

$$
\eta=\frac{W(n+1)W(n-1)}{W(n)^2},
$$

so that

$$
\boxed{
\kappa_S(n)=-\ln\eta
=2S(n)-S(n+1)-S(n-1).
}
\qquad\text{(164.18)}
$$

Thus the finite-count expression is the negative discrete curvature of a native log-multiplicity landscape. The identity is a combinatorial result. Applying it to realized opposed-leg occurrence efficiency is the additional finite-count postulate, not a deduction from curvature alone.

An equilibrium binary birth–death process with symmetric individual switching rates has adjacent aggregate rate ratios equal to the native multiplicity ratios; it has positive $\kappa_S$ while its entropy production is zero. The actual inverse of each transition supplies the reciprocal ratio. Multiplying two outward neighbor ratios is not evaluating the forward–reverse probability ratio of a complete cycle.

Nor is loss of individual switch identity sufficient. In the ideal exchangeable binary domain, the full possible-return counts for detachment–reattachment and attachment–detachment from occupancy $n$ are respectively

$$
W(n)n(N-n+1),\qquad W(n)(N-n)(n+1).
$$

At equal fractional occupancy they are identical even though $\kappa_S>0$. This counterexample concerns possible native return measures, not a claim that a chemical ATPase cycle has zero total entropy production. It shows that the independent enclosing comparison must select the reference-renewal architecture rather than a merely exchangeable return.

### 164.9.3. A sufficient reference-renewal comparison

Consider an owner that identifies the two paired-reference classes with $X_n\times X_n$ and $X_{n+1}\times X_{n-1}$, supplies equal compatible extension support per pair, and preserves their relative measure in completed occurrence realization. It then realizes (164.18) as the logarithmic opposed-class deficit. These are explicit joint compatibility and realization conditions (Addenda 120, 122 and 125); they are not implied by native identity replacement.

In the binary binding comparison of Addendum 161, the dimensionless conjugate bias can be written as

$$
a=\frac{B^\circ-Fd/N}{k_BT},
$$

where the normalization is that of the independently identified native ensemble. Adjacent equal-support conditions of the ideal comparison $G(n;a)=S(n)+na$ are

$$
a_{n-1}=S(n-1)-S(n),
\qquad a_n=S(n)-S(n+1).
$$

Their difference equals $\kappa_S$. A complete comparison with detachment $n\to n-1$ at $a_{n-1}$, renewal to $a_n$, reattachment $n-1\to n$ at $a_n$ and restoration of the first reference encloses the dimensionless area

$$
-\oint n\ da=a_n-a_{n-1}=\kappa_S.
\qquad\text{(164.19)}
$$

The integration is over the declared reference-renewal rectangle; the native state and bias both return. Under the conjugate-energy calibration the area reads as $k_BT\kappa_S$. If the selected contribution is entirely irreversibly thermalized at the corresponding temperature, without an unaccounted retained or recovered contribution, the Part II mapping reads it as

$$
\delta\Phi_{\mathrm{renewal}}=\kappa_S.
\qquad\text{(164.20)}
$$

This is the entropic counterpart of (164.17). It supplies a sufficient candidate architecture that locates a curvature-defined contribution at an enclosing background receiver. It does not establish that ATP in actual muscle supplies these two references, that phosphate production counts this particular enclosing renewal, or that all chemical free-energy loss equals this curvature. Asymmetry, native replacement and irreversibility remain distinct.

## 164.10. Independent measurements before probability reconstruction

The proposed comparison exploits thermodynamics as the jointly readable regime. Muscle and motility systems permit independent measurements of the local binding relationship, chemical turnover, thermal exchange and encompassing mechanical occurrence. The experimental design should identify these quantities before fitting a stochastic trajectory model or assigning a numerical curvature contribution.

| Measurement | Physical read | Required comparison condition |
|---|---|---|
| State-resolved EPR spectroscopy | Native binding-state occupancy and independently calibrated binding response | A mean fraction alone does not identify native multiplicity or curvature; the occupancy comparison or conjugate response must be resolved |
| Phosphate production | Net chemical reaction occurrences | Chemical stoichiometry and the relation to the selected reference-renewal count must be verified separately |
| Calibrated thermopile | Heat exchange and its time course | Thermal coupling, heat capacities, relaxation and background/control contributions must be accounted for; a temperature rise alone is not total entropy production |
| Force and displacement | Retention and encompassing mechanical realization | The mechanical comparison interval and the external receiver must be specified |
| Time-resolved track crossings | Directed filament winding or cumulative displacement | Define the enclosing count independently of the chemical activity |
| Chemical activities | Free-energy difference of the sustaining background | Include the actual net chemical reaction extent, reservoir changes and output or storage |

The author's phosphate–force–occupancy experiments [12] illustrate why the native binding comparison should be measured independently: the resolved myosin-state fractions were approximately preserved while phosphate and force changed. This result does not by itself establish preservation of the full native fluctuation or completion measure. The force–ATP saturation measurements of Cooke and Bialek [13] likewise motivate comparison at different sustaining ATP activities without assuming a universal saturation concentration.

The thermopile supplies a physical location at which thermal energy is read. The chemical assay supplies a location at which material counts are retained. The displacement record supplies a location at which enclosing occurrences are distinguished. None requires the existence of a separately detectable entropic substance.

Stochastic thermodynamics can likewise use these observations in its thermodynamic accounting. Its distinct trajectory-statistical estimates require resolved forward–reverse comparisons, rate measurements or justified fluctuation–response relations. For example, dissipation has been inferred from measured rotational fluctuations and responses of a molecular-motor probe [10]. Such inference can be compared with independent energetics; it must not be presumed to enumerate all inaccessible chemical and mechanical contributions.

Under the specific reference-renewal correspondence of §164.9 and a common recurrence clock, the proposed quantitative read is

$$
\boxed{
\dot Q_{\mathrm{renewal}}
=k_BT\ r_{\mathrm{renewal}}\kappa_S.
}
\qquad\text{(164.21)}
$$

Here $r_{\mathrm{renewal}}$ is an independently identified completed reference-renewal rate, and $\dot Q_{\mathrm{renewal}}$ is the corresponding isolated irreversible thermal contribution. This is not a prediction that all ATPase-associated heat equals curvature times ATPase rate. Measuring the total heat and dividing by it to choose the recurrence normalization would make the comparison circular.

For the broad factorized binary comparison with fractional occupancy $q=n/N$,

$$
\kappa_S
=\ln\left(1+\frac{1}{Nq}\right)
+\ln\left(1+\frac{1}{N(1-q)}\right)
\simeq\frac{1}{Nq(1-q)}.
\qquad\text{(164.22)}
$$

When the independent matched occupancy variance has the binomial read $\mathrm{Var}(n)=Nq(1-q)$, the curvature is approximately its reciprocal. This provides a candidate link to Addendum 161's response and fluctuation measurements without fitting a friction law. It is not a general fluctuation theorem for active muscle.

In particular, a change of sustained chemical activity above the ATP saturation regime could leave the native force, occupancy curvature and turnover rate approximately unchanged while changing the chemical driving free energy. At fixed other relevant activities and temperature, a ratio $f$ of free ATP activity changes the free energy available per hydrolysis by $k_BT\ln f$. With matched turnover and no additional output or storage, the difference in the complete background-generation rate read is then $J_{\mathrm{ATP}}\ln f$. Persistence of the native curvature at the same time would distinguish the proposed renewal contribution from the total chemical background. Saturation of force or turnover alone does not establish persistence of the complete native comparison measure.

The intact-filament/fragment experiment makes the same distinction from the mechanical side. If matched chemical and thermal accounting gives the same total production but different winding counts, it establishes the independence of the corresponding reads. If the selected renewal contribution tracks the independently measured curvature, that would support the proposed specific realization architecture. If it does not, the mapping or finite-count realization postulate for that declared class is challenged. Neither outcome can by itself disprove stochastic thermodynamics as a general thermodynamically consistent mathematical representation.

## 164.11. Results and status

**Established mathematical results within the stated domains:**

1. Native multiplicity entropy and observed stochastic entropy are complementary coordinates of a uniformly weighted finite partition, not identical count objects.
2. A stationary native two-state trajectory can have zero observed time-reversal asymmetry while chemically resolved cycles have positive entropy production. Complete statistics of that native observation are insufficient to determine the resolved production.
3. Identical chemical cycle statistics do not uniquely determine an encompassing displacement in the absence of an independently specified mechanical correspondence.
4. Under matched complete energetic and reservoir accounting, total entropy-production reads can coincide for a nonmotile chemical system and one realizing directed enclosing movement.
5. The finite-count expression in Part I is exactly discrete native entropy curvature. The force-clamp analysis supplies an analogous elastic finite difference with an independently specified receiving apparatus.

**Proposed physical mapping:** an ATP-supported reference-renewal architecture in which the complete opposed comparison preserves the native paired measure, and its curvature-defined contribution is realized as nondirectional background. The isolation of that contribution, the chemical recurrence correspondence, and the appropriate native occupancy and mechanical calibration remain empirical conditions. A heat measurement alone does not establish them.

**Interpretive conclusion:** stochastic thermodynamics identifies a meaningful path-statistical and thermodynamic measure of irreversibility. It does not require a literal material entropy substance. R²D nevertheless proposes a different and economical ontology: the native entropy describes the possibilities of the selected boundary; the enclosing occurrence and its retained record are distinct; and the nonreciprocal realization has a complementary enclosing background read. Conventional entropy generation can be retained as the dimensional physical representation of the latter, without elevating it into an additional primitive entity.

> **Entropy describes possibilities defined by a boundary. Closure returns the native state. Occurrence is readable at its encompassing boundary. What irreversible realization produces is background.**

## References

1. U. Seifert, "Entropy Production along a Stochastic Trajectory and an Integral Fluctuation Theorem," *Physical Review Letters* **95**, 040602 (2005). https://doi.org/10.1103/PhysRevLett.95.040602
2. U. Seifert, "Stochastic thermodynamics, fluctuation theorems and molecular machines," *Reports on Progress in Physics* **75**, 126001 (2012). https://doi.org/10.1088/0034-4885/75/12/126001
3. U. Seifert, "Stochastic thermodynamics of single enzymes and molecular motors," *European Physical Journal E* **34**, 26 (2011). https://doi.org/10.1140/epje/i2011-11026-7
4. L. Hilbert, S. Cumarasamy, N. B. Zitouni, M. C. Mackey and A.-M. Lauzon, "The Kinetics of Mechanically Coupled Myosins Exhibit Group Size-Dependent Regimes," *Biophysical Journal* **105**, 1466–1474 (2013). https://doi.org/10.1016/j.bpj.2013.07.054
5. I. A. Martínez, G. Bisker, J. M. Horowitz and J. M. R. Parrondo, "Inferring broken detailed balance in the absence of observable currents," *Nature Communications* (2019). https://doi.org/10.1038/s41467-019-11051-w
6. J. Degünther, J. van der Meer and U. Seifert, "Fluctuating entropy production on the coarse-grained level: Inference and localization of irreversibility," *Physical Review Research* **6**, 023175 (2024). https://doi.org/10.1103/PhysRevResearch.6.023175
7. E. Homsher, W. F. Mommaerts and N. V. Ricchiuti, "Energetics of shortening muscles in twitches and tetanic contractions. II. Force-determined shortening heat," *Journal of General Physiology* **62**, 677–692 (1973). https://doi.org/10.1085/jgp.62.6.677
8. D. S. Seara et al., "Entropy production rate is maximized in non-contractile actomyosin," *Nature Communications* **9**, 4948 (2018). https://doi.org/10.1038/s41467-018-07413-5
9. J. E. Baker, "A chemical thermodynamic model of motor enzymes unifies chemical-Fx and powerstroke models," *Biophysical Journal* **121**, 1184–1193 (2022), especially Fig. 3B and Eq. 3. https://doi.org/10.1016/j.bpj.2022.02.034
10. S. Toyabe et al., "Nonequilibrium Energetics of a Single F1-ATPase Molecule," *Physical Review Letters* **104**, 198103 (2010). https://doi.org/10.1103/PhysRevLett.104.198103
11. R²D Canon, Parts I–II; Addenda 004–006, 100, 105, 107, 120, 122, 125, 158–162. https://r2dscience.github.io/r2d-canon-publication/

12. J. E. Baker, L. E. W. LaConte, I. Brust-Mascher and D. D. Thomas, "Mechanochemical coupling in spin-labeled, active, isometric muscle," *Biophysical Journal* **77**, 2657–2664 (1999). https://doi.org/10.1016/S0006-3495(99)77100-6
13. R. Cooke and W. Bialek, "Contraction of glycerinated muscle fibers as a function of the ATP concentration," *Biophysical Journal* **28**, 241–258 (1979). https://doi.org/10.1016/S0006-3495(79)85174-7
