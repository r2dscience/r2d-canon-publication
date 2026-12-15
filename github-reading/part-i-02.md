# R²D Canon · Part I · §§3.6–7

[← Previous](part-i-01.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-03.md)

### 3.6 Asymmetric Closure and Nonreciprocal Occurrence Realization

A local macrostate path can return to its starting state without reversing the enclosing relations under which its two opposed branches are realized. This distinction is the basis of asymmetric closure. Consider a minimal local return at representative peer $a$ boundary $B_{n}$:

$$\mathcal{C}_{n,a}:i \rightarrow k \rightarrow i.$$

The local path closes because the final macrostate equals the initial macrostate. But the two legs of that return may be realized under different enclosing compatibility and constraint relations. Let the forward branch

$$i \rightarrow k$$

be realized under enclosing condition $H$, and let the return branch

$$k \rightarrow i$$

be realized under enclosing condition $L$. The enclosing extension multiplicities under the two conditions need not be the same:

$$K_{n + 1 \mid n,i}^{H},\quad\quad K_{n + 1 \mid n,k}^{H},$$

and

$$K_{n + 1 \mid n,i}^{L},\quad\quad K_{n + 1 \mid n,k}^{L}.$$

Likewise, the enclosing constraints on the two legs need not be identical. Thus, local path reversal does not require reversal of the enclosing relation. That distinction allows two different closure properties to be separated: native multiplicity closure and occurrence-count reciprocity.

They are not equivalent conditions.

#### 3.6.1 Changing Enclosing Compatibility

Under enclosing condition $H$, the directional possibility for the forward branch

$$i \rightarrow k$$

is

$$\Delta P_{n,a,H} = \ln\left( \frac{K_{n + 1 \mid n,k}^{H}}{K_{n + 1 \mid n,i}^{H}} \right).$$

Under enclosing condition $L$, the return branch

$$k \rightarrow i$$

has directional possibility

$$\Delta P_{n,a,L} = \ln\left( \frac{K_{n + 1 \mid n,i}^{L}}{K_{n + 1 \mid n,k}^{L}} \right).$$

If the enclosing compatibility relation were unchanged between the two legs,

$$K_{n + 1 \mid n,i}^{H} = K_{n + 1 \mid n,i}^{L},$$

and

$$K_{n + 1 \mid n,k}^{H} = K_{n + 1 \mid n,k}^{L},$$

then

$$\Delta P_{n,a,L} = - \Delta P_{n,a,H},$$

and enclosing possibility would close with the local return. Asymmetric closure does not require those equalities. Instead,

$$\Delta P_{n,a,L} \neq - \Delta P_{n,a,H}$$

is possible because the two structural legs belong to different enclosing compatibility relations. The closure possibility is

$$\Delta P_{n,a,\mathcal{C}} = \Delta P_{n,a,H} + \Delta P_{n,a,L}.$$

Substituting the extension multiplicities gives

$$\Delta P_{n,a,\mathcal{C}} = \ln\left( \frac{K_{n + 1 \mid n,k}^{H}K_{n + 1 \mid n,i}^{L}}{K_{n + 1 \mid n,i}^{H}K_{n + 1 \mid n,k}^{L}} \right).$$

Therefore,

$$\Delta P_{n,a,\mathcal{C}} = 0$$

only when

$$K_{n + 1 \mid n,k}^{H}K_{n + 1 \mid n,i}^{L} = K_{n + 1 \mid n,i}^{H}K_{n + 1 \mid n,k}^{L}.$$

The local macrostate can therefore return while the enclosing compatibility relation fails to compose with its reciprocal. This is the primitive count structure of asymmetric closure.

3.6.2 The Asymmetric Productive-Constraint Cycle

The productive component of enclosing constraint can also differ between the two branches. Let the forward branch be realized under productive constraint

$$C_{n + 1}^{out,H},$$

and the return branch under

$$C_{n + 1}^{out,L}.$$

For the forward transition,

$$i \rightarrow k,$$

retention is

$${\Delta R}_{n,a,H} = C_{n + 1}^{out,H}\lambda_{n,a,i \rightarrow k}.$$

The corresponding local asymmetry is

$$\Delta A_{n,a,H} = \Delta P_{n,a,H} - {\Delta R}_{n,a,H}.$$

For the return transition,

$$k \rightarrow i,$$

retention is

$${\Delta R}_{n,a,L} = C_{n + 1}^{out,L}\lambda_{n,a,k \rightarrow i}.$$

Because distinguishability is oriented,

$$\lambda_{n,a,k \rightarrow i} = - \lambda_{n,a,i \rightarrow k}.$$

The return-branch asymmetry is

$$\Delta A_{n,a,L} = \Delta P_{n,a,L} - {\Delta R}_{n,a,L}.$$

The structural path nevertheless returns:

$$i \rightarrow k \rightarrow i.$$

Thus, the turbine-like local path can close even though its opposed branches are realized under different enclosing possibility and productive-constraint relations. The closure-level retention is

$${\Delta R}_{n,a,\mathcal{C}} = {\Delta R}_{n,a,H} + {\Delta R}_{n,a,L}.$$

The closure-level asymmetry is therefore

$${\Delta A}_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}} - {\Delta R}_{n,a,\mathcal{C}}.$$

Asymmetric closure is therefore not defined by failure of the local state to return. It is defined by the fact that the enclosing relations organizing the two opposed legs need not be recursive inverses.

#### 3.6.3 Exact Native Multiplicity Closure

The native multiplicity landscape remains fixed throughout a completed local return. For the forward branch,

$$\Delta S_{n,a,i \rightarrow k} = \ln\left( \frac{W_{n,k}}{W_{n,i}} \right).$$

For the return branch,

$$\Delta S_{n,a,k \rightarrow i} = \ln\left( \frac{W_{n,i}}{W_{n,k}} \right).$$

Therefore,

$$\Delta S_{n,a,\mathcal{C}} = \Delta S_{n,a,i \rightarrow k} + \Delta S_{n,a,k \rightarrow i}.$$

Hence,

$$\Delta S_{n,a,\mathcal{C}} = 0.$$

Native multiplicity closes exactly because the two local multiplicity ratios are reciprocal. This result does not require enclosing possibility to close. Therefore,

$$\Delta S_{n,a,\mathcal{C}} = 0$$

does not imply

$$\Delta P_{n,a,\mathcal{C}} = 0.$$

The two quantities belong to different count relations. The first belongs entirely to the native local multiplicity landscape. The second depends on the enclosing compatibility relations under which the opposed branches are realized.

#### 3.6.4 Retention and Closure Asymmetry

Possibility and productive retention are separately accumulated around the completed closure:

$$\Delta P_{n,a,\mathcal{C}} = \sum_{\chi \in \mathcal{C}_{n,a}}\Delta P_{n,a,\chi},$$

and

$${\Delta R}_{n,a,\mathcal{C}} = \sum_{\chi \in \mathcal{C}_{n,a}}{\Delta R}_{n,a,\chi}.$$

The net closure asymmetry is

$${\Delta A}_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}} - {\Delta R}_{n,a,\mathcal{C}}.$$

Complete retention around the closure satisfies

$${\Delta A}_{n,a,\mathcal{C}} = 0.$$

Equivalently,

$${\Delta R}_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}}.$$

Incomplete retention satisfies

$${\Delta A}_{n,a,\mathcal{C}} \neq 0.$$

This statement should not be interpreted as a bottom-up export of an unretained quantity. It states only that the enclosing-defined possibility and the local retention relation do not cancel around the completed peer closure. Thus, the closure can satisfy simultaneously

$$\Delta S_{n,a,\mathcal{C}} = 0$$

and

$${\Delta A}_{n,a,\mathcal{C}} \neq 0.$$

The local native multiplicity closes while the enclosing-defined asymmetry need not.

#### 3.6.5 Occurrence Realization Around Closure

Multiplicity specifies possible count. Occurrence count describes realization. Let the completed closure

$$\mathcal{C}_{n,a}$$

contain two opposed oriented legs,

$$H_{n,a}\quad\quad\text{and}\quad\quad L_{n,a},$$

each consisting of an ordered sequence of readable transitions. Within a specified finite realization domain $\mathcal{D}$, let

$$\nu_{n,a,H} = N_{\mathcal{D}}\left( H_{n,a} \right)$$

denote the number of completed realizations of the entire oriented leg $H$, and let

$$\nu_{n,a,L} = N_{\mathcal{D}}\left( L_{n,a} \right)$$

denote the number of completed realizations of the opposed leg $L$.

These are **path occurrence counts**. They count complete realizations of the two opposed legs. They are not sums of the state occurrence counts $\nu_{n,i}$ of the transitions composing those legs. Their logarithmic leg-occurrence coordinates are

$$\tau_{n,a,H} = \ln \nu_{n,a,H},\quad\quad\tau_{n,a,L} = \ln \nu_{n,a,L}.$$

The state occurrence coordinate introduced in Section 3.3.3 remains

$$\tau_{n,i} = \ln \nu_{n,i},$$

with transition difference

$$\Delta\tau_{n,i \rightarrow k} = \ln\left( \frac{\nu_{n,k}}{\nu_{n,i}} \right).$$

Because $\tau_{n,i}$ is state-defined, the signed transition differences telescope around any genuine closed state path:

$$\sum_{\chi \in \mathcal{C}_{n,a}}\Delta\tau_{n,a,\chi} = 0.$$

This identity says only that the state occurrence coordinate returns with the closed state path. It does **not** count how many times the closure recurs, and it does not determine whether the two opposed legs are realized equally often. Closure recurrence is a separate count relation introduced in Section 3.7.

#### 3.6.6 Reciprocal and Nonreciprocal Occurrence Realization

Define the directional occurrence-count efficiency of the completed closure as

$$\eta_{n,a,\mathcal{C}} = \frac{\nu_{n,a,L}}{\nu_{n,a,H}}.$$

Choose the orientation such that

$$0 < \eta_{n,a,\mathcal{C}} \leq 1.$$

Define the logarithmic opposed-leg occurrence difference

$$\Delta\tau_{n,a,\mathcal{C}} \equiv \tau_{n,a,L} - \tau_{n,a,H} = \ln \eta_{n,a,\mathcal{C}}.$$

Reciprocal occurrence realization satisfies

$$\eta_{n,a,\mathcal{C}} = 1,$$

or equivalently,

$$\nu_{n,a,L} = \nu_{n,a,H}$$

and

$$\Delta\tau_{n,a,\mathcal{C}} = 0.$$

Nonreciprocal occurrence realization satisfies

$$0 < \eta_{n,a,\mathcal{C}} < 1,$$

or equivalently,

$$\nu_{n,a,L} < \nu_{n,a,H}$$

and

$$\Delta\tau_{n,a,\mathcal{C}} < 0.$$

This inequality does not mean that occurrence count has been destroyed. It states that the two opposed legs of the completed closure realize occurrence count with unequal directional efficiency. Reversibility of occurrence realization, state-occurrence closure, and recurrence frequency are therefore distinct relations.

A closure can have

$$\Delta P_{n,a,\mathcal{C}} \neq 0$$

while

$$\eta_{n,a,\mathcal{C}} = 1,$$

or it can have

$$\Delta P_{n,a,\mathcal{C}} \neq 0$$

and

$$0 < \eta_{n,a,\mathcal{C}} < 1.$$

Asymmetric enclosing organization does not by itself mathematically require nonreciprocal occurrence realization. That additional relation is specified by the realization postulates.

#### 3.6.7 Occurrence-Count Loss

For the chosen orientation, define the logarithmic occurrence-count loss as

$$L_{\tau,n,a,\mathcal{C}} = - \ln \eta_{n,a,\mathcal{C}}.$$

Using the opposed-leg occurrence difference,

$$\boxed{L_{\tau,n,a,\mathcal{C}} = - \Delta\tau_{n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right).}$$

Because

$$0 < \eta_{n,a,\mathcal{C}} \leq 1,$$

it follows that

$$L_{\tau,n,a,\mathcal{C}} \geq 0.$$

Hence,

$$L_{\tau,n,a,\mathcal{C}} = 0 \Leftrightarrow \eta_{n,a,\mathcal{C}} = 1,$$

while

$$L_{\tau,n,a,\mathcal{C}} > 0 \Leftrightarrow 0 < \eta_{n,a,\mathcal{C}} < 1.$$

Occurrence-count loss is therefore not a primitive destruction process. It is the logarithmic consequence of unequal directional occurrence-count efficiency around a completed closure. Native multiplicity can close exactly,

$$\Delta S_{n,a,\mathcal{C}} = 0,$$

while the realized opposed-leg occurrence relation remains nonreciprocal,

$$L_{\tau,n,a,\mathcal{C}} > 0.$$

#### 3.6.8 Finite-Count Realization of Directional Efficiency

Finite counts provide a minimal candidate realization of this nonreciprocity. Consider a binary local realization with finite positive counts

$$N_{i} > 0,\quad\quad N_{k} > 0.$$

Define the opposed finite-count realization factors

$$\epsilon_{H} = \frac{N_{i}}{N_{k} + 1},$$

and

$$\epsilon_{L} = \frac{N_{k}}{N_{i} + 1}.$$

Their product is

$$\epsilon_{H}\epsilon_{L} = \frac{N_{i}N_{k}}{\left( N_{i} + 1 \right)\left( N_{k} + 1 \right)}.$$

For finite positive counts,

$$0 < \epsilon_{H}\epsilon_{L} < 1.$$

