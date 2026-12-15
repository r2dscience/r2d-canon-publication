# R²D Canon · Part II · Chapters 4–6

[← Previous](part-ii-01.md) · [Contents](README.md#part-ii) · [Full source](../canon/part-ii.md) · [Next →](part-ii-03.md)

## Chapter 4 — Multiplicity Before Probability

### 4.1 Probability Enters After the Thermodynamic Relation Is Already Defined

The first three chapters have reached the thermodynamic occupancy relation without introducing probability. At boundary $B_{n}$, native multiplicity is

$$W_{n,i},$$

with logarithmic coordinate

$$S_{n,i} = \ln W_{n,i}.$$

Enclosing compatibility supplies

and the retaining/output component of constraint supplies retention

$$\Delta R_{n,i \rightarrow k} = C_{n + 1}^{out}\lambda_{n,i \rightarrow k}.$$

Part I then gives

$$\Delta G_{n,i \rightarrow k}^{occ} = \Delta\tau_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} - \Delta R_{n,i \rightarrow k}.$$

Under proportional occurrence realization,

$$\Delta\tau_{n,i \rightarrow k} \approx \Delta S_{n,i \rightarrow k},$$

so

$$\Delta G_{n,i \rightarrow k}^{occ} \approx \Delta S_{n,i \rightarrow k} + \Delta P_{n,i \rightarrow k} - \Delta R_{n,i \rightarrow k}$$

Thus

$$\frac{c_{n,k}}{c_{n,i}} \approx \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}}e^{- \Delta R_{n,i \rightarrow k}}.$$

No probability appears anywhere in this construction. Native possible structure has already been defined. Directional support has already been defined. Constraint has already been defined. And relative occupancy has already been defined.

Probability enters only after one of these count structures is normalized. That is precisely the logical position assigned to probability in Part I: probability is a normalized reading of possible or realized count, not the source of that count.

### 4.2 There Is More Than One Count That Can Be Normalized

This distinction is important because R²D contains several different count types. Native multiplicity is

$$W_{n,i}.$$

Occurrence count is

$$\nu_{n,i}.$$

Occupancy is

$$c_{n,i}.$$

They are not interchangeable.

Completed closure recurrence is a fourth realized count. Write N_Cₙ for the number of completed local closures in a specified recurrence-comparison domain. It should not be collapsed with state occurrence νₙ,ᵢ or occupancy cₙ,ᵢ.

$$N_{C,n} \neq \nu_{n,i} \neq c_{n,i}$$

Normalizing native multiplicity gives a possible-count fraction,

$$p_{n,i}^{(W)} = \frac{W_{n,i}}{\sum_{j}W_{n,j}}.$$

Normalizing occurrence gives an occurrence-frequency fraction,

$$p_{n,i}^{(\nu)} = \frac{\nu_{n,i}}{\sum_{j}\nu_{n,j}}.$$

Normalizing occupancy gives a realized occupancy fraction,

$$p_{n,i}^{(c)} = \frac{c_{n,i}}{\sum_{j}c_{n,j}}.$$

These quantities need not be equal. In particular,

$$W_{n,i} \neq c_{n,i}$$

in general.

Part I explicitly distinguishes possible count from realized occupancy and warns against describing occupancy as "realized multiplicity." Probability therefore cannot be introduced before specifying **what is being normalized**. That gives a useful hierarchy:

$$\text{count~type} \longrightarrow \text{normalization} \longrightarrow \text{probability~read}$$

Probability does not define the count domain. The boundary does.

### 4.3 Normalization Cannot Create Direction

Let $q_{i} > 0$ be any count structure and define

$$p_{i} = \frac{q_{i}}{Z},$$

where

$$Z = \sum_{j}q_{j}.$$

For two alternatives $i$ and $k$,

$$\frac{p_{k}}{p_{i}} = \frac{q_{k}/Z}{q_{i}/Z}.$$

Therefore,

$$\frac{p_{k}}{p_{i}} = \frac{q_{k}}{q_{i}}.$$

Taking logarithms,

$$\ln\frac{p_{k}}{p_{i}} = \ln\frac{q_{k}}{q_{i}}.$$

The normalization constant has disappeared. Consequently,

$$\begin{gathered}
{q_{k} > q_{i}\quad  \Longleftrightarrow \quad p_{k} > p_{i},}\\
{q_{k} = q_{i}\quad  \Longleftrightarrow \quad p_{k} = p_{i},}
\end{gathered}$$

and

$$q_{k} < q_{i}\quad  \Longleftrightarrow \quad p_{k} < p_{i}.$$

This result is elementary, but its causal consequence is important. **Normalization preserves directional ordering. It cannot generate it.**

If one state is favored over another after normalization, that ordering was already present in the underlying counts. Thus, **probability reads direction. It does not create direction**. This is the mathematical reason probability occupies a downstream position in R²D.

### 4.4 The Gibbs Probability Ratio Is Already an Enclosing Count Ratio

Chapter 1 established

$$\frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} = \frac{K_{eq}}{Q}$$

and

$$\ln\left( \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} \right) = - \frac{\Delta G_{sys}^{th}}{k_{B}T}.$$

Therefore,

$$\frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}} = \exp\left( - \frac{\Delta G_{sys}^{th}}{k_{B}T} \right).$$

This exponential relation exists before probability. It is a relation between compatible enclosing multiplicities. If the corresponding compatible counts are subsequently normalized,

$$p_{i} = \frac{\Theta_{n + 1 \mid n,i}}{\sum_{j}\Theta_{n + 1 \mid n,j}},$$

then

$$\frac{p_{k}}{p_{i}} = \frac{\Theta_{n + 1 \mid n,k}}{\Theta_{n + 1 \mid n,i}}.$$

Hence,

$$\frac{p_{k}}{p_{i}} = \exp\left( - \frac{\Delta G_{sys}^{th}}{k_{B}T} \right).$$

The familiar thermodynamic probability ratio has therefore acquired no new directional content through normalization. Its direction was already present in

$$\frac{\Theta_{k}}{\Theta_{i}}.$$

Probability has converted a count relation into a fractional representation.

### 4.5 The Partition Function Is a Normalization Count

If the thermodynamic relation is globally state-representable, choose a reference so that

$$\Theta_{i} \propto \exp\left( - \frac{G_{i}^{th}}{k_{B}T} \right).$$

Normalization gives

$$p_{i} = \frac{\exp\left( - G_{i}^{th}/k_{B}T \right)}{{\sum_{j}\exp}\left( - G_{j}^{th}/k_{B}T \right)}.$$

Define

$$Z_{G} = {\sum_{j}\exp}\left( - \frac{G_{j}^{th}}{k_{B}T} \right).$$

Then

$$p_{i} = \frac{e^{- G_{i}^{th}/k_{B}T}}{Z_{G}}.$$

Within the $\text{fixed-}T,p$ thermodynamic realization developed here, $Z_{G}$ is therefore the normalization associated with the already-existing compatible count structure. Its role is not to create the relative state weighting. That weighting is already determined by

$$\Theta_{i}.$$

The normalization merely ensures

$$\sum_{i}p_{i} = 1.$$

Thus, $Z$ is the normalization of possible count not the primitive source of the possible-count relation. This same reasoning can later be applied to other thermodynamic boundary conditions whose familiar energetic coordinates differ from Gibbs free energy. The present derivation should remain limited to the $\text{fixed-}T,p$ bridge already established in Chapters 1--3.

