---
r2d_id: "addendum-168"
title: "Addendum 168 — Fracture: The Exhaustion of a Retained Multiplicity Landscape"
subtitle: "A Multiplicity of Theorems and a Theory of Multiplicity"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 168
text_status: "authoritative"
review_status: "author_approved"
publication_status: "approved_pending_deployment"
indexable: true
math_representation: "LaTeX"
source_format: "author_approved_markdown"
date: "2026-12-13"
revision_date: "2026-12-13"
canon_revision: "2026-09-25"
approval_date: "2026-12-13"
promotion_basis: "explicit_author_authorization_2026-12-13"
---

# R²D Addendum 168 — Fracture: The Exhaustion of a Retained Multiplicity Landscape

*A Multiplicity of Theorems and a Theory of Multiplicity*

**Status:** Author-approved for canon publication — December 13, 2026  
**Canonical basis:** Part I, especially §§3.6–3.10; Part II, Chapters 7 and 11; Addenda 105, 157, 165, 166, and 167.  
**Scope:** A finite count construction for a load-bearing relationship, its terminal realization, and the conditions under which its mechanical read can be compared with fracture resistance.

## 168.1 What breaks?

A muscle is stretched. One attachment remains. How much of the work done in stretching the muscle belongs to that attachment?

The question would seem to have a simple answer. If the last attachment is carrying the entire load, surely the work is there.

But the force carried by an attachment at one instant and the work accumulated in stretching an ensemble are different measurements. To measure the first, we need the load. To measure the second, we need the relationship between force and displacement over the preceding stretch. Knowing which attachment remains supplies neither that relationship nor its integral.

Any one of the available attachments might have been last.

**What distinguishes the last attachment is what can no longer be retained in its absence.**

Begin, then, before we have drawn two pieces of a broken object. Draw one boundary around a domain capable of retaining a common mechanical constraint. After complete separation we can keep that boundary around everything we originally counted. We can also draw two subordinate boundaries, neither of which, in the absence of further coupling, retains the constraint formerly sustained between them. Each piece may retain many other constraints.

The enclosing comparison remains available. Its landscape of possibilities has changed.

## 168.2 The experiment that suggests the distinction

Addendum 165 traces the experimental origin of R²D to muscle. A molecular switch and a muscle can both be described thermodynamically. The switch and the muscle do not have the same multiplicity.

Consider the passive preparation that motivates the present construction. ATP is absent. ADP and a phosphate analog are present. Force is applied externally. The observation of interest is the redistribution toward detached myosin states at large applied forces. Here we can study the occupancy of a mechanically constrained ensemble without ATP continually renewing the active contraction cycle.

A detached switch can still count as an available switch. That distinction is easy to overlook because an occupancy measurement tells us how many switches occupy a state, while availability concerns the states the ensemble can still realize.

Imagine two preparations at an instant when no switch is attached. In one, the apparatus maintains overlap. On relaxation, attachment can recur. In the other, separation removes overlap. Relaxing the load alone no longer restores attachment. To reestablish the relationship we must bring the surfaces back together.

The occupancy read is identical. The possibility of return is different.

The terminal single-attachment state below is a limiting construction, not a claim that spectroscopy resolved the last attached head in a muscle fiber. Nor does detachment of the actomyosin ensemble establish rupture of every other structure in a fiber. We isolate one relationship and ask what it can retain.

## 168.3 What is being counted?

Suppose the enclosing relationship admits $N$ distinguishable binary switches. At fixed occupancy $n$, any subset of $n$ switches is admissible. The native multiplicity is then

$$
W(n)=\binom{N}{n}.
$$

The qualification about subsets does the mathematical work. Two states per switch do not by themselves imply a binomial landscape. The enclosure must admit the corresponding joint realizations.

With ten switches, there are 252 ways for five to be attached, 45 ways for two to be attached, and ten ways for one to be attached. There is one pattern in which none is attached.

| Attached switches | Admissible attachment patterns | Can the attachments transmit a load? |
|---:|---:|:---|
| 5 | 252 | Yes |
| 2 | 45 | Yes |
| 1 | 10 | Yes |
| 0 | 1 | No |

There is one way to have no attachment. There are ten ways to have the last attachment. Neither count tells us whether attachment can recur.

If the counted relationship requires at least one attachment, its load-bearing domain contains

$$
\sum_{n=1}^{N}\binom{N}{n}=2^N-1
$$

patterns. The all-detached pattern belongs to the wider binary comparison. It need not belong to the domain that retains the load.

## 168.4 One landscape, three measurements