This inequality is an exact finite-count result. The two factors are opposed branch factors. They are not an edge and its exact inverse. If the second factor were the exact inverse of the first,

$$\epsilon_{H}^{-1} = \frac{N_{k} + 1}{N_{i}},$$

then

$$\epsilon_{H}\epsilon_{H}^{-1} = 1.$$

The opposed finite-count construction instead gives

$$\epsilon_{H}\epsilon_{L} < 1.$$

R²D makes the additional realization postulate

$$\eta_{n,a,\mathcal{C}} = \epsilon_{H}\epsilon_{L}.$$

Therefore,

$$\eta_{n,a,\mathcal{C}} = \frac{N_{i}N_{k}}{\left( N_{i} + 1 \right)\left( N_{k} + 1 \right)}.$$

The corresponding occurrence-count loss is then

$$L_{\tau,n,g,\mathcal{C}} = \ln\left\lbrack \frac{\left( N_{i} + 1 \right)\left( N_{k} + 1 \right)}{N_{i}N_{k}} \right\rbrack.$$

The logical distinction is important:

$$0 < \epsilon_{H}\epsilon_{L} < 1$$

is derived from finite counting. The identification

$$\eta_{n,a,\mathcal{C}} = \epsilon_{H}\epsilon_{L}$$

is an R²D realization postulate. No destruction of multiplicity, occurrence, or direction is assumed.

#### 3.6.9 What Closes and What Need Not Close

A completed asymmetric closure therefore contains several distinct count relations. Native possible multiplicity closes exactly:

$$\Delta S_{n,a,\mathcal{C}} = 0.$$

Enclosing possibility need not close:

$$\Delta P_{n,a,\mathcal{C}} \neq 0$$

in general.

Retention need not equal enclosing possibility:

$$\Delta R_{n,a,\mathcal{C}} \neq \Delta P_{n,a,\mathcal{C}}$$

in general.

Thus closure asymmetry may remain:

$$\Delta A_{n,a,\mathcal{C}} \neq 0.$$

And occurrence realization need not be reciprocal:

$$0 < \eta_{n,a,\mathcal{C}} < 1.$$

These are different statements. They should not be collapsed into one notion of irreversibility. Exact native multiplicity closure describes possible-count return. Closure asymmetry describes the enclosing possibility-retention relation. Opposed-leg efficiency describes directional occurrence reciprocity. The number of times the completed closure recurs is a fourth and separate count relation introduced next.

Nothing in this section requires count destruction or bottom-up export. The relation between nonreciprocal occurrence realization and enclosing nondirectional background is a separate R2D postulate developed later in the Second Law of Recursive Counting.

### 3.7 Recurrence Count and Across-Boundary Recurrence Ratio

Occurrence and recurrence are different count relations.

The state occurrence count

$$\nu_{n,i}$$

counts realized instances classified as macrostate $i$ within a specified finite realization domain. Its logarithmic coordinate

$$\tau_{n,i} = \ln \nu_{n,i}$$

therefore describes relative occurrence structure among states. Likewise, $\nu_{n,a,H}$ and $\nu_{n,a,L}$ count completed realizations of the two opposed legs of one closure relation.

Neither quantity specifies how frequently the complete closure itself recurs relative to an enclosing occurrence.

To define that relation, choose a finite **recurrence-comparison domain** $\mathcal{D} _ {R}$ in which completed recurrences at adjacent boundaries are jointly counted. Let

$$N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)$$

be the number of completed recurrences of representative peer closure $\mathcal{C} _ {n,a}$, and let

$$N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)$$

be the number of completed realizations of the corresponding enclosing transition class $\chi_{n + 1}$ within the same comparison domain.

These are whole-recurrence counts. They are distinct from the state occurrence counts $\nu_{n,i}$ and from the opposed-leg counts $\nu_{n,a,H}$ and $\nu_{n,a,L}$.

For

$$N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) > 0,$$

define the adjacent recurrence ratio

$$\boxed{\rho_{n + 1 \mid n,a} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)}.}$$

The ratio asks:

**How many enclosing recurrences are realized per completed recurrence of the representative local closure?**

The denominator counts completions at peer $a$. Even when every peer is equivalent, counting completions across all peers answers a different question.

No physical time interval is assumed. $\mathcal{D} _ {R}$ is a count domain. If the comparison domain is enlarged while the same stationary recurrence relation is preserved, numerator and denominator scale together and $\rho_{n + 1 \mid n,a}$ is unchanged.

The logarithmic recurrence scaling is

$$\gamma_{n + 1 \mid n,a} = \ln \rho_{n + 1 \mid n,a}$$

for $\rho_{n + 1 \mid n,a} > 0$.

A zero recurrence ratio,

$$\rho_{n + 1 \mid n,a} = 0,$$

means that the local closure can recur while the corresponding enclosing transition does not recur within the comparison domain. This is permitted. In particular, it is distinct from $\Delta\tau = 0$, which only states equality of relative state or leg occurrence counts.

The recurrence ratio is the count relation later available for a physical rate mapping. Part I does not yet identify $\mathcal{D} _ {R}$ with elapsed time and does not assign units of inverse time to $\rho$.

### 3.8 Recursive Carry

Recursive carry is the change in count meaning that occurs when one recursively organized realization is read from adjacent boundaries. It is not a process by which subordinate closures accumulate to create an enclosing occurrence. The causal relation has the opposite orientation.

An enclosing occurrence defines which joint peer realizations are compatible with it. Those compatible peer realizations provide its locally readable expression. When a completed peer realization is subsequently read from the enclosing boundary, its peer-specific path no longer retains the same count identity.

R²D calls that boundary-relative reclassification **recursive carry**. Thus, recursive carry must be distinguished from causal realization.

#### 3.8.1 The Enclosing Occurrence Defines Compatible Peer Closures

Consider a readable enclosing transition at $B_{n + 1}$,

$$\chi_{n + 1}:j \rightarrow k.$$

Let

$$\chi_{n + 1}^{(r)}$$

denote one realized occurrence associated with that transition. The peer subordinate boundaries are

$$\left\lbrace B_{n,a} \right\rbrace_{a \in I_{n}}.$$

At each peer boundary, the enclosing occurrence may be locally readable through a completed closure

$$\mathcal{C}_{n,a}.$$

The enclosing occurrence defines the set of jointly compatible peer closures:

$$\mathfrak{D}_{n + 1,\chi} = \left\lbrace\left( \mathcal{C}_{n,a} \right)_{a \in I_{n}}:\left( \mathcal{C}_{n,a} \right)_{a \in I_{n}}\text{~}\text{is~jointly~compatible~with}\text{~}\chi_{n + 1}^{(r)} \right\rbrace.$$

Therefore,

$$\chi_{n + 1}^{(r)} \Longrightarrow \left( \mathcal{C}_{n,a} \right)_{a \in I_{n}} \in \mathfrak{D}_{n + 1,\chi}.$$

This is the causal realization relation. The enclosing occurrence defines which combinations of peer closures are compatible with its realization. The peer closures do not independently combine to generate that occurrence. Thus, the whole defines its compatible local realizations.

One member of $\mathfrak{D} _ {n + 1,\chi}$ specifies one compatible joint realization. If a peer completes several closures, its entry can record the entire succession. The joint realization retains whatever order or simultaneity the enclosing comparison distinguishes. Counting the members of $\mathfrak{D} _ {n + 1,\chi}$ tells us how many joint realizations are possible. To count completed closures we must know which realization occurred and what it contained.

The subordinate peer structures remain necessary. They determine how the enclosing occurrence is locally realized. They do not determine why that enclosing occurrence exists or why one enclosing direction is favored. The causal distinction is therefore

$$\text{enclosing~occurrence} \Longrightarrow \text{compatible~local~realization}.$$

#### 3.8.2 Recursive Carry Is Boundary-Relative Reclassification

Now select one compatible peer $a$. Relative to $B_{n}$, the realization is readable as a completed local macrostate closure:

$$\mathcal{C}_{n,a}.$$

For example,

$$\mathcal{C}_{n,a}:i \rightarrow k \rightarrow i.$$

The local states, peer-source identity, and internal path are readable relative to $B_{n}$. From $B_{n + 1}$, however, those same labels do not remain readable as the same macrostate path. The completed local realization is instead classified according to the enclosing occurrence to which it belongs.

R²D denotes this reclassification by

$\mathcal{C} _ {n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$.

This arrow is not causal. It does not mean

$$\mathcal{C}_{n,a} \Longrightarrow \chi_{n + 1}^{(r)}.$$

The causal relation is instead

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,a}.$$

Thus, the two relations are causal realization:

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,a}$$

and recursive carry:

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$$

The opposite orientations do not describe two opposed causal flows. They answer different questions.

The causal arrow asks: **Which local realizations are compatible with this enclosing occurrence?**

The carry arrow asks: **How is this completed local realization classified when the count boundary changes?**

Recursive carry therefore changes count identity without reversing causal orientation.

#### 3.8.3 Recursive Carry Is Not Persistence of the Same State

Recursive carry should not be interpreted as movement of one unchanged object from $B_{n}$ into $B_{n + 1}$. A local closure

$$\mathcal{C}_{n,a}$$

is defined through the macrostate distinctions readable at $B_{n}$. The enclosing occurrence

$$\chi_{n + 1}^{(r)}$$

belongs to a different count domain with different readable states and transitions. Therefore,

$$\mathcal{C}_{n,a} \not\equiv \chi_{n + 1}^{(r)}$$

as boundary-defined count objects. Recursive carry instead states that they are two boundary-specific readings of one recursively organized realization relation. Thus, local state identity is replaced, and recursive relation remains consequential.

This is stronger than ordinary coarse graining. The subordinate path is not merely hidden while remaining the primitive state of the enclosing description. The count boundary has changed, and with it the classification of the realized relation. A peer closure is therefore more precisely described as the subordinate reading of an enclosed occurrence.

Recursive carry reclassifies that subordinate reading according to the enclosing occurrence to which it belongs.

#### 3.8.4 One Enclosing Occurrence Can Have Multiple Compatible Peer Realizations

One enclosing occurrence generally organizes more than one peer boundary. Thus,

$$\chi_{n + 1}^{(r)} \Longrightarrow \left( \mathcal{C}_{n,a} \right)_{a \in I_{n}} \in \mathfrak{D}_{n + 1,\chi}.$$

For any selected peer $a$,

$$\mathcal{C}_{n,a} \in {{pr}_{a}\mathfrak{D}}_{n + 1,\chi},$$

where

$${pr}_{a}$$

denotes projection of the compatible joint closure relation onto peer $a$. The local closure at $B_{n}$ is therefore one peer-specific realization compatible with the same enclosing occurrence. If the peer boundaries are equivalent under the enclosing compatibility relation, multiple peers can provide equivalent local readings:

$$\mathcal{C}_{n,a} \sim_{n + 1}\mathcal{C}_{n,b}.$$

In that case, one peer $a$ may be selected as a representative peer. Thus,

$$\mathcal{C}_{n,a} = \text{one~representative~local~realization~of~}\chi_{n + 1}^{(r)}.$$

The representative peer is not obtained by averaging the effects of all peers. Nor does the representative peer alone generate the enclosing occurrence. Its role follows from equivalence under the common enclosing compatibility relation. When peer closures are not equivalent, the peer index must remain explicit. No representative-peer reduction is then assumed.

#### 3.8.5 Recursive Carry Is Generally Many-to-One

Different locally readable closures may be classified as realizations of the same enclosing occurrence. Suppose

$$\mathcal{C}_{n,a} \neq \mathcal{C}_{n,b},$$

but

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$$

and

$$\mathcal{C}_{n,b}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.$$

The enclosing label alone does not distinguish the two local readings. In this case,

$$\left| \kappa_{n}^{-1}\left( \chi_{n + 1}^{(r)} \right) \right| > 1.$$

The two local readings may belong to one joint realization or to different permissible realizations. The enclosing compatibility decides which. The number of readings carried to one label alone cannot tell us how often either closure recurred.

A local path remains definable where it was readable. To decide whether we can dispense with its identity at the next boundary, ask what that boundary must still distinguish. If two paths carry the same label but permit different continuations, the label alone cannot decide which continuation is permissible. When the comparison also counts ways of continuing, the multiplicity of each continuation must agree across the paths identified by the label. Addenda 170 (§170.5) and 171 (§171.7) illustrate the distinction.

#### 3.8.6 The Carry Symbol Denotes Reclassification, Not Dynamics

Throughout Part I,

$$\overset{\kappa_{n}}{\mapsto}$$

denotes recursive reclassification under a change from $B_{n}$ to $B_{n + 1}$. It should not be interpreted as a dynamical evolution operator acting on one persistent state space. For a completed local closure,

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$$

means that the locally readable realization has enclosing occurrence meaning when read from $B_{n + 1}$. For a relation among compatible local realizations,

$$\mathcal{R}_{n}\overset{\kappa_{n}}{\mapsto}\mathcal{R}_{n + 1}$$

means that the relational organization has a corresponding enclosing classification after the boundary changes. Thus $\overset{\kappa_{n}}{\mapsto}$ denotes the **operation of recursive reclassification**, not a causal interaction between adjacent scales. The common meaning is change in count meaning under change of boundary.

#### 3.8.7 Recursive Carry and Irreversibility Are Different Relations

Recursive carry does not require occurrence realization around the local closure to be reciprocal. As shown in §§3.6.3 and 3.6.7, a completed local closure may satisfy