### 4.6 Probability of Occupancy Comes Later Still

The previous section normalized possible enclosing count. But experiments frequently report realized populations or occupancies. Part I distinguishes these. Under proportional realization with no retention,

$$\frac{c_{k}}{c_{i}} \approx \frac{\Theta_{k}}{\Theta_{i}}.$$

Therefore, after normalizing realized occupancy,

$$p_{i}^{(c)} = \frac{c_{i}}{\sum_{j}c_{j}},$$

we obtain

$$\frac{p_{k}^{(c)}}{p_{i}^{(c)}} = \frac{c_{k}}{c_{i}} \approx \frac{\Theta_{k}}{\Theta_{i}}.$$

Thus, in this limit,

$$\frac{p_{k}^{(c)}}{p_{i}^{(c)}} \approx \exp\left( - \frac{\Delta G_{sys}^{th}}{k_{B}T} \right).$$

But the logical sequence matters:

$$\Theta \rightarrow c \rightarrow p^{(c)}.$$

The probability distribution is not what pulls occupancy. Compatible enclosing multiplicity does. Probability is the normalized reading of the resulting occupancy structure.

### 4.7 Constraint Separates Possible Weighting from Realized Probability

When retention is present,

$$\frac{c_{k}}{c_{i}} \approx \frac{\Theta_{k}}{\Theta_{i}}e^{- \Delta R_{i \rightarrow k}}.$$

Therefore,

$$\frac{p_{k}^{(c)}}{p_{i}^{(c)}} \approx \frac{\Theta_{k}}{\Theta_{i}}e^{- \Delta R_{i \rightarrow k}}.$$

Using the thermodynamic dimensionalization

$$\Delta W^{ret} = k_{B}T\Delta R,$$

this becomes

$$\frac{p_{k}^{(c)}}{p_{i}^{(c)}} \approx \exp\left\lbrack - \frac{\Delta G_{sys}^{th} + \Delta W^{ret}}{k_{B}T} \right\rbrack.$$

This shows clearly why native multiplicity, thermodynamic possibility, realized occupancy, and probability should not be collapsed. The compatible enclosing count relation supplies pre-constraint direction.

Constraint modifies the occupancy relation. Probability normalizes the realized occupancy after that relation has already been established. The sequence is

$$\text{possible~count} \rightarrow \text{direction} \rightarrow \text{constraint} \rightarrow \text{occupancy} \rightarrow \text{probability}$$

### 4.8 The Boltzmann Factor Does Not Begin as a Probability

The familiar exponential

$$e^{- \Delta G/k_{B}T}$$

is often encountered as a probability or population factor. Within the present construction its origin is earlier. Chapter 1 established

$$\ln\left( \frac{\Theta_{k}}{\Theta_{i}} \right) = - \frac{\Delta G_{sys}^{th}}{k_{B}T}.$$

Exponentiation gives

$$\frac{\Theta_{k}}{\Theta_{i}} = e^{- \Delta G_{sys}^{th}/k_{B}T}.$$

The exponential therefore first restores a multiplicative count ratio from its logarithmic coordinate. This follows directly from the primitive mathematical structure emphasized in Part I: compatible multiplicities multiply, their logarithms add, and exponentiation returns from the additive coordinate to the underlying multiplicity.

Only after normalization does the same exponential appear as a probability factor. Thus:

$$\text{exponential} \neq \text{probability~assumption}\text{.}$$

Rather,

$$\text{exponential} = \text{return~from~logarithmic~count~to~multiplicative~count}\text{.}$$

Probability is one subsequent use of that multiplicative structure.

### 4.9 Probability Does Not Explain Why the System Is Directional

This distinction matters because probability is often used causally. One says that a system moves toward a state because that state is "more probable." But if

$$p_{k} > p_{i},$$

then, by construction,

$$q_{k} > q_{i}$$

for the count $q$ that was normalized. The probability inequality therefore cannot explain the count inequality from which it was obtained. It restates it.

In R²D, the deeper relation is already known. For thermodynamic alternatives,

$$\Theta_{k} > \Theta_{i}$$

means that the enclosing boundary contains more compatible realizations associated with $k$ than with $i$. Chapter 1 showed that this is exactly equivalent to

$$\Delta G_{sys}^{th} < 0$$

under the thermodynamic mapping.

Probability therefore accurately describes the direction. It does not supply its causal origin.

### 4.10 Probability Does Not Replace the Realization Postulate

There is another important limitation. Multiplicity alone does not guarantee that finite realized occurrence exactly reproduces the possible-count ratios. Part I therefore introduces a separate proportional occurrence-realization postulate:

$$\frac{\nu_{k}}{\nu_{i}} \approx \frac{W_{k}}{W_{i}}$$

over a sufficiently resolved realization domain. The approximation is explicitly finite-count; occurrence and multiplicity remain different count types. Probability does not eliminate this empirical burden. Defining

$$p_{i} = \frac{W_{i}}{\sum_{j}W_{j}}$$

does not prove that actual occurrences satisfy that distribution. It merely normalizes the possible counts. The statement that observed frequencies realize those relative possibilities requires an additional realization relation.

Thus R²D separates two questions usually compressed into probability language:

$$\text{What~relative~possibilities~exist}\text{?}$$

and

$$\text{How~are~those~possibilities~actually~realized}\text{?}$$

The first belongs to multiplicity. The second belongs to occurrence. Probability can be used to represent either one, but it should not erase their distinction.

### 4.11 Statistical Equilibrium Does Not Mean the Mechanism Stops

This distinction prepares an important later result. At thermodynamic or chemical equilibrium, a normalized distribution can remain stationary while subordinate occurrences continue. A fixed occupancy distribution therefore does not imply

$$\nu = 0.$$

Likewise, equal forward and reverse macroscopic support does not mean that subordinate transitions disappear. The H-theorem and chemical activity identify this as a decisive causal experiment: at equilibrium the collisions and forward and reverse reaction occurrences continue while net chemical direction disappears.

Probability describes the stationary distribution. Occurrence describes the continuing realizations. Direction is determined by the enclosing count relation. These are three different statements.

That distinction will become important when kinetics and Loschmidt's objection are considered later.

### 4.12 The EP Projection Is Not Probability Itself

The terminology should be careful here. Probability is not an error. Normalization is mathematically exact. A probability distribution can describe possible counts, occurrence frequencies, or occupancy fractions extraordinarily well.

Part I defines the EP issue more narrowly: the problem arises when a normalized reading is promoted to the primitive causal source of the relation from which it was obtained.

The epiphenomenological (EP) error occurs when normalized consequence is assumed to be a primitive cause.

R²D therefore does not seek to eliminate probability from statistical mechanics. It seeks to place probability in its proper logical order.

### 4.13 What This Changes About the Conventional Picture

The conventional shorthand is often

$$\text{probability} \rightarrow \text{occupancy}.$$

The R²D sequence is more explicit:

$$\text{boundary} \rightarrow \text{multiplicity} \rightarrow \text{enclosing~compatibility} \rightarrow \text{constraint} \rightarrow \text{occurrence} \rightarrow \text{occupancy} \rightarrow \text{normalized~probability~read}.$$

Not every application requires every term to be displayed. But normalization belongs downstream of the count structure it represents. The phrase

$$\text{Possibility~pulls~occupancy}$$