For clarity take even $N\geq 4$ and start at the maximum of the unbiased binomial multiplicity, $n_{\ast}=N/2$. A chemical binding preference can shift the physical reference occupancy. Half occupancy is a property of this example, not a universal statement about muscle.

Measure displacement toward detachment in native count steps, $j=n_{\ast}-n$. Define the logarithmic multiplicity deficit

$$
D(n)=\ln\frac{W(n_{\ast})}{W(n)}.
$$

### Opposition

The additional deficit for one step toward detachment is

$$
C_n=D(n-1)-D(n)
=\ln\frac{N-n+1}{n}.
$$

### Curvature

The change between successive steps is

$$
\kappa_n=C_n-C_{n+1}
=\ln\frac{(n+1)(N-n+1)}{n(N-n)}
=\ln\left(1+\frac{N+1}{n(N-n)}\right).
$$

As $n$ decreases below half occupancy, $n(N-n)$ decreases. The curvature increases. This comparison can be made wholly within the load-bearing branch down to $n=2$. Curvature at $n=1$ would use the additional comparison with zero occupancy.

### Capacity

On the same branch the maximum deficit occurs at the last retained occupancy:

$$
D_{\mathrm{last}}
=\sum_{n=2}^{N/2} C_n
=\ln\frac{\binom{N}{N/2}}{N}.
$$

The sum telescopes. No ordering of the switch identities enters the result. The sum compares adjacent occupancy classes; it does not assert that the specimen visited every class in order.

For ten switches the entire calculation is

$$
\ln\frac{252}{210}
+\ln\frac{210}{120}
+\ln\frac{120}{45}
+\ln\frac{45}{10}
=\ln\frac{252}{10}.
$$

The further comparison from one attachment to none contributes $\ln 10$. It is not work already retained at the one-attachment state.

**The slope, the curvature, and the finite depth of the well are three measurements of one multiplicity landscape.** No independent spring law was needed to calculate them in native count units.

## 168.5 When the count is read mechanically

Part I distinguishes the accumulation of retention from the mere specification of a native multiplicity. In the present construction we consider the special case in which the opposition encountered in reversible displacement is entirely the slope of the native deficit. With the reference retention set to zero, the accumulated retention on that branch is then $R=D$ in native units.

The background supplies the scale. For a reversible, isothermal, purely entropic read, suppose each step corresponds to an extension $d$ and the thermal calibration is $k_{\mathrm B}T$. The mean opposing force over a step and the change in force per unit extension are then

$$
\overline F_n=\frac{k_{\mathrm B}T}{d}C_n,
\qquad
K_n=\frac{k_{\mathrm B}T}{d^2}\kappa_n.
$$

The reversible work through the last retained state is

$$
\sum_{n=2}^{N/2}\overline F_n d
=k_{\mathrm B}T\ln\frac{\binom{N}{N/2}}{N}.
$$

The area under the force–extension relationship therefore reads the logarithmic multiplicity deficit under this calibration. Variable step lengths change the stiffness read. State-dependent binding free energies change the work. Neither can be inferred from the binomial coefficients alone.

The useful experimental consequence is that the three measurements are no longer independent once the native domain and calibration have been specified. Occupancy and displacement measurements can be used to predict the shape of the reversible force curve and its integral before a breaking load is measured.

## 168.6 A break is an occurrence, not a recurrence

There are two distinct senses in which the landscape can be exhausted.

1. **Exhaustion of the load-bearing branch.** No lower positive occupancy remains after $n=1$.
2. **Loss of the possibility of return.** Under the specified enclosing conditions, removal of the final attachment permits separation that makes the former attachment relationship unavailable.

The first follows from the finite count. The second concerns the enclosure. A fixture that maintains overlap can change the second without changing the first.

For this construction, call the event a break when the original channel ceases to retain the load and its ordinary reciprocal return is no longer admissible. Reassembly may establish another such relationship. It is not a return available to the separated system under the original loading and unloading operation.

This gives a practical distinction: remove the applied load without restoring the former geometry by hand. Determine whether the attachment relationship can recur. An observation of zero occupancy alone cannot settle the issue.

If the original channel is eliminated, its subsequent retention is zero. The retention lost **from that channel** is what it retained immediately before separation. This does not locate the released work in either fragment or identify it all with heat.

Addendum 157 distinguishes what a replacement carries from the subordinate identity it leaves behind. Here the enclosing comparison can distinguish an intact specimen from a broken one without preserving which switch was last. A record saying only “broken” cannot recover the prior work unless the relevant landscape, loading state, and calibration are independently known.

Nor is the break itself a completed cycle with a missing return leg. The Second Law of Recursive Counting compares opposed occurrence counts around a completed closure. A single rupture supplies no such pair.