$$\Delta S_{n,a,\mathcal{C}} = 0$$

while

$$L_{\tau,n,a,\mathcal{C}} > 0.$$

That nonreciprocity does not redefine recursive carry. Recursive carry asks how a completed local realization is classified from the enclosing boundary. Occurrence-count loss asks whether the opposed legs of that local realization have equal directional efficiency.

These are separate questions. Recursive carry is a cross-boundary reclassification. Occurrence count loss is a local directional nonreciprocity.

There is therefore no primitive "surviving fraction" that must first be selected before recursive carry can occur. Nor does recursive carry divide realization into an upward directed channel and an upward background channel. The relation between occurrence-count loss at the representative peer boundary and nondirectional background at the enclosing boundary is a separate R²D postulate:

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

That relation belongs to the Second Law of Recursive Counting developed below. It is not part of the definition of recursive carry.

#### 3.8.8 The Recursive Architecture

For every nonterminal boundary, the architecture can therefore be summarized by two complementary relations. Causally,

$$\chi_{n + 1}^{(r)} \Longrightarrow \left( \mathcal{C}_{n,a} \right)_{a \in I_{n}} \in \mathfrak{D}_{n + 1,\chi}.$$

Under change of count boundary,

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$$

These equations are not a causal cycle. They are two readings of one recursive relation. The first expresses **enclosing definition of compatible local realization**. The second expresses **boundary-relative reclassification of that completed realization**. Thus, the whole defines its compatible realizations. Recursive carry changes how that realization is counted across boundaries.

This is the recursive architecture required by the R²D law.

### 3.9 The R²D Law

Recursive carry establishes that one recursively organized occurrence can have different readable forms at adjacent boundaries.

At the enclosing boundary $B_{n + 1}$, the occurrence is readable through an enclosing transition

$$\chi_{n + 1}:j \rightarrow k.$$

At a compatible peer boundary $B_{n,a}$, the same recursively organized relation is locally realized through completed recurrences of

$$\mathcal{C}_{n,a}.$$

The causal relation is

$$\chi_{n + 1}^{(r)} \Rightarrow \mathcal{C}_{n,a}.$$

Recursive carry gives the complementary boundary-relative reading:

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.$$

These relations specify compatibility and reclassification. They do not require a one-to-one equality between the number of local closure recurrences and the number of enclosing transition recurrences in a larger comparison domain. Their relative recurrence is counted separately by $\rho_{n + 1 \mid n,a}$.

#### 3.9.1 Representative-Peer Recurrence

Consider one representative peer closure

$$\mathcal{C}_{n,a}.$$

Its accumulated enclosing-defined possibility is

$$\Delta P_{n,a,\mathcal{C}},$$

its accumulated retention is

$$\Delta R_{n,a,\mathcal{C}},$$

and its net closure asymmetry is

$$\Delta A_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}} - \Delta R_{n,a,\mathcal{C}}.$$

Within a fixed representative closure relation and recurrence-comparison domain $\mathcal{D} _ {R}$, let

$$N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)$$

count completed local recurrences. The recurrence-weighted local asymmetry is therefore

$$\Delta A_{n,a,\mathcal{C}}\  N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right).$$

This is not energy, power, or elapsed time. It is a dimensionless count relation: closure asymmetry per local recurrence multiplied by the number of local recurrences in the comparison domain.

#### 3.9.2 Enclosing Recurrence

At $B_{n + 1}$, the same recursively organized relation is read through enclosing distinguishability

$$\lambda_{n + 1}$$

and total enclosing constraint

$$C_{n + 1} \geq 0.$$

The constrained distinguishability per enclosing recurrence is

$$C_{n + 1}\lambda_{n + 1}.$$

Let

$$N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)$$

count completed recurrences of the enclosing transition class within the same recurrence-comparison domain. The recurrence-weighted enclosing constrained distinguishability is

$$C_{n + 1}\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right).$$

#### 3.9.3 The R²D Law

R²D postulates equality of these two boundary-specific recurrence-weighted readings:

$$\boxed{\Delta A_{n,a,\mathcal{C}}\  N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = C_{n + 1}\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right).}$$

Using the adjacent recurrence ratio

$$\rho_{n + 1 \mid n,a} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right)},$$

the law may be written more compactly as

$$\boxed{\Delta A_{n,a,\mathcal{C}} = C_{n + 1}\lambda_{n + 1}\rho_{n + 1 \mid n,a}.}$$

Using

$$\Delta A_{n,a,\mathcal{C}} = \Delta P_{n,a,\mathcal{C}} - \Delta R_{n,a,\mathcal{C}},$$

this becomes

$$\boxed{\Delta P_{n,a,\mathcal{C}} - \Delta R_{n,a,\mathcal{C}} = C_{n + 1}\lambda_{n + 1}\rho_{n + 1 \mid n,a}.}$$

This is the **R**²**D law**.

Its causal interpretation must be stated carefully. The law does not mean

$$\mathcal{C}_{n,a} \Rightarrow \chi_{n + 1}^{(r)}.$$

The local closure does not generate the enclosing occurrence. The causal relation remains

$$\chi_{n + 1}^{(r)} \Rightarrow \mathcal{C}_{n,a}.$$

The equality states that, over one common recurrence-comparison domain, the local asymmetry realized through representative closure recurrence and the enclosing constrained distinguishability read through enclosing recurrence possess one invariant recursive count relation.

The left side asks: **How much enclosing-defined asymmetry is realized per recurrence of the compatible local closure?**

The right side asks: **How much constrained distinguishability is read per enclosing recurrence, and how frequently does that recurrence occur relative to the local closure?**

The equality is an invariant relation between boundary-specific readings, not a causal arrow between them.

#### 3.9.4 Why One Representative Peer Appears in the Law

One enclosing occurrence may be realized compatibly across many peer boundaries:

$$\chi_{n + 1}^{(r)} \Rightarrow \left( \mathcal{C}_{n,a} \right)_{a \in I_{n}} \in \mathfrak{D}_{n + 1,\chi}.$$

If peers $a$ and $b$ are equivalent under the enclosing compatibility relation associated with the same enclosing transition class, either may serve as a representative local realization. Applying the R2D law gives

$$\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = C_{n + 1}\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right),$$

and

$$\Delta A_{n,b,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,b} \right) = C_{n + 1}\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right).$$

Therefore,

$$\boxed{\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = \Delta A_{n,b,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,b} \right).}$$

Equivalently, when the recurrence ratios are positive,

$$\frac{\Delta A_{n,a,\mathcal{C}}}{\rho_{n + 1 \mid n,a}} = \frac{\Delta A_{n,b,\mathcal{C}}}{\rho_{n + 1 \mid n,b}} = C_{n + 1}\lambda_{n + 1}.$$

The representative peer does not stand in for the other peers because their causal contributions have been averaged. It stands in for them because they occupy the same compatibility class relative to the enclosing occurrence. If peer closures are not equivalent under the relevant enclosing relation, the peer index must remain explicit.

#### 3.9.5 Productive and Background-Associated Constraint

The enclosing constraint may be decomposed into two components:

$$C_{n + 1} = C_{n + 1}^{out} + C_{n + 1}^{\Phi}.$$

The productive component

$$C_{n + 1}^{out}$$

is the component that defines local retention at Bₙ and whose enclosing realization remains readable as distinguishable output. The background-associated component

$$C_{n + 1}^{\Phi}$$

contributes to the same enclosing occurrence but does not enter local retention. Its associated realization is read as background. The two components are not separate transitions or separate occurrence pathways.

The R2D law therefore becomes

$$\boxed{\Delta A_{n,a,\mathcal{C}} = \left( C_{n + 1}^{out} + C_{n + 1}^{\Phi} \right)\lambda_{n + 1}\rho_{n + 1 \mid n,a}.}$$

Or, in recurrence-count form,

$$\boxed{\Delta A_{n,a,\mathcal{C}}N_{\mathcal{D}_{R}}\left( \mathcal{C}_{n,a} \right) = \left( C_{n + 1}^{out} + C_{n + 1}^{\Phi} \right)\lambda_{n + 1}N_{\mathcal{D}_{R}}\left( \chi_{n + 1} \right).}$$

The productive term is read as retained distinguishable output:

$$C_{n + 1}^{out}\lambda_{n + 1} \leftrightarrow \text{retained distinguishable output},$$

while

$$C_{n + 1}^{\Phi}\lambda_{n + 1} \leftrightarrow \text{background-associated realization}.$$

The R2D law does **not** separately postulate a quantitative identity between

$$C_{n + 1}^{\Phi}\lambda_{n + 1}$$

and the background increment

$$\delta_{\mathcal{C}}\Phi_{n + 1}.$$

The Second Law separately postulates

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

Thus the two postulates remain distinct:

**R**²**D law:** local recurrence-weighted asymmetry ↔

enclosing recurrence-weighted constrained distinguishability.

**Second Law:** local opposed-leg occurrence nonreciprocity ↔

enclosing background increment.

#### 3.9.6 The Meaning of the R²D Law

The R²D law can therefore be summarized without implying bottom-up causation. Causally,

$$\chi_{n + 1}^{(r)} \Rightarrow \mathcal{C}_{n,a}.$$

Under change of boundary,

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}.$$

Recursively,

$$\Delta A_{n,a,\mathcal{C}} = C_{n + 1}\lambda_{n + 1}\rho_{n + 1 \mid n,a}.$$

The three statements answer three different questions. The causal relation states which local realization belongs to the enclosing occurrence. Recursive carry states how the completed local realization changes count meaning when the boundary changes. The R2D law states how recurrence-weighted realization is related between the two boundaries.

Part I assigns no physical time unit to $\rho$. A later domain-specific mapping may read the same recurrence ratio as a ratio of physical rates. That mapping is an empirical burden of the later program, not an assumption of Part I.

### 3.10 The Second Law of Recursive Counting

The second law concerns the realization of occurrence count around closure. A completed closure contains opposed directional legs. The local structural path may return exactly, and the native multiplicity may close exactly, while the two legs realize occurrence count with different directional efficiencies.

Irreversibility therefore does not require destruction of multiplicity, destruction of occurrence, or destruction of direction. It requires **nonreciprocal occurrence-count realization around closure**. The primitive distinction is that exact structural closure does not produce equal directional efficiency of occurrence count.

#### 3.10.1 Background Is Boundary-Relative

Let peer boundaries $a$ and $b$ have background counts

$$b_{n,a} > 0,\quad\quad b_{n,b} > 0,$$

with logarithmic coordinates

$$\Phi_{n,a} = \ln b_{n,a},$$

and

$$\Phi_{n,b} = \ln b_{n,b}.$$

Within each peer boundary, background is common to the local macrostates:

$$\Delta\Phi_{n,a,i \rightarrow k} = 0.$$

Background therefore does not independently select a local macrostate. But the two peer backgrounds can be distinguishable from the enclosing boundary. Define the enclosing comparison

$$\Delta\Phi_{n + 1 \mid n,a:b} = \Phi_{n,a} - \Phi_{n,b} = \ln\left( \frac{b_{n,a}}{b_{n,b}} \right).$$

If

$$\Delta\Phi_{n + 1 \mid n,a:b} \neq 0,$$

then the enclosing boundary reads a distinguishable relation between the two subordinate backgrounds. The individual quantities remain background locally. Their difference is an enclosing distinction. If

$$\Delta\Phi_{n + 1 \mid n,a:b} = 0,$$

then the two backgrounds are indistinguishable from that enclosing boundary. Thus, background is nondirectional only relative to the boundary at which it is background.

#### 3.10.2 Directional Efficiency of Occurrence Count

Consider one representative peer closure

$$\mathcal{C}_{n,a}$$

with two opposed legs, labeled H and L. Let

$$\nu_{n,a,H}$$

be the occurrence count associated with one leg and

$$\nu_{n,a,L}$$

the occurrence count associated with completion of the opposed return leg. Define the net directional occurrence-count efficiency of the completed closure as

$$\eta_{n,a,\mathcal{C}} = \frac{\nu_{n,a,L}}{\nu_{n,a,H}}.$$

For reciprocal occurrence realization,

$$\eta_{n,a,\mathcal{C}} = 1.$$

Equivalently,

$$\nu_{n,a,L} = \nu_{n,a,H}.$$

For an irreversible closure, choose the orientation such that the return leg has lower directional count efficiency:

$$\nu_{n,a,L} < \nu_{n,a,H}.$$

Then

$$0 < \eta_{n,a,\mathcal{C}} < 1.$$

This does not mean that occurrence count has been destroyed. It means that the opposed legs of the closure realize occurrence count with unequal directional efficiency.

#### 3.10.3 Occurrence-Count Loss

Define the logarithmic occurrence-count loss around the representative closure as

$$L_{\tau,n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right).$$

Using the directional efficiency,

$$L_{\tau,n,a,\mathcal{C}} = - {\ln\eta}_{n,a,\mathcal{C}}.$$

For reciprocal occurrence closure,

$$L_{\tau,n,a,\mathcal{C}} = 0.$$

For irreversible occurrence closure,

$$L_{\tau,n,a,\mathcal{C}} > 0.$$

Occurrence-count loss is therefore not annihilation of count. It is the logarithmic count deficit produced because the two legs of the cycle realize occurrence count with unequal directional efficiency. The native multiplicity nevertheless closes exactly:

$$\Delta S_{n,a,\mathcal{C}} = 0.$$