therefore has a precise meaning. It does **not** mean "high probability causes occupancy."

It means that unequal compatible enclosing count supplies the directional support under which local occurrence is expressed as unequal occupancy.

Probability is how that resulting relation may subsequently be represented.

### 4.14 The Main Result

The central result of this chapter can be stated mathematically. For any positive count structure $q_{i}$, normalization

$$p_{i} = \frac{q_{i}}{\sum_{j}q_{j}}$$

preserves every pairwise directional relation:

$$\ln\frac{p_{k}}{p_{i}} = \ln\frac{q_{k}}{q_{i}}.$$

Therefore, normalization contributes no independent directional term. Applied to R2D thermodynamics,

$$\ln\frac{p_{k}}{p_{i}} = \ln\frac{\Theta_{k}}{\Theta_{i}} = - \frac{\Delta G_{sys}^{th}}{k_{B}T}$$

in the unconstrained proportional-realization limit. The causal content lies in

$$\Theta_{k}/\Theta_{i}.$$

The thermodynamic read lies in

$$- \Delta G_{sys}^{th}/k_{B}T.$$

The normalized statistical read lies in

$$p_{k}/p_{i}.$$

They are three representations of one directional relation, but they do not have the same logical status.

## Chapter 5 — Boltzmann, Loschmidt, and the Location of Irreversibility

### 5.1 The Problem Left by Probability

Chapter 4 established that probability does not generate statistical direction. If a positive count structure $q_{i}$ is normalized as

$$p_{i} = \frac{q_{i}}{\sum_{j}q_{j}},$$

then

$$\frac{p_{k}}{p_{i}} = \frac{q_{k}}{q_{i}}.$$

Normalization preserves the directional ordering already present in the underlying counts. Thus,

$$\text{probability~can~represent~direction~but~cannot~create~it}\text{.}$$

This raises an old problem in a sharper form. Statistical mechanics describes irreversible relaxation using microscopic laws that are ordinarily reversible. If neither the microscopic equations nor probability normalization supply the statistical arrow, where does the arrow enter?

Boltzmann's $H$-theorem provides the historical point at which this question becomes explicit.

The theorem is therefore not merely an episode in the development of kinetic theory. For R²D, it is a test of causal architecture.

### 5.2 The H-Theorem

In kinetic theory, let

$$f\left( \mathbf{v},t \right)$$

describe the single-particle velocity distribution of a dilute gas. Boltzmann defined the functional conventionally written

$$H\lbrack f\rbrack = \int_{}f\left( \mathbf{v},t \right)\ln f\left( \mathbf{v},t \right)\text{ }d^{3}v.$$

Under the Boltzmann equation and its associated assumptions,

$$\frac{dH}{dt} \leq 0.$$

The equilibrium Maxwell distribution is reached when the corresponding inequality becomes stationary. Historically, the result appeared to provide a mechanical route from molecular collisions to irreversible relaxation. Boltzmann's 1872 construction was therefore closely associated with the attempt to connect kinetic theory to the second law.

The familiar causal picture is

$$\text{molecular~collisions} \longrightarrow \text{change~in~distribution} \longrightarrow \text{relaxation~toward~equilibrium}\text{.}$$

R²D states that collision dynamics do not create the multiplicity landscape, and the kinetic derivation requires a statistical condition on the incoming ensemble.

That statistical condition is the critical point.

### 5.3 Molecular Chaos

For binary collisions, the Boltzmann collision term requires a relation between the velocities of molecules about to collide. In its familiar form, the Stoßzahlansatz, or molecular-chaos assumption, treats the incoming two-particle distribution as approximately factorized:

$$f_{2}^{in}\left( \mathbf{v}_{1},\mathbf{v}_{2} \right) \approx f\left( \mathbf{v}_{1} \right)f\left( \mathbf{v}_{2} \right).$$

The incoming particles are therefore treated as statistically uncorrelated in the particular sense required by the kinetic equation.

This is not simply Newtonian or Hamiltonian mechanics. It is an additional statistical condition on how the incoming molecular ensemble is organized.

**Activity itself does not require molecular chaos; a molecular-chaos-like assumption enters when a thermodynamic relation is given a collision-based kinetic realization.**

The distinction is fundamental. The collision law specifies what happens when a particular pair collides. The molecular-chaos condition specifies the statistical organization of the population of pairs arriving at collisions. These are not the same causal object. The collision law is the local realization rule, whereas molecular chaos is the condition on the statistical organization being realized.

### 5.4 The R²D Reading of Molecular Chaos

Part I distinguishes the local realizer from the boundary-defined relation organizing realization. Native multiplicity defines possible local structure. Enclosing compatibility defines directional support. The retaining/output component of enclosing constraint determines local retention. Subordinate occurrence realizes the resulting occupancy relation.

Thus, enclosing organization determines local realization.

The H-theorem contains the same separation in statistical-mechanical language. The local collision is a subordinate event. The statistical condition imposed on the incoming ensemble is a relation among many possible local realizations.

The Stoßzahlansatz is not supplied by the binary collision itself. It is a condition on the joint statistical structure within which binary collisions occur. R²D therefore reads the H-theorem schematically as

$$\text{statistical~organization~of~incoming~realizations} \longrightarrow \text{collision-level~realization} \longrightarrow \text{distributional~change}$$

The collision remains physically real. Its causal role is narrowed. It realizes the statistical relation under which it occurs. It does not independently generate that relation.

### 5.5 Loschmidt's Reversibility Objection

This distinction was exposed historically by Loschmidt. Suppose a mechanically evolving gas proceeds from a nonequilibrium condition toward equilibrium. At some point reverse every molecular velocity:

$$\mathbf{v}_{a} \rightarrow - \mathbf{v}_{a}$$

for every molecule $a$.

The trajectory language used in Loschmidt's construction belongs to the conventional continuous mechanical representations. R²D accepts the reversibility result of that representation without treating the continuously traversed trajectory as a primitive object. The primitive R²D content is the reversibility of the corresponding sequence of distinguishable realization.

For time-reversal-invariant classical mechanics, the reversed state retraces the previous conventional trajectory representation in reverse. Thus, if the original trajectory exhibited increasing thermodynamic entropy, the reversed trajectory exhibits decreasing thermodynamic entropy over the corresponding interval. This is Loschmidt's reversibility objection.

In modern form, the objection is simple. **Time-reversible microscopic laws cannot by themselves imply a universal one-way macroscopic evolution.**

The objection does not say that gases fail to equilibrate. It asks where the asymmetric statistical condition distinguishing the usual evolution from its reversed counterpart comes from. The historical analysis of the $H$-theorem makes the logical issue explicit: a reversal of conventional trajectory representation is allowed, while the statistical assumption used in the forward $H$-theorem is not invariant under the reversal.

### 5.6 What Velocity Reversal Actually Reverses

R²D supplies a useful distinction here. Part I explicitly separates local path reversal from reversal of the enclosing relation. For a local closure

$$i \rightarrow k \rightarrow i,$$

the forward branch may occur under one enclosing condition and the return branch under another. Part I states that local path reversal does not require reversal of the enclosing relation.

This distinction is directly relevant to Loschmidt. Reversing molecular velocities reverses subordinate trajectory representations. It reverses the local dynamical realization. But this operation does not, merely by virtue of reversing those velocities, derive a reversed multiplicity landscape or a reversed generic enclosing compatibility relation.

