---
r2d_id: "addendum-169"
title: "Addendum 169 — The Multiplicity of No Distinction"
subtitle: "Nonlinear Elasticity and the Scaling of Recurrence to Occurrence"
source_type: "addendum"
authority: "addendum"
primitive_authority: false
addendum: 169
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

# R²D Addendum 169 — The Multiplicity of No Distinction

*Nonlinear Elasticity and the Scaling of Recurrence to Occurrence*

**Status:** Author-approved for canon publication — December 13, 2026  
**Canonical basis:** Part I, especially §3.9; Part II, Chapters 7 and 11; Addenda 141, 160–163, 165, 167, and Addendum 168.  
**Scope:** A finite construction of nonlinear elastic response and a comparison of directed fracture advancement with local reciprocal propagation. The construction introduces no new primitive law.

## 169.1 How many ways are there to count nothing?

There is one way for ten switches to be entirely detached. There are 252 ways for five to be attached and five detached. If attachment and detachment are assigned opposite unit orientations, those 252 realizations all give the same net count: zero.

The zero in the first measurement says that no switch is attached. The zero in the second says that neither orientation predominates. We would learn very little about the muscle by recording zero without saying what we counted.

Now consider a crack moving through a stretched material. Ahead of the crack, an observer can detect an elastic disturbance even when the crack makes no progress. When the crack advances, a second observer can count the newly separated intervals. Both observers can report a speed. They have not timed the same thing.

These examples bring together two distinctions developed separately in the canon. An enclosing boundary determines how many realizations make no readable directional distinction. It also determines what counts as one directed occurrence relative to a recurring reference.

**A zero directional read can conceal a large multiplicity. A zero rate of directed movement can coexist with continuing recurrence.**

The first statement concerns possibilities. The second concerns occurrences. We will keep them separate while investigating how both enter the mechanical description of fracture.

## 169.2 The problem left by the ordered crack front

Addendum 168 compared ten attachment sites with five still attached. If every subset is admissible, the multiplicity is 252. If one crack advances from a specified end without leaving gaps, just one attachment pattern is compatible with that front position.

It follows that counting the broken attachments in the ordered chain cannot reproduce the binomial well of the interchangeable ensemble. At each front position the pattern count is one. Its logarithm has no slope.

This result tells us where to look. Hold the front fixed and ask what can still vary. The material can be strained, unloaded, or disturbed without another attachment breaking. The attachment pattern and the elastic state are distinct measurements.

We therefore construct an elastic comparison **conditional on a specified front**, before asking how fast that front advances. We do not count additional ways of breaking the same attachment.

## 169.3 A finite enclosing comparison

Let an enclosing boundary distinguish three classes of a subordinate comparison. One class resolves a positive orientation, a second resolves its reciprocal, and a third resolves neither. The third class is itself distinguishable from the other two. What it lacks is a readable direction.

| Enclosing read $y$ | Compatible subordinate realizations |
|:---:|---:|
| $-1$ | 1 |
| $0$ | $g$ |
| $+1$ | 1 |

Take $g$ to be a positive integer. The choice of one realization for each oriented class is a specification of this example. Reciprocity by itself requires neither this normalization nor any particular $g$.

Suppose the enclosure admits every joint combination of $N$ labeled comparisons and reads their signed sum $q$. This admission rule, not the mere presence of $N$ comparisons, licenses the product

$$
W_N(q)=[z^q] (z^{-1}+g+z)^N,
\qquad -N\le q\le N.
\qquad\text{(169.1)}
$$

Here $[z^q]$ selects the coefficient of $z^q$. The complete multiplicity is $(g+2)^N$. The boundary has already specified which distinctions are to be added and which subordinate identities are to be omitted from their sum.

For two comparisons,

$$
(z^{-1}+g+z)^2=z^{-2}+2gz^{-1}+(g^2+2)+2gz+z^2.
$$

The zero read has $g^2$ realizations in which neither comparison resolves a direction and two in which resolved directions cancel. The enclosing zero does not tell us which occurred.

This distinction persists at larger $N$. Counting only the zero class of each subordinate comparison would miss all the additional ways the enclosing sum can vanish.

## 169.4 Opposition and curvature from exact counts

With the symmetric state as reference, define