Thus, an irreversible closure may satisfy simultaneously

$$\Delta S_{n,a,\mathcal{C}} = 0,$$

and

$$L_{\tau,n,a,\mathcal{C}} > 0.$$

Possible multiplicity closes. Occurrence-count realization is nonreciprocal.

#### 3.10.4 Occurrence-Count Loss and Enclosing Background

Let

b~n+1~^-^

and

b~n+1~^+^

denote the enclosing background counts before and after the realization relation associated with the representative closure.

Define the logarithmic background increment

δ~C~ Φ~n+1~ = ln(b~n+1~^+^/b~n+1~^-^).

R²D postulates that the occurrence-count loss read around the representative peer closure and the enclosing background increment are two boundary-specific readings of the same recursively realized occurrence relation:

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

Equivalently,

$$\delta_{\mathcal{C}}\Phi_{n + 1} = - \Delta\tau_{n,a,\mathcal{C}}.$$

This relation equates logarithmic count coordinates. It does not assert arithmetic equality between raw occurrence counts and raw background counts. It also does not describe a bottom-up transfer in which local count loss creates the enclosing background. The causal organization remains enclosing-to-subordinate.

The two quantities are different boundary-specific readings:

$$\begin{aligned}
B_{n,a}: & \quad\text{nonreciprocal~occurrence-count~realization}, \\
B_{n + 1}: & \quad\text{background~increment}.
\end{aligned}$$

Recursive carry relates these readings without reversing their causal ordering.

#### 3.10.5 Productive and Dissipative Realization

The enclosing occurrence may be realized against the total constraint

$$C_{n + 1} = C_{n + 1}^{out} + C_{n + 1}^{\Phi}.$$

The productive component is read as retained distinguishable output:

$$C_{n + 1}^{out}\lambda_{n + 1}.$$

The dissipative component is read after realization as part of the enclosing background:

$$C_{n + 1}^{\Phi}\lambda_{n + 1}.$$

Thus,

$$C_{n + 1}^{out}\lambda_{n + 1}\mspace{6mu} \longleftrightarrow \mspace{6mu}\text{retained~distinguishability}$$

while

$$C_{n + 1}^{\Phi}\lambda_{n + 1}\mspace{6mu} \longleftrightarrow \mspace{6mu}\text{background~realization}.$$

The productive component is also the component that defines local retention at Bₙ; the background-associated component does not enter that retention. The two components do not define separate occurrence pathways. They partition how the same enclosing distinguishable realization is read. The local occurrence-count loss

$$L_{\tau,n,a,\mathcal{C}}$$

describes the unequal directional efficiency of the representative closure. The enclosing background increment

$$\delta_{\mathcal{C}}\Phi_{n + 1}$$

describes the corresponding nondirectional background reading at the enclosing boundary. No primitive category of count destruction or directional destruction is required.

#### 3.10.6 A Passive Closure Does Not Cause Irreversibility

A turbine-like closure is a local realization of an enclosing occurrence. It does not create the enclosing relation that organizes it. The closure may retain part of that enclosing realization as distinguishable output. If the opposed legs realize occurrence count reciprocally,

$$\eta_{n,a,\mathcal{C}} = 1,$$

then

$$L_{\tau,n,a,\mathcal{C}} = 0.$$

If the opposed legs have unequal directional efficiency,

$$\eta_{n,a,\mathcal{C}} < 1,$$

then

$$L_{\tau,n,a,\mathcal{C}} > 0.$$

The presence of productive output does not define whether the closure is irreversible.

In particular,

$$C_{n + 1}^{out} = 0$$

does not require

$$L_{\tau,n,a,\mathcal{C}} = 0.$$

A realization may therefore have positive occurrence-count loss even when no productive distinguishable output is retained. The passive closure determines how the enclosing occurrence is locally realized. It does not supply the causal direction of the occurrence.

#### 3.10.7 The Second Law

The second law of recursive counting can therefore be stated:

**When the opposed legs of a completed closure realize occurrence count with unequal directional efficiency, the resulting logarithmic occurrence-count loss at a representative peer boundary is read at the enclosing boundary as an increment in nondirectional background.**

Formally,

$$L_{\tau,n,a,\mathcal{C}} = \ln\left( \frac{\nu_{n,a,H}}{\nu_{n,a,L}} \right) = \delta_{\mathcal{C}}\Phi_{n + 1} \geq 0.$$

The primitive second-law relations are therefore

$$\Delta S_{n,a,\mathcal{C}} = 0,$$

and

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

These describe three boundary-specific count relations. The first describes exact closure of native possible multiplicity. The second describes the net occurrence-coordinate consequence of unequal directional efficiency between the two legs of the closure. The third describes the corresponding enclosing background increment.

The R²D law relates the enclosing occurrence to the geometry of its representative peer realization.

The second law states the complementary condition. Unequal directional occurrence-count efficiency is related to the enclosing background increment.

Nothing is destroyed. The primitive irreversible quantity is **occurrence-count loss**, defined by the difference in directional efficiency with which the two opposed legs of a closure realize the enclosing occurrence.

## 4.0 Principles

---
r2d_id: "canon-p1-4.0"
section_title: "Part I — 4.0 Principles"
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
pdf_page_start: 90
pdf_page_end: 100
semantic_amendment: "none"
review_status: "authoritative"
---

### 4.1 Principle -- The Hidden Structure

Science ordinarily uses mathematics to describe physical structure. Physics assigns numbers and units to objects and fields occupying coordinates such as space and time. Chemistry assigns numbers and units to chemical states and their occupancies. Biology assigns numbers and units to biological structures and their transformations. In these descriptions, the mathematics and the objects described by the mathematics are conceptually distinct.

R²D begins one level deeper.

Recursive multiplicity is not a physical object that mathematics describes. **Multiplicity is the primitive mathematical structure by which distinguishable objects, states, and relations are defined.** For macrostate $i$ at boundary $B_{n}$,

$$W_{n,i}$$

is not a measured property assigned to an independently existing state. The multiplicity defines the possible-count structure by which that state is distinguishable in the first place. Its logarithm,

$$S_{n,i} = \ln W_{n,i},$$

is an additive coordinate of that primitive mathematical structure.

Occurrence and occupancy are different. They are realized counts within the structure defined by multiplicity:

$$W \rightarrow \text{possible~structure},\nu \rightarrow \text{realized~occurrence},c \rightarrow \text{realized~occupancy}.$$

The R²D law therefore contains neither $W$ nor $S$ as an additional physical term. The law is already a relation **formed within recursive multiplicity structure**. Multiplicity defines the landscapes, the compatible possibilities, the distinctions, and the recursive relations within which the quantities appearing in the law have meaning.

In conventional scientific description, mathematics describes physical structure.

In R²D, mathematics is the physical structure itself.

Mathematics is therefore not merely the language used to describe the primitive R²D universe. **Recursive multiplicity is the primitive structure being realized.**

This is why multiplicity can remain hidden from the R²D law while structuring every term within it. Mathematics does not appear as another object inside the relations it defines. The R²D law describes realization within recursive multiplicity; it does not place recursive multiplicity beside its own realized quantities as one more physical variable.

**Recursive multiplicity is the hidden mathematical structure of R²D. Physical quantities are boundary-specific readings of its realization.**

### 4.2 Principle -- Boundary-Indexed Recursive Counting Precedes Spacetime Geometry

If recursive multiplicity is the primitive mathematical structure of R²D, then that structure cannot require a pre-existing spacetime in which to occur. Boundaries, multiplicities, occurrences, occupancies, and closures are defined as count relations before space or time is introduced.

The primitive structure within which occurrences become distinguishable is therefore not spacetime geometry. It is the recursive mathematics of nested, boundary-defined multiplicity landscapes.

Spacetime does not provide a prior linear grid onto which recursive counting is placed. Rather, R²D proposes that spatial and temporal coordinates are later readings of relations already defined within recursive counting.

Continuous mathematics is retained. Calculus provides a continuous representation of sufficiently resolved changes in underlying count relations. Its success does not require primitive count structure itself to be continuously divisible. A continuous coordinate can compress large numbers of unresolved discrete count relations into a readable mathematical description.

The same distinction explains the ubiquity of additive and exponential mathematics. When compatible possibilities jointly compose a larger realization, their multiplicities combine multiplicatively:

$W_{whole} = \prod_{\alpha}W_{\alpha}$.

Their logarithmic coordinates add:

$S_{whole} = \sum_{\alpha}S_{\alpha}$.

Exponentiation reverses this logarithmic reading:

$$W = e^{S}.$$

Thus, logarithms provide additive coordinates for multiplicative count structure, while exponentials recover the multiplicity represented by those coordinates. Neither operation creates the primitive structure. Both are mathematical readings of recursive count.

Physical units are introduced only later, when science assigns spatial, temporal, energetic, mechanical, or other domain-specific coordinates to these dimensionless count relations.

**Spacetime geometry is not the mathematical container of occurrences and occupancies. It is a physical reading of boundary-indexed recursive count. In the later program, spatial coordinates may read distinguishability relations while temporal and rate coordinates may read recurrence relations; neither mapping is assumed in Part I.**

### 4.3 Principle -- Possible Count Precedes Probability

Multiplicity is possible count. Probability is a normalized reading of possible or realized count. R²D possibility P is the logarithmic coordinate of compatible enclosing extension.

Probability is not primitive. It appears only when possible counts are normalized relative to a chosen total:

$p_{n,i} = \frac{W_{n,i}}{\sum_{j}W_{n,j}}$

or, for realized counts,

$p_{n,i}^{obs} = \frac{c_{n,i}}{\sum_{j}c_{n,j}}$.

Normalization does not create possibility. It converts a multiplicity relation into a fractional reading. Thus, possibility is what can be realized. Probability is how possibility can be read. R²D therefore treats probability as an epiphenomenological (EP) projection of boundary-relative multiplicity, not as a primitive cause of occurrence.

### 4.4 Principle -- External Asymmetry and Recursive Causal Agency

Biological systems make recursive causal structure especially readable. Protein structural asymmetry biases the occupancy changes that realize muscle contraction, but the direction of protein asymmetry depends on an enclosing nucleotide relation. Nucleotide asymmetry depends in turn on enclosing proton and metabolic relations. Metabolic asymmetry depends on still larger biological and environmental structures that ultimately include the capture of solar radiation.

At each step, expanding the boundary reveals an enclosing relation under which the subordinate asymmetry is realized.

The subordinate structure therefore answers **how** a change is realized. The enclosing structure answers **why one realization is favored over another**.

The two levels of causal agency are therefore

$$\Delta A_{n,i \rightarrow k} \longrightarrow \Delta G_{n,i \rightarrow k}$$

for the immediate cause of local occupancy bias, and

$$\left( \Delta P_{n,i \rightarrow k},{\Delta R}_{n,i \rightarrow k} \right) \longrightarrow \Delta A_{n,i \rightarrow k}$$

for the recursive origin of that local causal asymmetry.

R²D therefore inverts the usual direction assigned to causal agency. Subordinate occurrence is necessary to realize change, but subordinate occurrence does not determine why one realization is favored over another. Direction is supplied by the enclosing count relation and expressed locally as asymmetry.

**Realization occurs locally. The direction of realization is defined externally.**

Biology is not a special exception to this architecture. It provides a readable example of a primitive recursive relation in which local structure realizes change while the asymmetry directing that realization originates outside the local multiplicity landscape.

### 4.5 Principle -- The Limits of Recursive Counting

The recursively realized hierarchy is bounded below by the smallest distinguishable count boundary,

$$B_{\alpha},$$

and above by the largest presently realized count boundary,

$$B_{\omega}.$$

These two limits have fundamentally different meanings.

At the lower limit, $B_{\alpha}$ defines the primitive distinguishable recurrence from which recursive counting begins. No further subordinate count boundary is required to define this primitive distinction:

$$B_{\alpha - 1}$$

is not defined within the realized hierarchy. The primitive recurrence at $B_{\alpha}$ supplies the count unit from which occurrence can be recursively realized through larger boundaries.

Between the two limits,

$$\alpha < n < \omega,$$

A completed local count acquires enclosing occurrence meaning when the count boundary changes:

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,a}$$

and

$\mathcal{C} _ {n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$.

Thus, intermediate boundaries repeatedly realize the recursive sequence:

$$\text{macrostate~transition} \longrightarrow \text{closure} \longmapsto \text{enclosing~occurrence}.$$

The upper limit is different.

R²D postulates that $B_{\omega}$ is the largest presently realized boundary and that its macrostate path remains open. Let

$$\mathcal{O}_{\omega}:\quad\quad i_{\omega,0} \rightarrow i_{\omega,1} \rightarrow \cdots \rightarrow i_{\omega,m},$$

with

$$i_{\omega,m} \neq i_{\omega,0}.$$

The path has therefore not formed a completed closure:

$$\mathcal{O}_{\omega} \neq \mathcal{C}_{\omega}.$$

Consequently, there is no completed terminal closure available for recursive carry:

$$\mathcal{C}_{\omega}\not\longmapsto\mu_{\omega + 1}.$$

There is therefore no presently realized enclosing boundary $B_{\omega + 1}$ from which the direction of $B_{\omega}$ can be derived in the same way that local asymmetry is derived at nonterminal boundaries.

For every nonterminal boundary $B_{n}$, enclosing compatible multiplicity and productive constraint define the local asymmetry:

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k},$$

with