The native multiplicities remain what they were. The boundary-defined classification remains what it was unless the boundary itself is changed. The possible-count ordering is not generated by the trajectory.

What has been created is an extraordinarily particular realized state whose correlations are precisely those required to retrace the earlier trajectory representations. Thus, the velocity-reversed state should not be confused with a generic state sampled from the same macroscopic occupancy. It contains a special realized correlation structure.

### 5.7 Why the Reversed State Violates Molecular Chaos

The reason becomes clearer at the collision level. During an ordinary collision, initially uncorrelated incoming molecular velocities can acquire correlations in the outgoing state. If every velocity is then reversed, those correlated outgoing states become correlated **incoming** states for the reversed evolution. The reversed evolution therefore does not generally satisfy the same molecular-chaos assumption used in the forward Boltzmann equation.

Historically, this became the crucial clarification of the reversibility problem: the time asymmetry lies in the statistical condition applied to incoming collisions, not in the reversible mechanical collision law itself. The distinction can be written schematically.

Forward kinetic construction:

$$\text{uncorrelated~incoming~ensemble} \longrightarrow \text{collision} \longrightarrow \text{correlated~outgoing~ensemble}.$$

Velocity reversal gives

$$\text{correlated~incoming~ensemble} \longrightarrow \text{reversed~collision} \longrightarrow \text{earlier~state}.$$

The second line is mechanically allowed. It simply does not satisfy the same statistical premise as the first. Thus the $H$-theorem does not derive its arrow from reversible collision mechanics alone. The directional statistical condition has entered elsewhere.

### 5.8 Loschmidt Does Not Contradict Statistical Direction

This allows the paradox to be stated more precisely. Loschmidt proves that the subordinate dynamics admit realization of a trajectory representation opposite to the usual thermodynamic direction. That is not equivalent to proving that subordinate dynamics determine the statistical direction. Indeed, the existence of the reversed trajectory points in the opposite direction conceptually.

If the same reversible mechanical laws can realize both

$$\text{high~}H \rightarrow \text{low~}H$$

and

$${\text{low~}H \rightarrow \text{high~}H,
}$$

then those mechanical laws cannot, by themselves, determine which statistical orientation is present. They specify how either trajectory representation can be realized once the relevant realized state is given. The directional distinction must reside in something not contained in the reversible local law alone.

This is exactly the separation Part I establishes abstractly. Subordinate occurrence may realize a direction. It supplies no independent term determining the pre-realization statistical direction.

Thus, R²D does not answer Loschmidt by denying microscopic reversibility. It accepts it.

Microscopic reversibility is evidence that local mechanics is not the primitive location of the statistical arrow.

### 5.9 The Reversal Is a Special Realization, not a Reversal of Possible Count

Consider a nonequilibrium macrostate whose possible-count structure favors relaxation toward a larger compatible multiplicity. That directional relation can be represented as

$$\Delta G^{pre} = \ln\left( \frac{\Theta_{k}}{\Theta_{i}} \right).$$

Suppose

$$\Theta_{k} > \Theta_{i}.$$

Then

$$\Delta G^{pre} > 0.$$

A specially prepared realized state may nevertheless evolve from $k$ toward $i$. The existence of such a realization does not imply

$$\Theta_{i} > \Theta_{k}.$$

It means that realized occurrence does not have to reproduce possible-count ordering in every finite realization.

Part I already requires this distinction. Its proportional occurrence-realization relation is an approximation over a sufficiently resolved realization domain:

$$\frac{\nu_{k}}{\nu_{i}} \approx \frac{W_{k}}{W_{i}}.$$

It is not an assertion that every individual occurrence must follow the multiplicity ordering.

The reversed Loschmidt trajectory representation is therefore not forbidden by R²D. It is an admissible specially correlated representation of realization. What it cannot do is establish that reversible local dynamics are the source of the statistical count relation.

### 5.10 What Must Be Reversed to Reverse Statistical Direction

This suggests a distinction that is important for the rest of Part II. There are at least three different reversals:

**Local dynamical reversal**

$$\mathbf{v} \rightarrow - \mathbf{v}.$$

This reverses subordinate trajectory representations.

**Realized statistical reversal**

A specially prepared realization evolves opposite to the overwhelmingly supported occupancy direction.

**Directional count reversal**

The boundary-defined directional relation itself changes sign:

$$\Delta G^{pre} \rightarrow - \Delta G^{pre}.$$

These are not equivalent operations.

Part I proves that the third can occur by changing enclosing compatibility while leaving the native local multiplicity landscape fixed. The coin construction gives an exact finite example in which enclosing compatibility reverses the local count direction without changing the native multiplicities. Thus, in R²D, the fundamental reversal of statistical direction is not

$$\mathbf{v} \rightarrow - \mathbf{v}.$$

It is a reversal of the count relation determining which alternative has greater compatible support. In the thermodynamic reading,

$$\Delta G^{pre} = - \frac{\Delta G_{sys}^{th}}{k_{B}T}.$$

Therefore, a genuine reversal of thermodynamic directional support requires

$$\Delta G_{sys}^{th} \rightarrow - \Delta G_{sys}^{th},$$

not merely reversal of a subordinate velocity coordinate.

### 5.11 Equilibrium Separates Mechanism from Direction

Equilibrium provides the cleanest demonstration of the distinction. At equilibrium, molecular collisions do not stop. Molecules continue moving. Collisions continue occurring. Forward and reverse microscopic transitions continue. What disappears is the net macroscopic directional bias. The attached notes make the same argument for chemical equilibrium:

$$\Delta_{r}G = 0$$

while forward and reverse molecular transitions continue. The mechanism remains; the directional asymmetry disappears. This means that the presence of local mechanism can occur in the absence of the presence of statistical direction.

The converse is equally important. Changing enclosing thermal or chemical conditions can reverse the favored direction while leaving the basic subordinate mechanism intact. Thus, the same mechanism with a different enclosing relation can cause a different direction.

The mechanism therefore answers

$$\text{How~is~the~change~realized?}$$

The enclosing statistical relation answers

$$\text{Which~change~is~favored?}$$

### 5.12 The H-Theorem Reinterpreted as a Realization Theorem

Within this architecture, the $H$-theorem can be given a different causal reading. The conventional causal compression is that collision mechanisms cause irreversible statistical direction. R²D separates the terms: boundary-defined statistical organization causes collision realization which causes changing occupancy distribution.

The H-theorem remains mathematically valuable. The Boltzmann equation remains useful. Molecular collisions remain necessary. What changes is the causal attribution.

The theorem describes how a particular statistical organization is realized through collision dynamics under its stated assumptions. It does not show that time-reversible collision mechanics create the statistical asymmetry supplied by those assumptions.

### 5.13 The Arrow Is Not in the Collision

The result can be stated very simply. If a collision law describes a trajectory and its exact reverse, then the collision law does not select between those directions. If a statistical condition distinguishes ordinary incoming states from specially correlated reversed incoming states, then the asymmetry resides in the statistical organization of those states. Thus, the collision realizes the arrow; it does not contain the arrow.

This is the kinetic-theory form of the broader R²D claim: direction is top-down; realization is local. Part I proves this for boundary-relative statistical direction: native multiplicity and enclosing compatibility determine the directional relation, while subordinate occurrence supplies no independent directional term.

### 5.14 Where, Then, Is Irreversibility?