$$
D_N(q)=\ln\frac{W_N(0)}{W_N(q)}.
$$

The opposition to the next positive step and the centered curvature are

$$
C_N(q)=\ln\frac{W_N(q)}{W_N(q+1)},
\qquad
\kappa_N(q)=\ln\frac{W_N(q)^2}{W_N(q-1)W_N(q+1)}.
\qquad\text{(169.2)}
$$

These are exact finite comparisons wherever the indicated classes are present. No force, spring constant, or atomic trajectory enters their evaluation.

At the extreme $q=N$ there is one compatible realization. Consequently $D_N(N)=\ln W_N(0)$. A finite capacity does not tell us whether the well becomes steeper or flatter on the way to its endpoint. To establish that relationship we must examine the distribution of the intermediate counts.

## 169.5 When added distinction makes the response more compliant

Write $x=q/N$. Introduce a dimensionless variable $t$ that weights a realization of signed count $q$ by $e^{tq}$. It is a device for comparing coefficients, not elapsed time. The normalized distribution within a specified $q$ is unchanged by this weighting.

For one comparison,

$$
Z(t)=g+2\cosh t,\qquad
x(t)=\frac{d\ln Z}{dt}=\frac{2\sinh t}{g+2\cosh t}.
\qquad\text{(169.3)}
$$

To see why this gives the curvature of the count landscape, let $p_-,p_0,p_+$ denote the fractions of the three classes. At fixed $x=p_+-p_-$ their joint count is the multinomial coefficient multiplied by $g^{Np_0}$. In the $\text{large-}N$ limit its logarithm per comparison is maximized at

$$
(p_-,p_0,p_+)=\frac{(e^{-t},g,e^t)}{Z(t)}.
$$

There are at most $(N+1)^2$ triples of occupancies. Summing over them therefore changes the maximum logarithmic count per comparison by at most $2\ln(N+1)/N$. The resulting deficit per comparison at fixed $|x|<1$ is

$$
I(x)=\lim_{q/N\to x,\ N\to\infty}\frac{D_N(q)}{N}
=tx-\ln\frac{Z(t)}{Z(0)}.
$$

Thus $I'(x)=t$. Its curvature is

$$
K(t)=I''(x(t))=\left(\frac{dx}{dt}\right)^{-1}
=\frac{(g+2\cosh t)^2}{2g\cosh t+4}.
\qquad\text{(169.4)}
$$

$K$ is the curvature of the limiting deficit per comparison in the fractional coordinate $x$. The finite curvature in (169.2) uses unit steps of $q$. Their corresponding scales are $K$ and $N\kappa_N$, not $K$ and $\kappa_N$.

Set $u=2\cosh t\ge 2$. Then

$$
\frac{dK}{du}
=\frac{(g+u)(gu+8-g^2)}{(gu+4)^2}.
\qquad\text{(169.5)}
$$

At the symmetric reference, the factor deciding the initial sign is $2g+8-g^2=(4-g)(g+2)$. This gives three cases.

| Native count rule | Response as $\lvert x\rvert$ increases from zero |
|---|---|
| $1\le g<4$ | Curvature increases. |
| $g=4$ | The quadratic change vanishes; curvature increases at fourth order. |
| $g>4$ | Curvature decreases to a minimum, then increases toward exhaustion. |

For $g=4$, the exact difference is $K-3=(u-2)^2/(4u+4)$. For $g>4$, the minimum lies at $u_{\ast}=g-8/g$. The reversal occurs before the endpoint, not at a prescribed breaking extension.

**The same count rule admits initial stiffening and initial softening. What changes is how many subordinate realizations resolve no direction.**

The threshold four belongs to this three-class family in the large-ensemble limit. It is not a universal constant of elasticity.

## 169.6 A fluctuation measurement can select the branch

The derivative in (169.4) is also the variance of the signed subordinate read under the specified weighting:

$$
\frac{dx}{dt}=\langle y^2\rangle_t-\langle y\rangle_t^2.
$$

At the unbiased reference, define $s^2=\langle y^2\rangle_0$. Because $y$ takes only the values $-1,0,+1$,

$$
s^2=\frac{2}{g+2},\qquad
K(0)=\frac{1}{s^2},\qquad
g=\frac{2}{s^2}-2.
\qquad\text{(169.6)}
$$