$${\Delta R}_{n,i \rightarrow k} = C_{n + 1}^{out}\lambda_{n,i \rightarrow k}.$$

The source of local direction can therefore always be followed upward through the recursive hierarchy. That regress terminates at $B_{\omega}$. R²D defines the unresolved asymmetry of the open terminal path as

$$A_{\omega,\mathcal{O}} \neq 0.$$

Unlike local asymmetry at a nonterminal boundary, $A_{\omega,\mathcal{O}}$ is not defined by a still larger realized possibility-retention relation. It is the unresolved asymmetry of terminal nonclosure. The lower and upper limits can therefore be summarized as

$$B_{\alpha} = \text{primitive~distinguishable~recurrence}$$

and

$$B_{\omega} = \text{largest~presently~realized~nonclosure}.$$

The hierarchy between them is

$$B_{\alpha} \longrightarrow \cdots \longrightarrow B_{n} \longrightarrow \cdots \longrightarrow B_{\omega}.$$

Local boundaries close within this hierarchy. The largest presently realized boundary does not.

The nonclosure of $B_{\omega}$ supplies the terminal causal orientation of the recursive hierarchy. Its consequence is expressed downward through the enclosing possibility and constraint relations of subordinate boundaries:

$$A_{\omega,\mathcal{O}} \longrightarrow \left( P_{\omega - 1},R_{\omega - 1} \right) \longrightarrow A_{\omega - 1} \longrightarrow \cdots \longrightarrow \left( P_{n},R_{n} \right) \longrightarrow A_{n}.$$

This does not mean that one unchanged asymmetry is transmitted from scale to scale. Each boundary has its own multiplicity landscape, possibility, constraint, and realized asymmetry. What persists through the hierarchy is the causal direction supplied by enclosing nonclosure.

The upper limit is therefore not a future boundary waiting to come into existence. $B_{\omega}$ is the **presently existing open boundary of recursive realization**. Subordinate boundaries realize repeated closure within that open count domain.

Thus, primitive recurrence begins at $B_{\alpha}$; recursive closure and carry occur between the limits; and global nonclosure remains at $B_{\omega}$. Local closure permits recursive realization, and global nonclosure supplies directionality.

The existence of $B_{\alpha}$ as the lower realized limit, the existence and openness of $B_{\omega}$ as the upper realized limit, and the identification of terminal nonclosure as the source of subordinate directionality are terminal postulates of R²D rather than consequences derived from the intermediate counting laws.

### 4.6 Principle -- Turbines

A turbine is a local closure through which an enclosing occurrence is realized. It does not generate the directional relation under which it operates. At boundary $B_{n}$ local closure occurs within the multiplicity landscape

$i \rightarrow k \rightarrow i$.

At every nonterminal boundary $B_{n}$, the enclosing boundary $B_{n + 1}$ defines the compatible multiplicity that provides directionality.

This is analogous to a wind turbine. A pressure difference does not arise because blades rotate. The external pressure relation defines a directional condition under which blade rotation can occur. The turbine supplies a closed local structure through which that enclosing relation can be realized. The blades return to the same position while the enclosing relation remains directionally organized.

The turbine is not a subordinate cause that drives the larger system.

It is a **local realization of an enclosing occurrence**.

### 4.7 Principle -- Whole-System Relations Precede Mechanistic Attribution

R²D arose from a recurring pattern in the history of science. Stable relations describing the behavior of a whole system have repeatedly been discovered prior to attempts at assigning mechanisms to subordinate objects.

Kepler described planetary motion through relations among complete orbits. The orbital relations were empirical properties of the larger system. Newton subsequently described those relations through forces acting between masses. The whole-system regularity came first; attempts at subordinate causal description came later (17).

Carnot described a heat engine as a cyclic system operating between unequal enclosing thermal conditions (18). The working system returned locally while the external difference driving the cycle remained. The primitive architecture was therefore already turbine-like. Subsequent mechanical theories, including those developed by Clausius (19), sought to explain thermal behavior through motions and interactions assigned to subordinate constituents.

A.V. Hill identified the same whole-system architecture in muscle (7). Force, shortening, and heat were related at the scale of the contracting muscle before a molecular mechanism for contraction had been specified. A.F. Huxley attributed these macroscopic relations to subordinate molecular power strokes (20) that have never been observed (29, 30).

The historical sequence is that whole-system relations are subsequently assigned subordinate mechanisms. R²D originated from asking whether these assignments identify the primitive direction of causality.

Our observations of muscle provided the immediate empirical motivation (9--12). Protein switching is required to realize contraction, but the contractile state is not defined by individual protein-switch trajectories. It is realized through the multiplicity of protein-switch states within the larger muscle landscape. The multiplicity structure determines the possible contractile states, while subordinate switching occurrences realize their occupancy.

This suggested the inversion developed formally in R²D. Subordinate occurrence realizes the change. The enclosing landscape defines its direction.

The mechanistic description is therefore not rejected. Newtonian force, molecular heat models, and molecular mechanisms can remain useful descriptions of how subordinate realizations occur. R²D questions the primitive causal source of the enclosing organization.

**R²D treats the whole-system relation not as incomplete phenomenology awaiting a subordinate cause, but as evidence that the causal relation itself may be defined at the enclosing boundary.**

### 4.8 Principle -- Determinism Within Scale and Coherence Across Scale

An enclosing occurrence organizes subordinate realization in two distinguishable ways.

First, it defines which realizations of multiple peer boundaries are jointly compatible. When this compatibility relation remains stable, the peer realizations remain correlated. R²D calls this **determinism**.

Second, the same recursively organized relation can be read from adjacent count boundaries even though the states and transitions through which it is read change classification. R²D calls this **coherence**.

Determinism is therefore a relation among peers within one scale.

Coherence is the persistence of a relation across a change in count boundary.

Both originate in enclosing organization.

**Determinism Within Scale**

Consider peer boundaries

$$\left\lbrace B_{n,a} \right\rbrace_{a \in I_{n}}$$

contained by $B_{n}$. Let one enclosing occurrence be associated with the readable transition

$$\chi_{n + 1}:j \rightarrow k.$$

Boundary $B_{n + 1}$ defines the compatible joint peer closures through which that occurrence can be locally realized:

$$\mathfrak{D}_{n + 1,\chi} = \left\lbrace\left( \mathcal{C}_{n,a} \right)_{a \in I_{n}}:\left( \mathcal{C}_{n,a} \right)_{a \in I_{n}}\text{~}\text{is~jointly~compatible~with}\text{~}\chi_{n + 1}^{(r)} \right\rbrace.$$

Thus,

$\chi_{n + 1}^{(r)} \Longrightarrow \left( \mathcal{C} _ {n,a} \right) _ {a \in I_{n}} \in \mathfrak{D} _ {n + 1,\chi}$.

The peer closures do not independently generate their correlation. Nor must they directly act on one another. Their correlation arises because the same enclosing occurrence defines which combinations of peer realizations are compatible with it.

For two peers $a$ and $b$,

$$\mathcal{C}_{n,a}\not\Longrightarrow\mathcal{C}_{n,b},$$

and

$$\mathcal{C}_{n,b}\not\Longrightarrow\mathcal{C}_{n,a}$$

need not hold as primitive causal relations. Instead,

$$\chi_{n + 1}^{(r)} \Longrightarrow \left( \mathcal{C}_{n,a},\mathcal{C}_{n,b} \right).$$

Their common organization is enclosing. When the enclosing compatibility relation remains stable across repeated occurrences,

$$\mathfrak{D}_{n + 1,\chi}^{(1)} = \mathfrak{D}_{n + 1,\chi}^{(2)} = \cdots,$$

the same classes of peer realizations remain jointly compatible. Persistent enclosing compatibility therefore produces persistent peer correlation.

R²D calls this **determinism**. Stable enclosing compatibility causes stable correlation among peer realization.

A deterministic law is the within-scale reading of this stable enclosing organization. It describes reproducible relations among peer outcomes without requiring those outcomes to be independently primitive causes of one another.

**Peer-Source Degeneracy**

The enclosing boundary need not distinguish which peer supplied a particular local realization. A transition readable at peer boundary $B_{n - 1}$,

$$i \rightarrow k,$$

is a microstate transition relative to $B_{n}$. The local peer label $a$ is readable at $B_{n - 1}$ but not $B_{n}$. Thus, multiple peer realizations can be equivalent relative to the same enclosing occurrence:

$$\mathcal{C}_{n,a} \sim_{n + 1}\mathcal{C}_{n,b}.$$

This source degeneracy is why a representative peer closure can appear in the R²D law. For equivalent peers,

$$\mathcal{C}_{n,g}\text{~}\text{is~one~representative~local~realization~of}\text{~}\chi_{n + 1}^{(r)}.$$

The representative peer does not stand in for the others because their effects have been averaged. It stands in for them because they occupy the same compatibility class relative to the enclosing occurrence.

**Coherence Across Scale**

Coherence concerns a different question. Suppose a relation among peer realizations is readable at scale $B_{n}$. Denote that relation by

$$\mathcal{R}_{n}\left( \mathcal{C}_{n,1},\ldots,\mathcal{C}_{n,m} \right).$$

From the peer boundaries, the constituent closures and their local paths may be readable. From , those same peer-source identities and internal paths are no longer readable as the same objects. Recursive carry reclassifies the completed local realizations according to the enclosing occurrence to which they belong:

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$$

This is not bottom-up causation. It is a change in boundary-relative count meaning. Although the constituent peer identities are replaced, a relation expressed through those realizations may remain well defined in the enclosing occurrence. If

$$\mathcal{R}_{n}\left( \mathcal{C}_{n,1},\ldots,\mathcal{C}_{n,m} \right)$$

has a corresponding enclosing reading

$$\mathcal{R}_{n + 1}\left( \chi_{n + 1}^{(r)} \right),$$

such that the relational organization is preserved under the change in count boundary, then R²D calls the relation **coherent**. Schematically,

$$\mathcal{R}_{n}\left( \mathcal{C}_{n,1},\ldots,\mathcal{C}_{n,m} \right)\overset{\kappa_{n}}{\mapsto}\mathcal{R}_{n + 1}\left( \chi_{n + 1}^{(r)} \right).$$

Coherence therefore does not mean that subordinate state identities survive the boundary. They do not. It means that a relation can remain readable in a new count form after the subordinate distinctions through which it was locally expressed cease to be individually readable. Thus, state identity is replaced while relationship organization can persist.

**Determinism and Coherence Are Different Readings of the Same Enclosing Organization**

Determinism and coherence are related because both arise from the same enclosing occurrence relation.

Determinism asks:

Given one stable enclosing compatibility relation, how are peer realizations related within the subordinate scale?

Coherence asks:

When the count boundary changes, does the relation organizing those realizations remain represented after their local identities are replaced?

Thus, determinism is stable correlation among peer realizations whereas coherence is preservation of relational organization across recursive reclassification. The causal architecture underlying both is

$$\text{enclosing~occurrence} \Longrightarrow \text{compatible~peer~realization}.$$

Determinism is the within-scale consequence of that compatibility. Coherence is its across-boundary persistence under a change in count meaning. Neither requires subordinate objects to possess independent primitive causal agency.

R²D therefore distinguishes three relations:

$$\begin{aligned}
\text{causal~organization:}\quad\quad & \chi_{n + 1}^{(r)} \Longrightarrow \left\lbrace\mathcal{C}_{n,a} \right\rbrace_{compatible}, \\
\text{deterministic~reading:}\quad\quad & \mathcal{C}_{n,a} \leftrightarrow \mathcal{C}_{n,b}, \\
\text{coherent~reading:}\quad\quad & \mathcal{R}_{n}\overset{\kappa_{n}}{\mapsto}\mathcal{R}_{n + 1}.
\end{aligned}$$

The first is the enclosing causal relation. The second is its stable correlation among peers. The third is preservation of relational organization when the boundary changes.

**Determinism is the horizontal reading of enclosing organization. Coherence is its recursive reading across scale.**

## 5.0 Readability Limits and Epiphenomenological (EP) Projection

---
r2d_id: "canon-p1-5.0"
section_title: "Part I — 5.0 Readability Limits and EP Projection"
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
pdf_page_start: 101
pdf_page_end: 108
semantic_amendment: "none"
review_status: "authoritative"
---

Two distinct phenomena occur repeatedly throughout recursive scientific description:

**Readability limits** and **epiphenomenological (EP) projection**.

A readability limit arises because what can be directly resolved depends on the boundary from which a distinction is read. A transition readable as a macrostate transition at one boundary becomes an unreadable microstate transition relative to the enclosing boundary. This is a limitation imposed by recursive state definition itself.

EP projection is an interpretive step. It occurs when an enclosing count relation is unreadable or omitted and causal agency is reassigned to the readable consequences that remain.

Thus, a readability limit is a limitation of boundary-relative observation whereas an EP projection is the reassignment of primitive causality after omission of an enclosing relation. Readability limits are unavoidable consequences of recursive replacement. They are not errors.

Omission of an unreadable relation is not necessarily an error. A local description may remain useful and predictive without explicitly representing the enclosing boundary. EP projections become errors when the resulting readable description is promoted from a boundary-specific representation to the primitive causal ontology.

### 5.1 Boundary-Indexed Readability

What is readable depends on the boundary from which a distinction is counted. R²D therefore does not assign an absolute microstate or macrostate identity to a transition. The same realized change has different count meaning when read from adjacent boundaries. Consider a peer subordinate boundary

$$B_{n - 1,a}.$$