## 168.7 Griffith and the area under the curve

Two different areas enter fracture mechanics. One is the area under a mechanical curve. The other is the physical area over which a crack advances.

Griffith's comparison concerns the decrease in mechanical potential available per increment of crack area and the resistance to that advance. For crack area $a$ and mechanical potential $\Pi$ under specified loading conditions, the neutral criterion is

$$
G=-\frac{\partial\Pi}{\partial a}=G_c.
$$

In ideal brittle cleavage creating two equivalent free surfaces, $G_c=2\gamma$ when $a$ counts the area of one face. In a cohesive description the complete work of separation per area is the integral of traction $t$ over opening $\delta$:

$$
\Gamma=\int_0^{\delta_f}t(\delta)\ d\delta.
$$

This second description makes the comparison with the entropic well particularly direct. We can investigate the work of separating an interface by measuring the relationship that resists its separation. We need not first assign the work separately to the two resulting surfaces.

But a specimen can store work far from the advancing crack. Its total stored work is not the resistance of the next increment. Even at the interface, the area accumulated up to the last retained state equals the complete separation work only if no further opening work is required. A force drop at fixed opening adds no area. A declining traction over a finite further opening does.

This identifies the narrow case in which the proposed identification can hold: reversible loading of the participating domain up to abrupt loss of traction, with no additional separation work or competing sources of resistance. Only then do we identify its maximum retained work per area with its local separation resistance.

For a participating patch of area $a_p$, the corresponding candidate is

$$
\Gamma_{\mathrm{count}}
=\frac{k_{\mathrm B}T}{a_p}
\ln\frac{\binom{N}{N/2}}{N}.
$$

Since

$$
D_{\mathrm{last}}
=N\ln 2-\frac32\ln N+\frac12\ln\frac{2}{\pi}+O(N^{-1}),
$$

the capacity per switch approaches $\ln 2$. If the independently identified count density $N/a_p$ approaches $\sigma$, then

$$
\Gamma_{\mathrm{count}}\longrightarrow\sigma k_{\mathrm B}T\ln 2.
$$

The count establishes extensivity in $N$. The material must establish the mapping from count to area. Inferring $\sigma$ from the fracture resistance and then using it to reproduce that resistance would not test the construction.

## 168.8 A multiplicity of theorems and a theory of multiplicity

In *Supersonic fracture proved from the interatomic potential*, Markus J. Buehler presents a machine-checked analysis of a chain attached to a rigid substrate. The accompanying Lean repository reports 4,489 theorems. Its visualization shows a branching structure of mathematical dependencies extending from the atomistic formulation to statements about a moving crack.

**A multiplicity of theorems is not a theory of multiplicity.**

The number of theorems counts statements in a formal library. It does not count configurations of the chain. A single theorem could describe an enormous multiplicity, and thousands of theorems could establish properties of one admissible solution. These are different counts because they answer different questions.

Buehler's model distinguishes the nonlinear bonds along the chain from the substrate springs that snap. The longitudinal bonds near the tip occupy a stiffer branch than the more stretched bonds behind it. The substrate springs break at a threshold. This is not the same mechanical construction as an ensemble stiffening with progressive detachment.

In the steady solution, substrate attachments rupture in spatial sequence. The atomic displacements evolve collectively. The proof seeks a traveling profile

$$
u_i(t)=U(i-wt)
$$

and establishes conditions under which the coupled equations and the required pattern of attachment and rupture are simultaneously satisfied. A theorem establishing the existence of this profile is distinct from a demonstration that a chain started at rest evolves into it. The paper explicitly distinguishes these problems.

There is no conflict between sequential rupture and collective compatibility. The question of causal priority in Addenda 105 and 166 is whether the observed order of events by itself establishes what makes that order admissible. A temporal sequence cannot settle that question. Conversely, a global method of solving coupled equations does not by itself prove the causal priority proposed by R²D.

## 168.9 The crack front tests our own count

Apply the two descriptions to the same ten attachment sites. Suppose five remain attached.

For interchangeable switches there are 252 admissible attachment patterns. For a single advancing front starting at a specified end, with every site behind the front detached and every site ahead attached, there is exactly one:

$$
(0,0,0,0,0,1,1,1,1,1).
$$

For this ordered classification,

$$
W_{\mathrm{front}}(n)=1
$$

at every admissible occupancy. The logarithmic slope obtained from these patterns alone is zero.

This does not mean that the chain offers no resistance. It means that **the binary attachment pattern at fixed front position cannot supply that resistance through the binomial argument**. Displacements and other compatible distinctions of the chain have not been counted.