For the admitted product measure the same $s^2$ is obtained from $\mathrm{Var}_0(q)/N$. In particular,

$$
\boxed{\text{Initial softening}\quad\Longleftrightarrow\quad
s^2<\frac13\quad\Longleftrightarrow\quad
\Pr_0(y=0)>\frac23.}
\qquad\text{(169.7)}
$$

Here the probability is the fraction of equally weighted native realizations in the specified class. Using a measured time fraction in its place requires the corresponding sampling condition. The fraction of observations with $q=0$ is **not** the fraction with $y=0$.

This is the connection to Addendum 161. The reciprocal fluctuations at the reference can be measured before applying the displacement whose nonlinear response is to be predicted. In the present construction we can go beyond identifying a fluctuation scale. We can predict the sign of the initial change in curvature.

The reason is visible in the count. When the neutral class dominates, a small bias can increase the participation of directionally resolved classes faster than it narrows the fluctuations around their new mean. The variance grows and its reciprocal falls. Near complete alignment, the alternatives disappear and the response stiffens again.

This is a comparison of fluctuation **amplitudes**. It does not assign a recurrence frequency.

## 169.7 Five binary distinctions and a numerical comparison

A concrete realization of the three classes begins with $m$ binary distinctions. Suppose the enclosing boundary reads a direction only when all $m$ agree. One realization is positive, one negative, and all mixed realizations lack a resolved orientation at this boundary. Then

$$
g=2^m-2.
$$

For $m=5$, the enclosing multiplicities are $1,30,1$. The five binary distinctions have not canceled in every mixed configuration. It is the unanimity rule that omits their direction. A majority rule on those same five distinctions would leave no neutral class at all.

For $g>4$, equations (169.4) and (169.5) give

$$
K_0=\frac{g+2}{2},\qquad
K_{\min}=4\left(1-\frac{4}{g^2}\right),\qquad
\frac{K_{\min}}{K_0}=\frac{8(g-2)}{g^2}.
\qquad\text{(169.8)}
$$

The five-distinction example yields

$$
s^2=\frac1{16},\qquad
\frac{K_{\min}}{K_0}=\frac{56}{225}=0.248889\ldots,
\qquad
|x_{\ast}|=\frac12\sqrt{\frac{g^2-16}{g^2-4}}\simeq0.497.
$$

These are three linked predictions: reference variance, relative minimum curvature, and the location of the minimum. A match to one does not establish the other two.

The finite counts can be checked without a continuous approximation. Start with $W_0(0)=1$ and zero elsewhere, and repeat

$$
W_{j+1}(q)=W_j(q-1)+30W_j(q)+W_j(q+1).
$$

Applying (169.2) to the integer coefficients gives the following results. The minimum is taken over $0\le q<N$.

| $N$ | $q$ at minimum curvature | $\kappa_N(0)/\min_q\kappa_N(q)$ |
|---:|---:|---:|
| 40 | 20 | 5.228 |
| 200 | 99 | 4.179 |
| 1,000 | 497 | 4.048 |
| $\text{Large-}N$ limit | $q/N\simeq0.497$ | 4.018 |

Buehler's principal supersonic existence results use the longitudinal stiffness ratio $k_1/k_0=1/4$. The five-distinction example differs from that ratio by about 0.44 percent. **The comparison was made with the target ratio already known.** Neither the choice of five nor the unanimity rule has been independently identified in the chain.

Moreover, the comparison uses the symmetric point and the minimum of a smooth curve. Buehler uses a bilinear law with two constant slopes. A small numerical difference between two ratios is not a small difference between two constitutive laws. To compare actual regions, the tip and far-field states must be identified independently.

## 169.8 From native curvature to elastic propagation

Let a physical calibration assign an energy $\epsilon$ per unit logarithmic deficit and a length $d$ per unit $q$. In a reversible read with $E=\epsilon N I(x)$ and displacement $L=Nd x$,

$$
F=\frac{\epsilon}{d}I'(x),\qquad
k=\frac{dF}{dL}=\frac{\epsilon}{Nd^2}K(x).
\qquad\text{(169.9)}
$$