A transition

$$i \rightarrow k$$

may be directly readable there as a macrostate transition. Relative to the enclosing boundary , the same subordinate change is a microstate transition:

$$\text{macrostate~transition~at~}B_{n - 1,a} = \text{microstate~transition~relative~to~}B_{n}.$$

The transition remains formally definable relative to , but its peer-source identity $a$ need not remain distinguishable there. Thus, a microstate transition is formally definable but not individually readable from the boundary relative to which it is a microstate transition.

To read the transition directly, the count boundary must change to the subordinate boundary where that same change has macrostate meaning. Therefore,

$$\text{resolution} \rightarrow \text{change~of~count~boundary} \rightarrow \text{change~of~state~classification}.$$

This is the primitive R²D observer relation.

Observation does not reveal an unchanged microscopic object while preserving its classification. Resolution changes the count boundary, and therefore changes the count identity under which the realized relation is readable.

#### 5.1.1 Readability in the Subordinate Direction

Suppose two formal microstates at $B_{n}$ differ through a transition at peer $a$:

$$\mu_{n} \rightarrow \mu_{n}'.$$

At the peer boundary $B_{n - 1,a}$, the subordinate change may be readable as

$$u \rightarrow v.$$

At , $B_{n}$ the peer-resolved transition is not necessarily individually readable. What may remain readable is its macrostate consequence.

If

$$\pi_{n}\left( \mu_{n} \right) = i$$

and

$$\pi_{n}\left( \mu_{n}' \right) = k,$$

then, when

$$i \neq k,$$

the enclosing boundary reads

$$i \rightarrow k.$$

Thus,

$$\mu_{n} \rightarrow \mu_{n}'\quad\overset{\pi_{n}}{\rightarrow}\quad i \rightarrow k.$$

The classification arrow is not causal. It states how the realized change is classified at $B_{n}$. The boundary can therefore read the macrostate consequence without resolving the particular peer transition through which that consequence was locally realized.

This is a readability limit, not a failure of the subordinate transition to exist relative to its own boundary.

#### 5.1.2 Readability in the Enclosing Direction

A complementary limit occurs when a completed local realization is read from the enclosing boundary. Consider an enclosing occurrence

$$\chi_{n + 1}^{(r)}$$

and one compatible representative peer closure

$$\mathcal{C}_{n,a}.$$

The causal relation is

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,a}.$$

The enclosing occurrence defines the compatible local closure through which it is realized. Relative to $B_{n}$, the peer closure may be readable as a complete macrostate path:

$$\mathcal{C}_{n,a}:i \rightarrow k \rightarrow i.$$

The peer-source identity and internal macrostate path do not remain readable as the same objects. The completed realization is instead classified according to the enclosing occurrence to which it belongs. Recursive carry denotes this change in count meaning:

$$\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)}$$

This is not the causal reverse of

$$\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,a}.$$

The two arrows have different meanings:

$$\begin{aligned}
\chi_{n + 1}^{(r)} \Longrightarrow \mathcal{C}_{n,a} & \quad\quad\text{causal~realization}, \\
\mathcal{C}_{n,a}\overset{\kappa_{n}}{\mapsto}\chi_{n + 1}^{(r)} & \quad\quad\text{recursive~reclassification}.
\end{aligned}$$

Thus, a closure below does not causally become an occurrence above. More precisely, a peer closure is the subordinate reading of an enclosing occurrence. Recursive carry changes how that completed realization is counted when the boundary changes.

#### 5.1.3 Recursive Replacement Is Not Ordinary Coarse Graining

These two readability relations distinguish recursive replacement from ordinary coarse graining. In ordinary coarse graining, an underlying detailed state is generally assumed to retain its identity while the observer elects not to resolve it.

R²D makes a stronger claim. Changing the boundary changes the count domain itself. A macrostate transition at one boundary acquires microstate meaning relative to the enclosing boundary:

$$\text{macrostate~transition~at~}B_{n - 1,a} = \text{microstate~transition~relative~to~}B_{n}.$$

A completed peer closure likewise does not remain the same macrostate path at the enclosing boundary:

$$\mathcal{C}_{n,a} \not\equiv \chi_{n + 1}^{(r)}.$$

The two may remain recursively related without retaining the same state or transition identity. Thus, state identity may be replaced while the recursively organized relation remains consequential.

What becomes unreadable has not necessarily been destroyed. It has ceased to possess the same count meaning from the new boundary.

#### 5.1.4 Readability Limits Are Not EP Projection Errors

A readability limit follows directly from boundary-relative statehood. An EP projection requires an additional interpretive step. If a subordinate transition is not individually readable from $B_{n}$, that is simply a readability limit. If an enclosing relation is not readable from $B_{n}$, that is also simply a readability limit.

Neither is, by itself, an error. The error occurs only when the remaining readable consequence is promoted to the primitive cause of the relation from which it arises.

Thus, a readability limit is not an EP projection.

A readability limit answers:

**What can be directly resolved from this boundary?**

An EP projection answers a different question incorrectly:

**What is assumed to be the primitive cause after the unreadable enclosing relation has been omitted?**

This distinction leads directly to the omission problem developed in Section 5.2.

### 5.2 Omission of the Enclosing Count Relation

At every nonterminal boundary, local realization is directed by an enclosing count relation. Possibility is derived from enclosing compatible multiplicity, productive constraint determines retention, and their difference defines local asymmetry:

$$\Delta A_{n,i \rightarrow k} = \Delta P_{n,i \rightarrow k} - {\Delta R}_{n,i \rightarrow k}.$$

That asymmetry biases occupancy through

$$\Delta G_{n,i \rightarrow k} = \Delta\tau_{n,i \rightarrow k} + \Delta A_{n,i \rightarrow k}.$$

The local observer can therefore read the occupancy relation even when the enclosing count relation from which its asymmetry originates is unresolved or excluded from the description.

Likewise, a stable enclosing compatibility relation produces persistent correlations among peer subordinate realizations. When the enclosing relation remains stable, these subordinate correlations remain stable and are read locally as deterministic laws.

The causal architecture is therefore

$$\text{enclosing~compatibility~and~constraint} \longrightarrow \text{local~asymmetry~and~deterministic~correlation} \longrightarrow \text{subordinate~realization}.$$

If the enclosing relation is omitted, the readable consequences remain. The observer sees correlated subordinate microstate consequences and attributes interaction to them. What is no longer represented is the enclosing relation that gives local regularities their common causal orientation.

This omission does not itself constitute an EP projection error. It may be a useful boundary-specific description. EP projection errors occur when the omitted causal relation is replaced by primitive causal agency assigned to its readable consequences.

### 5.3 Epiphenomenological (EP) Projection

R²D uses **epiphenomenological projection** to describe the promotion of a readable consequence of recursive organization into the primitive cause of that organization. The primitive recursive relation is schematically

$$\mathcal{L}_{n + 1} \longrightarrow P_{n}\overset{- R_{n}}{\rightarrow}A_{n} \longrightarrow G_{n} \longrightarrow \mathcal{C}_{n} \longmapsto \mu_{n + 1}.$$

When the enclosing landscape is omitted, only the locally readable portion remains. Causal explanation is then reconstructed from those readable quantities.

R²D identifies three successive forms of this reassignment.

#### 5.3.1 EP Projection I --- Primitive Object Error

A subordinate state can be readable at $B_{n - 1}$ while its identity becomes unreadable relative to $B_{n}$.

At $B_{n}$, the distinguishable macrostate is defined by the multiplicity of compatible formal microstates:

$$W_{n,i} = \left| \pi_{n}^{-1}(i) \right|.$$

The subordinate identities contributing to that multiplicity do not remain primitive state identities at the enclosing boundary. Primitive-object projection occurs when a subordinate identity readable at one boundary is retained as an independently existing primitive object in the causal description of the enclosing boundary.

Schematically,

$$\text{subordinate~readable~identity} \longrightarrow \text{recursive~replacement} \longrightarrow W_{n,i}$$

is replaced by the EP projection

$$\text{subordinate~readable~identity} \longrightarrow \text{primitive~object}.$$

Examples of such projected objects include particles, molecules, point masses, cells, organisms, or agents, depending on the scientific domain.

The error is not that these objects are unreadable or scientifically useless. They are readable at the boundaries at which they are defined. The EP error is treating their boundary-specific identity as primitive across the recursive hierarchy after the enclosing multiplicity relation has been omitted.

#### 5.3.2 EP Projection II --- Primitive Interaction Error

Once subordinate objects are treated as independently primitive, their persistent coordination requires a local causal explanation. Stable enclosing compatibility can produce persistent correlations among subordinate realizations:

$$\text{stable~enclosing~compatibility} \longrightarrow \text{stable~subordinate~correlation}.$$

After the enclosing relation is omitted, the same correlation is instead represented as direct causal interaction:

$$x_{1} \longrightarrow x_{2.}$$

Primitive-interaction projection therefore reverses the causal interpretation:

$$\text{common~enclosing~relation} \longrightarrow \text{correlated~subordinate~realization}$$

becomes the EP projection:

$x_{1} \longrightarrow x_{2}$.

The interaction itself is not the error. A domain-specific deterministic law may describe the readable correlation with extraordinary accuracy.

The EP projection error is assigning primitive causal agency to that interaction after the enclosing relation responsible for the common organization has disappeared from the description.

Depending on the domain, such descriptions include gravitational interaction between masses, electromagnetic interaction, mass-action relations, and interpretations of nonlocal correlation as direct communication between independently primitive objects.

#### 5.3.3 EP Projection III --- Primitive Organizing-Structure Error

Once independently primitive objects and their interactions have been assumed, persistent organization may require an additional mathematical structure through which those interactions are represented.

Schematically,

$$x_{1} \longrightarrow \mathcal{M} \longrightarrow x_{2.}$$

The quantity $\mathcal{M}$ may be represented in different domains as a force, potential, field, geometric relation, state function, or other organizing mathematical structure. These representations can preserve the readable relations with extraordinary precision. R²D does not identify the mathematics as the error. The EP projection occurs when the mathematical structure required to reproduce the readable consequence of an omitted enclosing relation is itself promoted to primitive causal ontology.

The causal sequence has then moved through three stages:

$$\text{enclosing~recursive~structure} \longrightarrow \text{primitive~objects} \longrightarrow \text{primitive~interactions} \longrightarrow \text{primitive~organizing~structures}.$$

R²D proposes that forces, fields, spacetime geometry, wavefunctions, and related domain-specific mathematical structures should therefore be considered possible readings of recursive count relations rather than assumed to be primitive structures prior to counting.

### 5.4 Why EP Projections Remain Predictive

EP projection does not require the projected theory to make incorrect predictions. If an enclosing compatibility relation is stable, its subordinate consequences are also stable:

$$\text{stable~enclosing~relation} \longrightarrow \text{stable~subordinate~correlation}.$$

A theory constructed entirely from the subordinate correlation can therefore reproduce the observable relation even after its enclosing causal source has been omitted. The projected theory may accurately determine how readable quantities vary together. What changes is the assignment of primitive causal agency.

This is why predictive success alone cannot distinguish between the recursive relation proposed by R²D and an EP description constructed from its readable consequences.

R²D therefore distinguishes three questions:

**What is readable?** This is determined by the count boundary.

**What mathematical relation describes what is readable?** This is the domain-specific scientific theory.

**What supplies the causal organization of that relation?** This is the ontological question addressed by recursive counting.

The distinction can be summarized as

$$\text{readability~limit} \neq \text{model~approximation} \neq \text{EP~projection}.$$

A readability limit determines what cannot be directly resolved from a boundary. A model approximation describes the readable consequence without necessarily making an ontological claim. An EP projection error occurs when that readable consequence is assigned the primitive causal role of the omitted recursive structure.

## 6.0 Two Horizons

---
r2d_id: "canon-p1-6.0"
section_title: "Part I — 6.0 Two Horizons"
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
pdf_page_start: 109
pdf_page_end: 111
semantic_amendment: "none"
review_status: "authoritative"
---

### 6.1 Principle --- Turbine Readability

A recursively realized turbine has two adjacent-boundary readings. At $B_{n}$, it is readable as a distinguishable local closure,

$$\mathcal{C}_{n,a}.$$

At $B_{n + 1}$, the same recursively organized realization is readable as an enclosing occurrence,

$$\chi_{n + 1}.$$

The causal relation remains

$$\chi_{n + 1} \Rightarrow \mathcal{C}_{n,a},$$

while recursive carry gives the complementary boundary-relative read

$$\mathcal{C}_{n,a} \mapsto \chi_{n + 1}.$$

Joint readability requires that both the distinguishable local closure and its enclosing recurrence relation remain resolvable. A readability horizon occurs when one of these two boundary-specific readings ceases to be resolvable while the other remains readable. The underlying recursively organized realization need not cease to exist; what fails is joint readability of its two boundary-specific expressions.

### 6.2 -- Horizons

The two horizon coordinates are the two readable aspects of recursive turbine realization.

Recursive comparison across boundaries contains two independent scaling relations. The first is distinguishability. For a readable transition at boundary $B_{j}$, let

$$\lambda_{j}$$

denote its readable distinguishable interval. The second is recurrence. For adjacent boundaries, Section 3.7 defines

$$\rho_{j + 1 \mid j} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{j + 1} \right)}{N_{\mathcal{D}_{R}}\left( \mathcal{C}_{j} \right)},$$

the number of enclosing recurrences per local closure recurrence within one common recurrence-comparison domain.