A further distinction is required. Statistical direction and thermodynamic irreversibility are related, but they are not identical. The existence of

$$\Delta G^{pre} \neq 0$$

defines directional support. It does not by itself establish irreversible realization. Part I defines irreversibility more specifically through nonreciprocal occurrence around a completed closure.

For a local closure with opposed occurrence counts

$$\nu_{H}$$

and

$$\nu_{L},$$

the directional efficiency is

$$\eta_{\mathcal{C}} = \frac{\nu_{L}}{\nu_{H}},$$

with

$$0 < \eta_{\mathcal{C}} \leq 1.$$

The logarithmic occurrence-count loss is

$$L_{\tau,\mathcal{C}} = - \ln\eta_{\mathcal{C}}.$$

For reciprocal realization,

$$L_{\tau,\mathcal{C}} = 0.$$

For nonreciprocal realization,

$$L_{\tau,\mathcal{C}} > 0.$$

Part I then postulates that this local nonreciprocity has an enclosing reading as a background increment:

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,\mathcal{C}}.$$

Thus, the primitive second-law quantity in R²D is not merely "movement toward a more probable state." It is loss of directional occurrence reciprocity, read at the enclosing boundary as nondirectional background. This distinction will matter greatly for Clausius.

### 5.15 Loschmidt and the Second Law Are Therefore Different Questions

Loschmidt asks:

**Can reversible microscopic occurrences realize a microstate change opposite to the ordinary statistical direction?**

Yes. R²D does not deny this.

The second-law question in R²D is different:

**When a completed local realization is nonreciprocal, how is that nonreciprocity read at the enclosing boundary?**

Part I answers with

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,\mathcal{C}} \geq 0.$$

The first question concerns the admissibility of reversed subordinate trajectories. The second concerns the recursive relation between nonreciprocal local realization and enclosing background. They should not be compressed into one paradox.

The ability to reverse a local microstate change does not prove that an ordinary completed thermodynamic realization is reciprocal. And the existence of irreversible background production does not require microscopic laws themselves to lose reversibility.

### 5.16 What R²D Claims to Resolve

R²D does not claim that Loschmidt's mathematical objection was mistaken. It accepts its central result: **reversible mechanics does not contain a unique thermodynamic arrow**. What R²D changes is the expectation that the arrow should have been found there. The apparent paradox arises only if three different structures are treated as one: directional statistical organization, local mechanical realization, and irreversible closure.

R²D separates them. Directional support is defined by boundary-relative possible-count structure:

$$\Delta G^{pre} = \Delta S + \Delta P.$$

Local mechanics realizes that support through occurrence. Irreversibility is determined separately by whether opposed realization around closure is reciprocal. Therefore,

$$\text{statistical~direction} \neq \text{mechanical~trajectory} \neq \text{irreversible~realization}\text{.}$$

Once these three relations are separated, there is no requirement that reversible local mechanics generate irreversible statistical direction. That was the mistaken causal burden.

### 5.17 What the H-Theorem Adds to Part II

The first four chapters established the thermodynamic mapping from count structure. This chapter adds a causal result. The H-theorem shows where a bottom-up kinetic description requires statistical organization that is not supplied by the reversible collision law itself. Loschmidt then demonstrates that the collision law can realize the reverse trajectory as well.

Together they support the R²D distinction:

$$\text{statistical~condition} \longrightarrow \text{local~collision~realization}$$

This conclusion extends directly into chemistry:

$$\begin{gathered}
{\text{Boltzmann:~enclosing~statistical~asymmetry} \longrightarrow \text{collision~realization},}\\
{\text{chemistry:~enclosing~chemical~asymmetry} \longrightarrow \text{reaction~realization}.}
\end{gathered}$$

### 5.18 Transition to Clausius

Boltzmann approached irreversibility through molecular realization. Clausius approached it from the opposite direction. He began with whole thermodynamic processes. For a reversible cycle,

$$\oint_{}\frac{\delta Q_{rev}}{T} = 0.$$

For an irreversible cycle,

$$\oint_{}\frac{\delta Q}{T} < 0$$

under the conventional sign convention that heat entering the system is positive.

The question for R²D is now sharply defined. Chapter 2 identified

$$\frac{1}{k_{B}T}$$

as the thermodynamic read of a compatibility slope. Part I identifies irreversible realization with

$$\delta_{\mathcal{C}}\Phi = L_{\tau,\mathcal{C}} \geq 0.$$

Can the Clausius relation be reconstructed as the thermodynamic reading of this same recursive distinction between reciprocal realization and background production? That is the problem of the next chapter:

## Chapter 6 — Clausius Revisited: Heat, Entropy Production, and Background

### 6.1 From Loschmidt to Clausius

Chapter 5 separated three relations that are often compressed into one: statistical direction, local realization, and irreversibility. Reversible microscopic dynamics can realize trajectories in either direction. This does not determine the statistical direction of the enclosing count relation, nor does it determine whether a completed macroscopic realization is thermodynamically reversible.

Part I makes the same distinction formally. A completed local multiplicity path can close exactly,

$$\Delta S_{n,a,\mathcal{C}} = 0,$$

while the opposed legs of the closure need not be realized with equal directional occurrence efficiency. Thus, exact closure of possible multiplicity does not imply reversible realization. This is precisely where Clausius enters.

Boltzmann approached irreversibility through molecular realization. Clausius approached it through whole thermodynamic processes. For a reversible process, the thermodynamic entropy change is

$$dS_{sys}^{th} = \frac{\delta Q_{rev}}{T}.$$

For an irreversible process,

$$dS_{sys}^{th} > \frac{\delta Q}{T}$$

for the corresponding actual thermal exchange under the usual closed-system conditions. More generally,

$$dS_{sys}^{th} = d_{e}S^{th} + d_{i}S^{th}$$

where

$$d_{e}S^{th} = \frac{\delta Q}{T_{b}}$$

is entropy exchanged through the thermal boundary and

$$d_{i}S^{th} \geq 0$$

is entropy generated by irreversible realization. For a complete thermodynamic cycle,

$$\Delta_{\mathcal{C}}S_{sys}^{th} = 0,$$

so

$$\oint_{\mathcal{C}}\frac{\delta Q}{T_{b}} = - S_{gen,\mathcal{C}}^{th} \leq 0.$$

### 6.2 Clausius Entropy Is a State Coordinate

At boundary $B_{n}$, Part I defines the native multiplicity of macrostate $i$ as

$$W_{n,i}.$$

Its logarithmic coordinate is

$$S_{n,i} = \ln W_{n,i}.$$

Chapter 1 gave its thermodynamic reading:

$$S_{sys}^{th} = k_{B}S_{n} + S_{0},$$

so that

$$\Delta S_{sys}^{th} = k_{B}\Delta S_{n}.$$

For a completed local closure,

$$\mathcal{C}_{n,a}:i \rightarrow \cdots \rightarrow i,$$

native multiplicity returns exactly. Therefore,

$$\Delta S_{n,a,\mathcal{C}} = 0$$

and consequently

$$\Delta S_{sys\mathcal{,C}}^{th} = 0.$$

This is precisely what a thermodynamic state function must do around a cycle. The second law therefore cannot mean that the system's state entropy somehow fails to close. It does close. The irreversible quantity must be somewhere else. Part I already specifies where.

### 6.3 Irreversibility Is Nonreciprocal Realization

Consider the two opposed complete legs of a representative closure. Let