Here $K(x)$ denotes (169.4) evaluated at the bias giving $x$. The physical stiffness ratio equals the curvature ratio only for matched calibrations. In a purely entropic isothermal comparison $\epsilon=k_{\mathrm B}T$. Buehler's undamped mechanical chain does not itself establish that thermal identification.

In a uniform nearest-neighbor chain the long-wave acoustic reference for spacing $a$, mass $M$, and tangent stiffness $k$ is $c=a\sqrt{k/M}$. With matched spacing and inertia, the two endpoint stiffnesses of the example would therefore give

$$
\frac{c_{\mathrm{stiff}}}{c_{\mathrm{soft}}}
=\sqrt{\frac{K_0}{K_{\min}}}
=\frac{15}{\sqrt{56}}\simeq2.00446.
$$

This step imports a stated mechanical calibration. The count calculation did not produce seconds, inertia, or meters. These acoustic references describe the longitudinal elastic branches; the separate substrate coupling must still be included to calculate the full wave spectrum of a bonded chain.

## 169.9 What is supersonic?

The moving crack tip is supersonic relative to the compliant, prestretched material. It is subsonic relative to the stiff longitudinal reference near the tip. The statement concerns advancement of the front. It does not require any individual atom to move at the speed of that front.

In Buehler's analytical interval, the stiff reference is twice the compliant reference. The same family of steady solutions can be written in either normalization:

| Reference for timing the advance | Crack speed divided by reference speed |
|---|---:|
| Compliant material | 1.949–1.955 |
| Stiff material | 0.9745–0.9775 |

A concrete comparison requires no microscopic clock assignment. Mark off the same length along the chain. During the time in which the front advances that length, a disturbance traveling at the compliant reference speed would cover just over half of it. At the stiff reference speed it would cover slightly more than the full length.

The change from supersonic to subsonic does not require a change in the speed of the crack. It requires us to say which material response supplies the reference.

## 169.10 A recurrence of the profile, an occurrence at the site

Addendum 168 insists that a break is an occurrence, not a recurrence. A steady crack supplies a particularly clear example of why this statement does not preclude a recurring comparison.

Let the displacement at site $i$ have the traveling form

$$
u_i(t_{\mathrm{phys}})=U(i-wt_{\mathrm{phys}}),
$$

with $w>0$ in sites per unit time. Then

$$
\boxed{u_{i+1}(t_{\mathrm{phys}}+1/w)=u_i(t_{\mathrm{phys}}).}
\qquad\text{(169.10)}
$$

After one site interval and the corresponding time interval, the same profile is readable relative to the new tip. The attachment left behind has not reformed.

**What recurs is the relationship to the front. What occurs is the loss of an attachment at a new site.**

The recurrence is exact in the comparison that permits translation by one site. At a fixed labeled site, the rupture remains a single event. This is a direct example of recursive replacement preserving a relationship without preserving the identity of its subordinate realization.

The translated profile supplies a period $1/w$ once a solution is specified. It cannot independently predict $w$: using that period to do so would time the crack against itself. An acoustic comparison supplies a separate reference.

## 169.11 The same scaling architecture as muscle

At active stall the muscle can continue to turn over ATP without shortening. During shortening we can separately measure a normalized switch recurrence $r$, a displacement calibration $d_M$, and the speed $V$ of the enclosing movement. Addendum 160 compares them through $V/(d_Mr)$. The coefficient $a_H/F_0$ enters the load dependence of this ratio; it is not the ratio itself.

Part I §3.9 and Addendum 160 distinguish the scale of a native comparison from the rate at which an enclosing distinction occurs. In the notation of (160.4),

$$
\mathcal S_{n+1|n}
=\frac{\lambda_{n+1}}{\lambda_n}
\frac{N_{\mathcal D_R}(\chi_{n+1})}{N_{\mathcal D_R}(\mathcal C_n)}.
$$

For a proposed fracture read, let $\ell_F$ denote the length per counted front advance and $r_F$ the number of such advances per unit time. For a specified reciprocal acoustic reference let $\ell_R$ be the distance a chosen phase advances per period and $r_R$ the corresponding frequency. Use the same frame, time interval, and material coordinate. Then