Neither quantity is yet physical space or physical time. $\lambda$ is a boundary-defined distinguishability count. $\rho$ is a dimensionless recurrence ratio. A later physical theory may assign spatial and temporal or rate coordinates to these relations, but Part I does not.

For a reference boundary $B_{n}$ and larger boundary $B_{N}$, define accumulated distinguishability scaling

$$\Lambda_{N \mid n} = \ln\left( \frac{\left| \lambda_{N} \right|}{\left| \lambda_{n} \right|} \right),$$

and accumulated recurrence scaling

$$\Gamma_{N \mid n} = \sum_{j = n}^{N - 1}\ln\rho_{j + 1 \mid j}$$

When one recurrence-comparison domain jointly counts every boundary in the chain, the product of adjacent recurrence ratios telescopes:

$$\prod_{j = n}^{N - 1}\rho_{j + 1 \mid j} = \frac{N_{\mathcal{D}_{R}}\left( \chi_{N} \right)}{N_{\mathcal{D}_{R}}\left( \chi_{n} \right)},$$

so

$$\Gamma_{N \mid n} = \ln\left( \frac{N_{\mathcal{D}_{R}}\left( \chi_{N} \right)}{N_{\mathcal{D}_{R}}\left( \chi_{n} \right)} \right).$$

Their accumulated imbalance is

$$H_{N \mid n} = \Lambda_{N \mid n} - \Gamma_{N \mid n}.$$

Equivalently,

$$H_{N \mid n} = \ln\left\lbrack \frac{\left| \lambda_{N} \right|/\left| \lambda_{n} \right|}{\prod_{j = n}^{N - 1}\rho_{j + 1 \mid j}} \right\rbrack.$$

The quantity $H_{N \mid n}$ is not a third primitive coordinate. It is the relative accumulated scaling of distinguishability and recurrence. A large positive value means that distinguishability has increased relative to recurrence:

$$H_{N \mid n} \rightarrow + \infty.$$

A large negative value means that recurrence has increased relative to distinguishability:

$$H_{N \mid n} \rightarrow - \infty.$$

Relative dominance alone does not define a readability horizon. A horizon occurs only when the accumulated scaling is accompanied by loss of resolution of one relation while the other remains readable. Thus,

$$H_{N \mid n} \rightarrow + \infty$$

defines the **distinguishability-dominant limit**. When distinguishability remains readable while recursive recurrence becomes unresolved, this is the distinguishability horizon. Conversely,

$$H_{N \mid n} \rightarrow - \infty$$

defines the **recurrence-dominant limit**. When recurrence remains readable while the associated distinguishability becomes unresolved, this is the recurrence horizon. Between these limits, if both relations remain readable at finite relative geometry, closure remains jointly readable.

Thus, the three readability regimes are

$$\begin{matrix}
H \rightarrow + \infty & :\quad\text{distinguishability-dominant readability}, \\
H \rightarrow - \infty & :\quad\text{recurrence-dominant readability}, \\
|H| < \infty & :\quad\text{jointly readable closure when both relations remain resolved}.
\end{matrix}$$

Occurrence statistics remain separate. The logarithmic state-occurrence coordinate

$$\tau_{n,i} = \ln \nu_{n,i}$$

and the opposed-leg occurrence-count loss

$$L_{\tau,n,a,\mathcal{C}} = - \ln \eta_{n,a,\mathcal{C}} \geq 0$$

describe realization within a boundary. They do not define the across-boundary recurrence scaling $\Gamma$.

The Second Law postulates

$$\delta_{\mathcal{C}}\Phi_{n + 1} = L_{\tau,n,a,\mathcal{C}}.$$

Background is nondirectional relative to the boundary at which it is background:

$$\Delta\Phi_{n,i \rightarrow k} = 0.$$

Therefore, occurrence nonreciprocity and background do not add a third horizon coordinate. They describe whether a recursively organized closure is realized reciprocally, whereas $H_{N \mid n}$ describes how distinguishability and recurrence scale across boundaries.

R²D therefore identifies two, not three, opposite readability horizons. It proposes that the distinguishability-dominant, recurrence-dominant, and jointly readable regimes are primitive count structures later mapped onto different physical descriptions. Part I does not derive those physical theories. It establishes the boundary-indexed count relations that any such mappings must preserve.

## 7.0 Discussion

---
r2d_id: "canon-p1-7.0"
section_title: "Part I — 7.0 Discussion"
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
pdf_page_start: 112
pdf_page_end: 121
semantic_amendment: "2026-09-25-causal-architecture-and-structural-universality-synchronization"
review_status: "authoritative"
---

R²D begins with counting, but its most consequential result concerns causality.

Classical statistical mechanics contains two ideas that have usually been allowed to coexist without being sharply separated. The first is combinatorial: different macrostates possess different numbers of possible microstate realizations. The second is mechanistic: microscopic transitions are assigned causal agency for the evolution of the system through that macroscopic landscape. R²D separates these two statements. The distinction is elementary once exposed.

At a fixed count boundary, multiplicity is defined by the cardinality of the compatible realizations assigned to each readable macrostate. A subordinate transition can change which of those possibilities is realized. It cannot change that cardinality without changing the boundary-defined state structure itself. Subordinate realization therefore cannot be the source of the native multiplicity landscape it realizes.

R²D then establishes a second general result. The complete directional count relation between local alternatives depends not only on their native multiplicities but also on their compatible enclosing extension. Those enclosing extension multiplicities can change while the local classification and native multiplicities remain fixed. Consequently, enclosing compatibility can create directional support where none exists, cancel native support, or reverse its sign without changing the native local landscape.

Appendix B gives these abstract results a finite exact construction. The ten-coin landscape makes multiplicity invariance under realization obvious. The recursive ten-by-ten construction makes equally explicit that the next boundary counts ten already-defined landscapes rather than restoring one hundred subordinate coin identities as primitive objects. The familiar hundred-coin binomial then emerges as the closed-form count consequence of recursive composition.

This is the conceptual break of R²D.

It does not invalidate the mathematics of statistical mechanics. It challenges the conventional assignment of causal agency within that mathematics. The microscopic transition is necessary for realization, but it cannot be the source of a multiplicity structure that exists independently of the transition or of an enclosing bias that can be changed without changing the local landscape.

That conclusion would be important even if it remained a purely combinatorial argument. It does not. Statistical mechanics provides extraordinary empirical evidence for the complementary half of the argument. Local occupancies respond reproducibly to enclosing conditions. Change temperature, an applied field, chemical potential, pressure, mechanical constraint, or related environmental conditions, and local state distributions change accordingly. The Boltzmann-Gibbs framework has described this enclosing control of local realization with extraordinary success.

Taken together, these two results establish the causal ordering implied by the statistical state architecture. The local transition realizes the change. The enclosing relation organizes which change is favored. What science commonly identifies as the microscopic cause is therefore the local realization of an enclosing organization whose state and directional relations are logically prior to that realization. This causal ordering is not added to R²D as a separate assumption; statistical mechanics supplies its empirical physical realization.

### 7.1 The Causal Problem Hidden Inside Statistical Mechanics

The success of statistical mechanics can make its underlying causal assumption difficult to see. A system evolves from one macroscopic condition toward another. At the microscopic level, particles collide, molecules change state, spins reorient, or other subordinate transitions occur. Because these events are necessary for the macroscopic change, it is natural to assign them causal agency for that change.

But statistical mechanics simultaneously says that the macroscopic states through which the system evolves possess unequal multiplicities. These two statements concern different things. Multiplicity describes possible structure. Microscopic dynamics describe realization within that structure.

The possible structure does not have to be produced anew every time the system realizes it. Indeed, it cannot be. The number of ways ten coins can realize five heads and five tails is fixed by the ten-coin count domain. It is true before the coins are tossed, while they are tossed, and after a particular arrangement has been realized.

This conclusion is not specific to coins. Whenever

$W_{n,i} = \left|\pi_{n}^{-1}(i)\right|$,

realization occurs within a multiplicity structure whose definition is logically prior to the particular realization. Subordinate dynamics can select among formally possible realizations, but they cannot be the primitive source of the classification relation that determines how many such realizations belong to each macrostate.

The conventional bottom-up interpretation therefore encounters a formal problem before any physical mechanism is specified: the proposed microscopic cause acquires its microstate identity only relative to the enclosing boundary whose state structure it is subsequently invoked to explain.

### 7.2 The Coin Construction Makes the General Theorem Explicit

The coin example in Appendix B is not required to prove the enclosing dependence. Its value is that every count can be written explicitly and no physical mechanism can obscure the logic. Begin with ten coins. Before any coin moves, the ten-coin boundary already defines a landscape of possible ensemble states. Some ensemble states have one realization. Others have tens or hundreds. The multiplicity belongs to the ensemble classification, not to the trajectory of any individual coin. Now toss the coins.

Individual heads-to-tails and tails-to-heads transitions occur. These transitions are necessary for the ensemble occupancy to change. But they do not alter the native multiplicity landscape. They realize it. This alone separates the source of possible structure from the events through which that structure is occupied.

Embedding the ten coins inside a hundred-coin boundary makes the distinction stronger. The same ten-coin state can participate in different numbers of compatible hundred-coin realizations depending on the enclosing state. Changing only that enclosing condition can increase, eliminate, or reverse the directional support of a local transition even though nothing about the native ten-coin multiplicity has changed.

The local transition therefore cannot contain the full causal relation governing its own directional realization. The relevant organization exists at the enclosing boundary. This is not a statistical approximation. It is a property of the combinatorics.

The coins therefore do more than show that a subsystem can depend on its surroundings. They show why assigning primitive agency to the subordinate transitions is insufficient. Those transitions do not create either the landscape they realize or the enclosing compatibility that can change the direction of that realization.

### 7.3 Statistical Mechanics Becomes Empirical Validation or R²D

If the coin argument ended there, one could reasonably ask whether this distinction mattered in nature. Statistical mechanics answers that question. Local state occupancies are experimentally controlled by enclosing conditions. Thermal populations change when temperature changes. Field-sensitive states change when an applied field changes. Chemical distributions respond to chemical potential and composition. Mechanical systems respond to imposed pressure, tension, load, and related constraints.

These observations are not marginal features of statistical physics. They constitute a large part of its experimental foundation. The canonical statistical-mechanical construction contains the same architecture mathematically. A local state is weighted according to the number of realizations of the larger system that remain compatible with that state. The relative realization of the part therefore depends on the possible structure of the whole.

R²D therefore arrives at the enclosing-to-local architecture twice, by independent routes. The formal framework derives it from boundary-defined counting. Statistical mechanics demonstrates experimentally that nature realizes it: manipulating enclosing conditions changes local occupancy. The coincidence is stronger than correspondence. A primitive mathematical architecture derived without energy, temperature, probability, field, or matter is already instantiated in one of the most empirically successful frameworks in science.

Within statistical mechanics, the existence of enclosing-to-local organization is therefore not conjectural. Because the macrostate–microstate relation is scale-relative rather than tied to a preferred microscopic object, R²D treats the primitive statistical architecture as structurally universal wherever scientific states admit that relation. What remains open is not a repeated proof of the same statistical grammar at each physical scale, but the domain-specific mapping by which different physical theories read it.

### 7.4 Formal Ontology, Formal Directionality, and Empirical Realization

The causal inversion rests on three independent levels of argument.

First, the definitions of boundary, formal microstate, macrostate, and multiplicity establish an enclosing-defined ontology. A microstate has microstate meaning only relative to the boundary that defines the compatible realization domain and its classification. Subordinate realization therefore cannot primitively construct the state ontology required for it to possess microstate identity.

Second, the enclosing-compatibility theorem establishes directional control. With the native local multiplicity landscape held fixed, compatible enclosing extension can create, cancel, or reverse local directional support.

Third, statistical mechanics establishes that this architecture is physically realized. Changing enclosing conditions changes local occupancy with extraordinary reproducibility.

These are not three versions of the same argument. The first establishes state ontology. The second establishes directional organization. The third establishes physical realization.

Together they leave very little causal work for the conventional bottom-up interpretation to perform. Subordinate dynamics remain necessary to realize the change, but they neither define the multiplicity structure in which that change has meaning nor determine the enclosing relation that organizes its direction.

But R²D does more than criticize bottom-up causality. It supplies its replacement: **the whole defines compatible state structure; enclosing compatibility organizes direction; subordinate dynamics supply realization; recursive carry supplies the boundary-relative readout of completed realization.**

### 7.5 Mechanism Describes Realization, Not Causal Origin

This distinction changes the status of mechanism without diminishing its scientific value. A mechanism can describe, in extraordinary detail, how a physical transformation occurs. It can identify molecular rearrangements, collisions, conformational changes, forces, reaction pathways, or other subordinate events required for realization. R²D does not deny any of these.

It questions the inference that identifying the mechanism automatically identifies the primitive source of direction. The distinction is familiar in another form. A turbine can be studied by following every blade. The blade motions are indispensable to the operation of the turbine. But the blade trajectory does not create the pressure difference under which the turbine turns.

Likewise, a molecular transition can be indispensable to a thermodynamic change without generating the enclosing relation that favors that transition. Mechanism therefore answers how. Enclosing organization answers why this realization rather than its alternative is favored. The two questions need not have the same answer.

### 7.6 Whole-System Laws Are More Than Phenomenology