$$\nu_{n,a,H}$$

and

$$\nu_{n,a,L}$$

be their occurrence counts. Choose the orientation so that

$$0 < \eta_{n,a,\mathcal{C}} \leq 1,$$

with

$$\eta_{n,a,\mathcal{C}} = \frac{\nu_{n,a,L}}{\nu_{n,a,H}}.$$

Reciprocal realization satisfies

$$\eta_{n,a,\mathcal{C}} = 1.$$

Nonreciprocal realization satisfies

$$0 < \eta_{n,a,\mathcal{C}} < 1.$$

Part I defines the logarithmic occurrence-count loss as

$$L_{\tau,n,a,\mathcal{C}} = - \ln\eta_{n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right) \geq 0.$$

Nothing has been destroyed. The quantity measures unequal directional efficiency of the two opposed realizations. Thus,

$$L_{\tau} = 0$$

means reciprocal realization, while

$$L_{\tau} > 0$$

means irreversible realization. This definition does not depend on whether productive work is performed. That separation is essential.

Closure recurrence frequency is a different realized quantity. The number of completed closures $N_{C,n}$ in a common comparison domain may increase or decrease while the opposed-leg occurrence ratio remains unchanged. Thus a process can become faster or slower without becoming more or less irreversible.

$$r_{n} \neq L\tau$$

The Second Law concerns reciprocity of opposed complete-leg realization, not the absolute frequency with which the closure is completed. This distinction will be used explicitly in Chapter 9.

### 6.4 The Enclosing Reading Is Background

Part I defines realized nondirectional background by

$$\Phi_{n + 1} = \ln b_{n + 1}.$$

Background is realized count whose subordinate directional classification is no longer readable at the boundary where it is background. It is not possibility:

$$\Phi \neq P$$

in general.

Part I's Second Law then postulates that local occurrence-count loss and the corresponding enclosing background increment are two boundary-relative readings of the same recursively realized relation:

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

Therefore,

$$\delta_{\mathcal{C}}\Phi_{n + 1} \geq 0.$$

For reciprocal realization,

$$\delta_{\mathcal{C}}\Phi_{n + 1} = 0.$$

For nonreciprocal realization,

$$\delta_{\mathcal{C}}\Phi_{n + 1} > 0.$$

Part I is explicit that this is not a bottom-up transfer in which lost local count creates background above. The two quantities are boundary-specific readings of one recursively organized realization.

The thermodynamic task is therefore now sharply defined. **What does this background increment read as in Clausius thermodynamics?**

### 6.5 The Thermodynamic Background Mapping

The answer follows from the same dimensional logic used in Chapters 1 and 2.

$$\Phi = \ln b$$

is a dimensionless logarithmic count. Boltzmann thermodynamic entropy assigns the dimensional scale $k_{B}$ to such logarithmic counts. Part II therefore introduces the thermodynamic reading

$$S_{gen,\mathcal{C}}^{th} \equiv k_{B}\text{ }\delta_{\mathcal{C}}\Phi_{n + 1}.$$

This is the **thermodynamic background mapping**. Using the R²D Second Law,

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}},$$

gives

$$\frac{S_{gen,\mathcal{C}}^{th}}{k_{B}} = \delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

Thus,

$$S_{gen,\mathcal{C}}^{th} = k_{B}L_{\tau,n,a,\mathcal{C}} \geq 0.$$

This is the thermodynamic reading proposed here for Part I's primitive irreversible quantity. It identifies local nonreciprocal occurrence with enclosing background increment and thermodynamically with entropy generation. This mapping does not alter the local native entropy coordinate.

The system state may return exactly while entropy has been generated at the enclosing thermodynamic boundary.

### 6.6 The Clausius Inequality Follows Directly

For a closed thermodynamic system,

$$dS_{sys}^{th} = \frac{\delta Q}{T_{b}} + d_{i}S^{th}.$$

Under the thermodynamic background mapping,

$$d_{i}S^{th} = k_{B}\text{ }d\Phi.$$

Therefore,

$$dS_{sys}^{th} = \frac{\delta Q}{T_{b}} + k_{B}\text{ }d\Phi.$$

Dividing by $k_{B}$,

$$\frac{dS_{sys}^{th}}{k_{B}} = \frac{\delta Q}{k_{B}T_{b}} + d\Phi$$

For a completed cycle,

$$\oint_{\mathcal{C}}dS_{sys}^{th} = 0.$$

Hence,

$$0 = \oint_{\mathcal{C}}\frac{\delta Q}{T_{b}} + k_{B}\delta_{\mathcal{C}}\Phi_{n + 1}.$$

Therefore,

$$\oint_{\mathcal{C}}\frac{\delta Q}{T_{b}} = - k_{B}\delta_{\mathcal{C}}\Phi_{n + 1}.$$

Using

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}},$$

we obtain

$$\oint_{\mathcal{C}}\frac{\delta Q}{T_{b}} = - k_{B}L_{\tau,n,a,\mathcal{C}} \leq 0.$$

This is the Clausius inequality written directly in terms of Part I's occurrence-count loss. For reciprocal realization,

$$L_{\tau,n,a,\mathcal{C}} = 0,$$

so

$$\oint_{\mathcal{C}}\frac{\delta Q_{rev}}{T} = 0$$

For nonreciprocal realization,

$$L_{\tau,n,a,\mathcal{C}} > 0,$$

so

$$\oint_{\mathcal{C}}\frac{\delta Q}{T_{b}} < 0.$$

Thus, the Clausius equality and inequality acquire a direct R2D interpretation:

$$\begin{gathered}
{\text{Clausius~equality~} \Longleftrightarrow \text{~reciprocal~occurrence~realization}}\\
{\text{Clausius~inequality~} \Longleftrightarrow \text{~nonreciprocal~occurrence~realization}\text{.}}
\end{gathered}$$

The distinction is not zero constraint versus nonzero constraint. It is reciprocity versus nonreciprocity.

### 6.7 Reversibility Does Not Mean Absence of Work

This correction is essential. Part I decomposes enclosing constraint as

$$C_{n + 1} = C_{n + 1}^{out} + C_{n + 1}^{\Phi}.$$

The retaining/output component

$$C_{n + 1}^{out}$$

is the only component that enters local retention and is read at the enclosing boundary as retained distinguishable output. The background-associated component

$$C_{n + 1}^{\Phi}$$

is read in the enclosing realization as background-associated constraint. It does not enter the local retention term. Productive output still does not define whether the closure is irreversible.

A closure may satisfy

$$C_{n + 1}^{out} > 0$$

while also satisfying

$$L_{\tau,\mathcal{C}} = 0.$$

Conversely,

$$C_{n + 1}^{out} = 0$$

does not imply

$$L_{\tau,\mathcal{C}} = 0.$$

Therefore, a reversible thermal engine may perform work. And a system performing no work may still be irreversible. This resolves the principal defect in the earlier Clausius interpretation. The two questions are independent:

$$\text{How~much~directional~realization~remains~distinguishable~as~output?}$$

and

$$\text{How~reciprocal~is~the~completed~realization}\text{?}$$

The first concerns productive retention. The second concerns irreversibility.

### 6.8 Heat Is Not Entropy Production

This distinction also clarifies heat. The earlier Part II draft treated heat too closely as the exported or dissipated part of closure. That conflated thermal exchange with irreversible production. A reversible process may involve