$$
\boxed{\mathcal S_F=\frac{v_f}{c_R}
=\frac{\ell_F}{\ell_R}\frac{r_F}{r_R}.}
\qquad\text{(169.11)}
$$

For the long-wave speed the acoustic product is taken in the long-wavelength limit. In a dispersive medium a phase reference must not be silently exchanged for a pulse or group velocity.

The numerical frequency of the acoustic wave can change with wavelength even if the product remains fixed. A Mach number therefore does not identify a unique microscopic clock. It reads the product of a length comparison and a rate comparison, as in Addendum 163.

For two material references the same advance satisfies

$$
\mathcal S_{\mathrm{soft}}
=\mathcal S_{\mathrm{stiff}}
\frac{c_{\mathrm{stiff}}}{c_{\mathrm{soft}}}.
$$

The count construction can supply a candidate ratio of the two acoustic references. It cannot by that fact select the fraction of either speed at which the front advances. Equation (169.11) establishes the form of the comparison. Identifying the native completed closure, residual asymmetry, and enclosing constraint independently would be required to establish the full recurrence-weighted law for this fracture domain.

## 169.12 What can be tested before the crack moves?

The numerical comparison with Buehler is the least independent part of the construction. The stronger test starts with the material at rest.

1. **Establish the classification.** Identify the positive, negative, and neutral reads without using mechanical stiffness to choose them. Check whether neighboring comparisons admit the joint combinations assumed in (169.1).
2. **Measure reciprocal fluctuations.** From the reference distribution estimate $s^2$. Test the predicted direction of the first nonlinear change against (169.7). If only the total $q$ is accessible, establish $N$ and test for correlations before substituting $\mathrm{Var}(q)/N$.
3. **Locate the minimum.** If $s^2<1/3$, use (169.6) to fix $g$. Predict both the minimum stiffness ratio and its location. Measure them on the reversible branch with no advancing crack. For small ensembles use the exact counts.
4. **Time the two relationships independently.** Measure the relevant acoustic references at the actual strains, then time the front across known intervals. Test whether the translating profile returns while the attachments it has passed remain broken.

If the independently established variance predicts softening and the matched reversible response stiffens, the proposed three-class read fails for that domain. If the stiffness comparison succeeds, the substrate breaking condition, the existence of a steady traveling solution, and its selection from initial conditions remain separate problems.

## 169.13 Conclusion

Addendum 168 asked how many ways an attachment could be last. The answer depended on whether the enclosure admitted any subset or required an ordered front. This addendum holds the front fixed and asks how many ways the elastic comparison can resolve no direction. The answer determines whether its initial curvature rises or falls in the specified family.

When the front advances, we encounter a second consequence of that same boundary dependence. An observer following an attachment counts one break. An observer following the tip can count repeated realizations of a translated profile. An observer measuring elastic propagation supplies a reference against which the directed advance can be either supersonic or subsonic.

**The same zero can admit different fluctuations. The boundary of a return determines what can be timed.** Neither is specified by the order in which the attachments break.

## References and canonical connections

1. R²D, Part I, §3.9; Part II, Chapters 7 and 11. Recurrence-weighted constraint and physical calibration.
2. R²D, Addenda 141 and 160–163. Local propagation; the distinction between background recurrence, native switch recurrence, and directed occurrence; ruler and clock calibration.
3. R²D, Addenda 165 and 167; Addendum 168, *Fracture: The Exhaustion of a Retained Multiplicity Landscape*, especially §§168.8–168.9.
4. Baker, J. E. (2022). Thermodynamics and Kinetics of a Binary Mechanical System: Mechanisms of Muscle Contraction. *Langmuir*, 38, 15905–15916. <https://doi.org/10.1021/acs.langmuir.2c01622>
5. Buehler, M. J. (December 11, 2026). *Supersonic fracture proved from the interatomic potential*. Preprint, especially §V, Theorems 5–6, and supplementary definitions S3 and S6. <https://www.alphaxiv.org/abs/2612.supersonic-fracture-interatomic-potential>
6. Buehler, M. J. *Multiscale fracture in Lean: supersonic cracks from the interatomic potential*. Accompanying proof library, in particular the speed intervals and qualifications on admissibility. <https://github.com/lamm-mit/multiscale-fracture-lean>