This causal distinction changes the familiar hierarchy between phenomenology and mechanism. Science has repeatedly discovered stable whole-system relations before assigning subordinate mechanisms to them. Kepler described orbital regularities before Newtonian dynamics. Carnot described the organization of heat engines before a molecular theory of heat. Hill described reproducible relations among force, shortening, and heat before molecular mechanisms of contraction were available.

Such relations are commonly regarded as phenomenological: useful descriptions awaiting a deeper explanation in terms of smaller objects. R²D raises the opposite possibility. A whole-system law describes the organizing boundary more directly than the later subordinate mechanism describes it. The subordinate mechanism can then be real and predictive while occupying a different causal role. It explains how the whole-system relation is locally realized rather than replacing that relation as its primitive cause.

This does not make every phenomenological law fundamental. It removes the assumption that smaller automatically means causally deeper.

### 7.7 Resolution Does Not Reveal the Same Cause at Finer Detail

Boundary-relative statehood reinforces this causal argument. Return to the ten coins. From the ten-coin boundary, the readable change is a change in ensemble state. Individual coin transitions have microstate meaning relative to that boundary. To observe one coin directly, the observer must change to the boundary at which heads and tails are readable macrostates. But the causal question has then changed.

At the ten-coin boundary, the question is why the ensemble realizes one collective state rather than another. At the one-coin boundary, the question is why that coin realizes heads rather than tails. Increasing resolution has not uncovered the same causal object in greater detail. It has changed the count domain and therefore changed the identity of the state about which the causal question is being asked.

This makes the usual reductionist appeal to greater observational resolution less decisive than it appears. A subordinate transition can be directly observed. But direct observation of that transition occurs at the boundary where it is a macrostate transition, not at the enclosing boundary where it has microstate meaning. Resolution therefore changes both what is readable and what causal question is being posed.

### 7.8 Recursive Carry Does Not Restore Bottom-Up Causation

Completed local realizations remain consequential when the boundary changes. R²D calls this recursive carry. The fact that a local realization acquires enclosing count meaning can easily be mistaken for bottom-up construction. A local process closes, becomes consequential at a larger boundary, and may be represented there in a new form.

But mathematical direction is not causal direction. Recursive carry states how the meaning of a completed realization changes when it is counted from another boundary. It does not say that subordinate closure creates the enclosing occurrence.

This allows the architecture to contain two apparently opposite arrows without contradiction. Causal organization is enclosing-to-local. Recursive readout is local-to-enclosing. The first determines which local realizations belong to the enclosing occurrence. The second describes what those completed realizations mean after the count boundary changes. R²D therefore separates causal priority from the direction in which count meaning is recursively reclassified.

### 7.9 Probability Conceals the Count Architecture It Accurately Describes

Probability is one of the most successful scientific representations of the structure described here. Its success is not questioned. Its logical position is. A probability distribution begins after a space of possibilities and a normalization rule have been specified. R²D begins one step earlier, with the counts being normalized.

This distinction becomes important in the coin construction because the directional effect of the enclosing boundary resides in the number of compatible enclosing realizations. Normalization can represent the resulting relative weighting perfectly while obscuring where that weighting came from. The familiar Boltzmann factor is therefore not rejected by R²D. It is evidence.

Its extraordinary empirical success demonstrates that local occupancy follows enclosing conditions. R²D formally exposes the count architecture beneath that dependence and asks whether probability has often been mistaken for the primitive source of a relation whose deeper structure is multiplicity and compatibility. Possibility precedes probability because there must be something to normalize before normalization can occur.

### 7.10 Irreversibility Does Not Create Its Own Direction

The same separation between structure and realization changes the interpretation of irreversibility. A local path can return to its starting state while the realization of the two opposed directions is nonreciprocal. Structural closure and reciprocal occurrence are different conditions.

R²D therefore does not require possible states to be destroyed in order to obtain irreversible behavior. Nor does it require the local irreversible process to create the arrow under which it operates. Direction is already supplied by the enclosing relation. Irreversibility describes how that directed relation is realized around closure. This distinguishes the source of the arrow from one of its local consequences.

The Second Law of R²D then asks how nonreciprocal local realization is read after the boundary changes. Its proposed background correspondence is an additional realization postulate, not a restatement of the combinatorial argument. That distinction is important because the empirical support for enclosing control of occupancy does not by itself establish every part of the R²D Second Law. The theory retains separate burdens of proof.

### 7.11 Local Irreversibility and Terminal Direction Are Different Problems

If every nonterminal directional relation is defined through an enclosing relation, the causal question can always be asked again at a larger boundary. R²D therefore produces an explanatory regress.

Part I terminates that regress with an explicit postulate rather than disguising it as a mathematical consequence. The largest presently realized boundary is taken to remain open, and its nonclosure supplies the unresolved orientation of the hierarchy. This is a substantially stronger claim than the combinatorics of the coins or the experimentally established structure of statistical mechanics. It should remain so identified.

The established result is that local realization can be organized by enclosing conditions. The R²D terminal postulate says that recursively following that organization ultimately reaches a presently open boundary whose nonclosure supplies the causal orientation of the realized hierarchy. The first has extensive empirical precedent. The second remains a fundamental conjecture.

### 7.12 Determinism and Coherence Become Forms of Enclosing Organization

The same architecture provides a different view of correlation. If a stable enclosing relation repeatedly permits the same combinations of subordinate realizations, the resulting peer relations will remain reproducible. From within the subordinate scale, this can appear as deterministic law. The peers need not independently organize one another. Their correlation can reflect their common compatibility with the same enclosing relation.

Coherence concerns a different persistence. A relation may survive a change in count boundary even though the identities through which it was expressed locally no longer survive as the same states.

Determinism therefore concerns stable relation among peers. Coherence concerns preservation of relation across recursive replacement. Both are ways in which organization can remain readable even when primitive causal agency is not assigned to the subordinate objects carrying the local realization.

Later parts must determine whether classical determinism and quantum coherence can actually be reconstructed from these primitive distinctions. Part I only establishes the distinction they would have to satisfy.

### 7.13 Readability May Produce Different Scientific Ontologies

R²D also changes the interpretation of apparently incompatible physical descriptions. A recursively realized relation can contain distinguishable structure and occurrence structure that do not remain equally readable across boundaries. At one extreme, distinguishability remains readable while recurrence becomes unresolved. At the other, recurrence remains readable while distinguishability becomes unresolved. Between these limits, both can remain jointly accessible.

Part I proposes that different physical theories may arise as descriptions appropriate to these different readability regimes. The claim is not yet that gravity, quantum mechanics, and thermodynamics have been derived. The important implication is more general.

Different scientific ontologies need not correspond to different primitive substances. They may arise because different portions of one recursive relation remain readable from different boundaries. Particles, fields, spacetime, probabilities, thermodynamic variables, and other familiar scientific objects may therefore be boundary-specific representations rather than competing candidates for the primitive contents of nature.

That proposal remains to be tested by the mappings developed in later parts.

### 7.14 EP Projection and the Inversion of Scientific Explanation

The combined coin and statistical-mechanical argument gives EP projection a more precise meaning. An effective theory may correctly identify the local events through which an enclosing relation is realized. Because those local events are reproducible, their correlations can support highly accurate predictive laws.

Nothing about predictive success requires the causal interpretation to be primitive. The EP error occurs when the realizer of the relation is promoted to the source of the relation. This explains how science can invert causal agency without becoming predictively wrong.

The microscopic mechanism is real. Its correlation with the macroscopic behavior is real. Its usefulness in prediction is real. What R²D disputes is the additional ontological step: because the subordinate mechanism is necessary for realization, it must therefore be the primitive cause of the organized relation.

The coin construction removes that inference formally. The subordinate transitions cannot create the multiplicity landscape or enclosing compatibility that organizes their consequences. Statistical mechanics then supplies the empirical complement: changing the enclosing relation changes those subordinate consequences.

The inversion is therefore not between correct observations and incorrect observations. It is between realization and causal attribution.

### 7.15 Biology Provides an Independent Empirical Entry Point

R²D did not originate from the coin ensemble. It originated from muscle, where the distinction between local molecular events and ensemble structural organization is experimentally accessible. Protein-switch transitions are required for contraction. But the experimentally readable contractile state is expressed through the distribution of switch states rather than through the trajectory of one uniquely identifiable switch. This made it natural to ask whether the molecular event was being assigned more causal agency than the observation justified.

The surrounding biological hierarchy makes the question still more visible. Protein-state bias depends on nucleotide relations. Nucleotide relations depend on metabolic and electrochemical organization. Those depend on still larger cellular, organismal, and environmental relations. Expanding the boundary repeatedly reveals another condition under which the local realization is organized. Muscle therefore provides evidence complementary to statistical mechanics.

Statistical mechanics supplies an extraordinarily broad empirical demonstration that enclosing conditions organize local occupancy. Muscle supplied the experimental setting in which the distinction between ensemble structure and subordinate switching became sufficiently explicit to motivate the recursive causal interpretation developed here.

Muscle does not supply a second proof of the primitive statistical grammar; none is required. It provides an independent physical realization of the same enclosing-to-local organization already explicit in statistical mechanics. Together with the R²D theorems, these observations shift the remaining burden from the universality of the primitive architecture to the correctness of particular domain-specific mappings and realization postulates.

### 7.16 What Is Established and What Remains to Be Tested

R²D makes claims at several different logical levels. The combinatorial structure of Part I establishes that multiplicity belongs to a boundary-defined space of possible realizations, that realization does not create that multiplicity, and that changing enclosing compatibility can change or reverse local directional support without changing the native local landscape. This formally removes subordinate transitions as the sufficient source of the multiplicity structure and enclosing bias they realize.

The definitions also fix the direction of state dependence. A microstate has microstate meaning only relative to the enclosing boundary that defines the compatible realization domain and its macrostate classification. This is not an imported top-down causal assumption. It is the causal ordering implied by the state definitions. Any competing bottom-up account must therefore supply an alternative formal macrostate–microstate relation, or an equivalent whole–part state architecture, from which bottom-up causal sufficiency follows.

Statistical mechanics supplies independent and extensive empirical realization of the corresponding physical architecture: enclosing thermal, chemical, mechanical, and field conditions organize local occupancy, and the statistical formalism has no preferred physical scale. R²D therefore treats the primitive macrostate–microstate count architecture as structurally universal wherever scientific states admit distinguishable macrostates and compatible subordinate realizations.

What remains specifically to be tested are the **domain-specific physical mappings and additional realization postulates**: the proportional occurrence-realization relation in its stated domain, the proposed finite-count origin of directional efficiency, the R²D law, the Second-Law background correspondence, recursive carry as a general physical relation, the terminal nonclosure postulate, and the proposed readings of the primitive count coordinates in thermodynamics, quantum theory, gravity, biology, cosmology, and other domains.

That hierarchy matters. Statistical mechanics already demonstrates the enclosing-to-local statistical architecture and does so without a preferred physical scale. The later program therefore does not ask nature to re-establish that primitive grammar independently in each domain. It asks how each successful local physical theory reads the grammar, whether the proposed deprojection preserves the observations and mathematics of that domain, and whether any physical domain supplies a genuine counterexample to the macrostate–microstate architecture itself.

A failure of one proposed mapping is a failure of that mapping. A failure of structural universality would require a deeper counterexample: a scientific state relation that cannot be represented through boundary-defined macrostates and compatible subordinate realizations, or an alternative formal state architecture that derives a different causal ordering.

### 7.17 From a Universe of Objects to a Universe of Count Relations

The widest implication of R²D is therefore not a new equation. It is a change in what science takes to be causally primitive. Modern science commonly begins with objects and asks how they interact. R²D begins earlier.

Before an object can function as a scientific state, some boundary must define the distinctions through which that state is countable. Before a probability can be assigned, there must be possible realizations to normalize. Before a mechanism can explain a change, there must be a relation determining which changes constitute distinct outcomes. Before a subordinate event can be assigned causal agency for an enclosing organization, one must establish that the event actually defines the structure it is claimed to cause. The R²D framework shows that it does not.

The local event realizes a multiplicity landscape that already exists at the enclosing count boundary. A larger enclosing relation can alter the directional organization of that realization without altering the native local landscape.

Statistical mechanics then shows that nature behaves this way. Enclosing conditions do in fact organize local occupancy with extraordinary regularity.

R²D therefore identifies the familiar causal hierarchy of science as inverted at the level of statistical state architecture. What is usually called the microscopic cause is the local mechanism of realization. What is often called the macroscopic condition is the organizing causal relation.

Because statistical mechanics has no preferred physical scale, this primitive architecture is not restricted to one class of objects. Particles, molecules, fields, organisms, thermodynamic variables, quantum states, and spacetime coordinates may be different boundary-specific readings of one recursive organization of distinguishability, possibility, realization, and closure.

That is the widest structural claim of R²D.

The equations of Part I define its universal statistical grammar.

The remainder of the program must determine how the successful local theories of science map onto that grammar, which proposed mappings survive empirical test, and whether any domain supplies a genuine counterexample to the boundary-defined macrostate–microstate architecture itself.

\*\*

---
r2d_id: "canon-p1-app-a"
section_title: "Part I — Appendix A: Formalism of Dimensionless Recursive Counting"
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
pdf_page_start: 122
pdf_page_end: 172
semantic_amendment: "none"
review_status: "authoritative"
---



---

[← Previous](part-i-01.md) · [Contents](README.md#part-i) · [Full source](../canon/part-i.md) · [Next →](part-i-03.md)