$$\delta Q \neq 0$$

while

$$d_{i}S^{th} = 0.$$

Therefore, heat is not entropy production. Likewise,

$$\frac{\delta Q}{T} \neq d_{i}S^{th}.$$

The quantity

$$\frac{\delta Q}{T_{b}}$$

is the entropy **exchange** associated with thermal transfer. The quantity

$$k_{B}d\Phi$$

is the entropy **generated** by irreversible realization. Thus, the correct decomposition is

$$dS_{sys}^{th} = \underbrace{\frac{\delta Q}{T_{b}}}_{\text{entropy~exchange}} + \underbrace{k_{B}d\Phi}_{\text{entropy~production}}.$$

This gives heat and background different logical positions. Heat changes which boundary carries the thermal realization. Background records loss of directional readability. A reversible thermal exchange transfers entropy without generating background. An irreversible realization generates background.

### 6.9 Heat as a Dimensionless Thermal Count Exchange

Chapter 2 identified

$$\frac{1}{k_{B}T}$$

as the thermodynamic read of an enclosing compatibility slope. The quantity

$$\frac{\delta Q}{k_{B}T}$$

therefore has a natural R²D meaning. It is dimensionless. It is a thermodynamic energy transfer divided by the energy scale assigned to one logarithmic count coordinate. Thus,

$$\frac{\delta Q}{k_{B}T}$$

is the dimensionless count coordinate associated with thermal entropy exchange. This does not mean that heat is primitive count. Heat remains a thermodynamic energy coordinate. Rather,

$$k_{B}T$$

converts the energetic heat read into the logarithmic count coordinate that Clausius entropy measures. The relation

$$dS_{sys}^{th} = \frac{\delta Q_{rev}}{T}$$

then becomes

$$dS_{n} = \frac{\delta Q_{rev}}{k_{B}T}$$

for reversible thermal realization, because

$$dS_{sys}^{th} = k_{B}dS_{n}.$$

Clausius entropy and Boltzmann count are therefore not competing definitions. They are two readings of the same dimensionless entropy coordinate.

### 6.10 A Reversible Thermal Turbine

The thermal turbine from Chapter 2 makes the distinction transparent. Let a cyclic system operate between

$$T_{H} > T_{L}.$$

Let it absorb heat of magnitude

$$Q_{H} > 0$$

from the hot reservoir and reject heat of magnitude

$$Q_{L} > 0$$

to the cold reservoir. Over a complete cycle,

$$\Delta S_{sys}^{th} = 0.$$

For reversible realization,

$$S_{gen}^{th} = 0.$$

Therefore,

$$- \frac{Q_{H}}{T_{H}} + \frac{Q_{L}}{T_{L}} = 0,$$

or

$$\frac{Q_{H}}{T_{H}} = \frac{Q_{L}}{T_{L}}.$$

In R²D terms,

$$\delta_{\mathcal{C}}\Phi = 0,$$

so

$$L_{\tau,\mathcal{C}} = 0.$$

Yet the turbine can still retain distinguishable output. If

$$W_{out} = Q_{H} - Q_{L},$$

then generally

$$W_{out} > 0.$$

Thus,

$$W_{out} > 0 \text{and} \delta_{\mathcal{C}}\Phi = 0$$

can hold simultaneously. This is the decisive demonstration that productive output is not entropy production. Indeed, the usual reversible Carnot relation follows immediately:

$$\frac{Q_{L}}{Q_{H}} = \frac{T_{L}}{T_{H}},$$

and hence

$$\frac{W_{out}}{Q_{H}} = 1 - \frac{T_{L}}{T_{H}}.$$

The later closure-partition chapter will return to the significance of this relation. Here its role is narrower: **A perfectly reversible closure can operate across a nonzero thermal gradient and retain productive output without generating background.**

### 6.11 Direct Thermal Equilibration

Now remove the turbine. Let an amount of heat

$$q > 0$$

pass directly from a hot reservoir at $T_{H}$ to a cold reservoir at $T_{L}$, with

$$T_{H} > T_{L}.$$

The hot reservoir changes entropy by

$$\Delta S_{H}^{th} = - \frac{q}{T_{H}}.$$

The cold reservoir changes entropy by

$$\Delta S_{L}^{th} = \frac{q}{T_{L}}.$$

Therefore, the total entropy generated is

$$S_{gen}^{th} = q\left( \frac{1}{T_{L}} - \frac{1}{T_{H}} \right) > 0.$$

Dividing by $k_{B}$,

$$\frac{S_{gen}^{th}}{k_{B}} = q\left( \frac{1}{k_{B}T_{L}} - \frac{1}{k_{B}T_{H}} \right).$$

Chapter 2 defined

$$\begin{gathered}
{\beta_{H} = \frac{1}{k_{B}T_{H}},}\\
{\beta_{L} = \frac{1}{k_{B}T_{L}}.}
\end{gathered}$$

Therefore,

$$\delta\Phi = q\left( \beta_{L} - \beta_{H} \right).$$

Because

$$T_{H} > T_{L},$$

we have

$$\beta_{L} > \beta_{H},$$

and therefore

$$\delta\Phi > 0.$$

This gives a particularly clean interpretation of irreversible thermal equilibration. The temperature difference defines an enclosing compatibility-slope difference. Heat transfer realizes that difference. When no productive closure retains part of the relation as distinguishable output, direct relaxation produces nondirectional background.

The turbine is therefore not the source of irreversibility. Direct thermal equilibration is already irreversible. This agrees with Part I's explicit statement that setting productive constraint to zero does not remove occurrence-count loss.

### 6.12 The Thermal Gradient and Background Production Are Different

Chapter 2 defined the thermal gradient as

$$\Delta\beta_{H \mid L} = \beta_{L} - \beta_{H}.$$

This gradient exists before irreversible realization. Background production is instead

$$\delta\Phi.$$

The two should not be conflated. A reversible turbine may operate with

$$\Delta\beta_{H \mid L} > 0$$

while

$$\delta\Phi = 0.$$

Direct conduction can have the same thermal gradient but

$$\delta\Phi > 0.$$

Thus, **thermal asymmetry does not equal irreversibility**. The gradient supplies directional organization. The mode of realization determines whether background is produced. This repeats at the thermodynamic level the distinction established in Chapter 5: direction is not equal irreversibility.

### 6.13 Dissipative Constraint and Background Must Remain Distinct

Part I introduces the dissipative constraint component

$$C_{n + 1}^{\Phi}$$

and states that

$$C_{n + 1}^{\Phi}\lambda_{n + 1}$$

is read after realization as background-associated realization. But Part I deliberately does **not** postulate a quantitative equality between

$$C_{n + 1}^{\Phi}\lambda_{n + 1}$$

and

$$\delta_{\mathcal{C}}\Phi_{n + 1}.$$

That distinction should be preserved in Part II. The present chapter establishes

$$k_{B}\delta_{\mathcal{C}}\Phi = S_{gen}^{th}.$$

It does not yet establish

$$k_{B}TC^{\Phi}\lambda = Q$$

or any other universal energetic identity. The dissipative constraint describes how a directional enclosing realization is locally partitioned. The background increment describes the irreversible nondirectional count left after nonreciprocal realization. Their quantitative thermodynamic relation remains a later problem.

This separation prevents heat, dissipation, entropy generation, and constraint from being collapsed into one primitive variable.