There is an instructive intermediate construction. Let the enclosure admit two distinguishable fronts, each covering five sites, with a fixed order within each front. If five sites remain attached in total, the admissible allocations are

$$
(0,5),\ (1,4),\ (2,3),\ (3,2),\ (4,1),\ (5,0).
$$

There are six patterns. The number of sites, the number attached, and the binary classification of each site have not changed.

| Enclosing rule for ten sites | Patterns at five attached | Patterns at one attached |
|---|---:|---:|
| One ordered front | 1 | 1 |
| Two labeled five-site fronts with all allocations admitted | 6 | 2 |
| All subsets admitted | 252 | 10 |

More generally, if the enclosure admits every joint allocation among $m$ labeled ordered fronts of lengths $L_1,\ldots,L_m$, the multiplicity at occupancy $n$ is the coefficient of $z^n$ in

$$
\prod_{i=1}^{m}(1+z+\cdots+z^{L_i}).
$$

One front of length $N$ gives one pattern per occupancy. Taking $N$ fronts of length one restores $(1+z)^N$. The product is justified here by the stated joint admission rule, not by drawing the fronts separately.

This construction sharpens the physical prediction. With the same ten binary sites, the three native deficits from five attachments to one are respectively $0$, $\ln 3$, and $\ln 25.2$. Even the multiplicity of the last attachment is a property of the enclosure.

A theory of multiplicity must explain why a count is admissible before it uses that count to explain a force.

## 168.10 What would distinguish the proposal experimentally?

The most informative comparison would change the admissible patterns while holding the attachment chemistry and number of sites as nearly fixed as possible.

First establish which patterns can occur at a given occupancy. Separately measure the displacement per occupancy change and the reversible loading and unloading curves. Use the observed classification to compute the native deficit without fitting the breaking work. Then compare the predicted reversible work with the measured work and determine whether additional work is required beyond the final retained state.

Three outcomes have different meanings:

- If the native deficit predicts reversible work but not complete separation work, the entropic well describes retention without exhausting fracture resistance.
- If preserving overlap restores attachment after zero occupancy, complete detachment did not terminate the possibility landscape.
- If a single ordered front resists separation, the front pattern alone is insufficient. An R²D account must independently identify further compatible distinctions or a separate contribution to the mechanical read.

The construction does not predict a supersonic crack speed. It addresses what is counted, what can be retained, and what is lost when the relationship terminates. A speed prediction would additionally require a relation between successive front positions and recurrence, with independently established physical length and time scales.

## 168.11 Conclusion

The last attachment can carry the entire remaining load. Its identity does not tell us the work required to reach that load. Even the number of ways an attachment can be last depends on the relationship that the enclosure admits.

Within the interchangeable binary construction, the opposition, curvature, and capacity of the entropic well follow from one finite multiplicity. A different enclosing rule changes all three without changing the number of sites. The termination of the well requires one further distinction: whether reciprocal return remains available.

**A transition changes what is realized within a landscape. A fracture can change what is realizable.**

That is the sense in which fracture is a problem of recursive replacement. The original relationship can cease to retain constraint without either of the resulting pieces inheriting it.

## References and canonical connections

1. R²D, Part I, §§3.6–3.10; Part II, Chapters 7 and 11. Retention, recurrence-weighted comparison, occurrence nonreciprocity, and thermodynamic calibration.
2. R²D, Addenda 105, 157, 165, 166, and 167. Enclosing causal priority, recursive carry, muscle contraction, causal inversion, and multiplicity before geometry.
3. Baker, J. E. (2022). Thermodynamics and Kinetics of a Binary Mechanical System: Mechanisms of Muscle Contraction. *Langmuir*, 38, 15905–15916. <https://doi.org/10.1021/acs.langmuir.2c01622>
4. Griffith, A. A. (1921). The phenomena of rupture and flow in solids. *Philosophical Transactions of the Royal Society of London A*, 221, 163–198. <https://doi.org/10.1098/rsta.1921.0006>
5. Sills, R. B., and Thouless, M. D. (2011). Fracture length scales in delamination of composite materials. SAND2011-3221C, §1. <https://www.osti.gov/servlets/purl/1108054>
6. Buehler, M. J. (December 11, 2026). *Supersonic fracture proved from the interatomic potential*. Preprint, especially §V and supplementary definitions S3 and S6. <https://www.alphaxiv.org/abs/2612.supersonic-fracture-interatomic-potential>
7. Buehler, M. J. *Multiscale fracture in Lean: supersonic cracks from the interatomic potential*. Proof library and explorer; theorem count as reported December 13, 2026. <https://github.com/lamm-mit/multiscale-fracture-lean>