### [6.14 The R²D Reading of the Clausius Equality]{.mark}

[The reversible Clausius equality is]{.mark}

$$\oint_{}\frac{\delta Q_{rev}}{T} = 0.$$

[Within R²D this means]{.mark}

$$\delta_{\mathcal{C}}\Phi = 0.$$

[Therefore,]{.mark}

$$L_{\tau,\mathcal{C}} = 0,$$

[and hence]{.mark}

$$\eta_{\mathcal{C}} = 1.$$

[Thus,]{.mark}

$$\oint_{}\frac{\delta Q_{rev}}{T} = 0\quad  \Longleftrightarrow \quad \delta_{\mathcal{C}}\Phi = 0\quad  \Longleftrightarrow \quad L_{\tau,\mathcal{C}} = 0\quad  \Longleftrightarrow \quad \eta_{\mathcal{C}} = 1.$$

[The physical meaning is not that nothing happens. Heat may be exchanged. Work may be performed. The local system may traverse a large state-space cycle.]{.mark}

[The enclosing thermal conditions may differ. What is absent is **net loss of directional occurrence reciprocity**. No new nondirectional background is produced by the completed reversible realization.]{.mark}

### [6.15 The R2D Reading of the Clausius Inequality]{.mark}

[For an irreversible cycle,]{.mark}

$$\oint_{}\frac{\delta Q}{T_{b}} < 0.$$

[R²D gives]{.mark}

$$\delta_{\mathcal{C}}\Phi > 0,$$

[so]{.mark}

$$L_{\tau,\mathcal{C}} > 0$$

[and]{.mark}

$$0 < \eta_{\mathcal{C}} < 1.$$

[Hence,]{.mark}

$$- \frac{1}{k_{B}}\oint_{\mathcal{C}}\frac{\delta Q}{T_{b}} = \delta_{\mathcal{C}}\Phi = L_{\tau,\mathcal{C}} = - \ln\eta_{\mathcal{C}}.$$

[This equation provides a direct thermodynamic reading of the primitive occurrence-count loss defined in Part I. Equivalently,]{.mark}

$$\eta_{\mathcal{C}} = \exp\left\lbrack \frac{1}{k_{B}}\oint_{\mathcal{C}}\frac{\delta Q}{T_{b}} \right\rbrack.$$

[For a reversible cycle,]{.mark}

$$\eta_{\mathcal{C}} = 1.$$

[For an irreversible cycle,]{.mark}

$$0 < \eta_{\mathcal{C}} < 1.$$

[This relation does not identify]{.mark} $\eta_{\mathcal{C}}$ [with ordinary thermodynamic engine efficiency. It is the R²D **directional occurrence-count efficiency**. The distinction should remain explicit.]{.mark}

### 6.16 Entropy Production Is Boundary-Relative

There is another important consequence. At the local thermodynamic boundary,

$$\Delta S_{n,\mathcal{C}} = 0.$$

At the enclosing boundary,

$$\delta_{\mathcal{C}}\Phi_{n + 1} > 0$$

may nevertheless occur. Thus, the same completed thermodynamic realization has two different readings:

$$\begin{gathered}
{B_{n}: \text{local~state~entropy~closes},}\\
{B_{n + 1}: \text{background~may~increase}.}
\end{gathered}$$

This is not a contradiction. It is exactly the boundary-relative structure established in Part I. Entropy production does not mean that the local state function fails to be a state function. It means that a local closed path can be realized nonreciprocally and that the nonreciprocity has an enclosing nondirectional reading.

The thermodynamic second law therefore becomes explicitly recursive:

$$\text{l}\text{ocal~closure} + \text{nonreciprocal~realization} \longleftrightarrow \text{enclosing~background~production}\text{.}$$

### 6.17 Clausius and Boltzmann Now Describe Different Count Relations

The familiar identity between Clausius entropy and Boltzmann entropy can now be stated more carefully. Boltzmann gives the state coordinate

$$S_{n} = \ln W_{n}.$$

Clausius gives its reversible thermodynamic differential:

$$dS_{sys}^{th} = \frac{\delta Q_{rev}}{T}.$$

Using

$$S_{sys}^{th} = k_{B}S_{n},$$

we obtain

$$dS_{n} = \frac{\delta Q_{rev}}{k_{B}T}.$$

That is the state-coordinate relation. Irreversibility adds a different count coordinate:

$$d\Phi = \frac{d_{i}S^{th}}{k_{B}}.$$

Therefore,

$$\frac{dS_{sys}^{th}}{k_{B}} = \frac{\delta Q}{k_{B}T_{b}} + d\Phi.$$

The two logarithmic count variables have distinct meanings:

$$\begin{gathered}
{S = \text{native~possible~multiplicity~coordinate},}\\
{\Phi = \text{realized~nondirectional~background~coordinate}.}
\end{gathered}$$

Clausius thermodynamics contains both once irreversible processes are admitted.

### 6.18 What Has Been Established

The earlier Part II interpretation treated Clausius equality and inequality as a partition between unconstrained export and retained closure. The frozen Part I architecture permits a much sharper result. The local thermodynamic state function closes:

$$\Delta S_{n,\mathcal{C}} = 0.$$

Irreversibility is measured separately by occurrence-count loss:

$$L_{\tau,n,a,\mathcal{C}} = - \ln\eta_{n,a,\mathcal{C}} \geq 0.$$

Part I maps that loss onto enclosing background:

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

Part II now gives that background a thermodynamic read:

$$S_{gen,\mathcal{C}}^{th} = k_{B}\delta_{\mathcal{C}}\Phi_{n + 1}.$$

Therefore,

$$S_{gen,\mathcal{C}}^{th} = k_{B}L_{\tau,n,a,\mathcal{C}}.$$

And the Clausius relation becomes

$$\oint_{\mathcal{C}}\frac{\delta Q}{T_{b}} = - k_{B}\delta_{\mathcal{C}}\Phi_{n + 1} = - k_{B}L_{\tau,n,a,\mathcal{C}} \leq 0$$

This produces a clean thermodynamic dictionary:

$$\begin{gathered}
{\frac{\delta Q}{T} \longleftrightarrow \text{entropy~exchange}}\\
{k_{B}\delta\Phi \longleftrightarrow \text{entropy~production}}\\
{L_{\tau} \longleftrightarrow \text{local~nonreciprocal~realization}\text{.}}
\end{gathered}$$

Heat is not entropy production. Work is not entropy production. Constraint is not entropy production. A temperature gradient is not entropy production. All of these may exist in a reversible process.

The irreversible quantity is the failure of opposed realization to remain reciprocal, whose enclosing thermodynamic reading is generated entropy. The causal structure is therefore

$$\text{enclosing~directional~relation} \longrightarrow \text{local~thermodynamic~realization} \longrightarrow \left\lbrace\begin{matrix}
\text{reciprocal~realization:~}\delta\Phi = 0, \\
\text{nonreciprocal~realization:~}\delta\Phi > 0.
\end{matrix} \right.$$

This completes the bridge from Part I's Second Law of Recursive Counting to the Clausius inequality. The next question is no longer what entropy production means. It is what familiar thermodynamic energetic quantities---**enthalpy, Gibbs free energy, chemical potential, and activity**---read within this architecture.



---

[← Previous](part-ii-01.md) · [Contents](README.md#part-ii) · [Full source](../canon/part-ii.md) · [Next →](part-ii-03.md)
