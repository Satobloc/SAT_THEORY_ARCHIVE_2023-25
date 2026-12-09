# Whirligig / Donut: a geometric solver worth keeping

## A cross-draft definition, construction plan and application audit

**Status:** synthesis of working documents, with independent numerical checks—not a review of a finished theory. Source identifiers refer to `Whirligig_source_manifest.md`; detailed dispositions are in the accompanying ledger. Uploaded files and the existing worldline mini-app have not been changed.

## Executive conclusion

The useful core is a **curve-first geometric calculator**: encode two inputs by fixed rules, couple their curves through a precisely specified sphere/gimbal/track construction, and return a composite curve together with the mathematical operations that produced it. A single valid connecting construction is enough. Neither uniqueness nor independence from every conceivable alternative encoding is required.

The archive contains real ingredients for that calculator, but several different implementations have accumulated under one name. The strongest executable ingredient is a finite spectral-to-sphere codec followed by a prescribed Donut drawing mechanism. The strongest completed mathematical bridge is the sandboxed four-dimensional **inverse-forcing / elastic-foundation / SU(2)** construction. They should be retained as distinct modules, not represented as one already completed GR–QM solver.

Independent execution confirms the input codec to machine precision and reproduces the exact mathematical bridge. It also finds repairable defects in the Donut code: **28 of 16,000 default rays select a later wall intersection rather than the first; the default output is not closed; and the prescribed pin motion is not no-slip rolling.** These are implementation findings, not reasons to discard the underlying design.

The GR–QM work supplies a research objective and several proposed bridges, but not yet an explicit transformation with recovery maps and matched physical observables. Much of the archive's stronger language came from generated responses that skipped that construction. Removing those claims leaves a clearer and more useful tool.

---

## 1. What the tool is trying to do

The clearest statement of the goal occurs in *Redefining Success*: “take equation A and equation B, and get to a common equation from which both can be derived.” The physical picture in *Finding the Donut*, pp. 24–27, is not disposable decoration. It specifies the intended computation:

1. Put two closed input curves on a sphere.
2. Let two constrained followers track those curves.
3. Join the followers by a variable-length crossbar.
4. At its midpoint, rotate a perpendicular drawing direction.
5. Transport this assembly through a prescribed sphere/torus track mechanism.
6. Trace the drawing direction's intersection with the Donut.
7. Express the trace and its construction as equations, retaining a route back to the inputs.

That is a legitimate mechanical-computational design. The missing work is to establish exactly **which relations the mechanism preserves and how they are read back**, not to demand a unique answer or replace the whole picture with a generic fitted field.

### Recommended definition

> **The Whirligig is a fixed geometric construction and search procedure that takes two encoded mathematical inputs, generates an admissible joint curve through constrained transport and projection, and returns the curve's defining equations together with a certificate describing the relation it establishes between the inputs. The Donut is its sphere–gimbal–torus realization; the Universal Indicatrix is its scale–rotation trajectory representation.**

This is a proposed consolidated definition, not a theorem already proved throughout the archive. “Certificate” simply means that another person can follow the construction, recover the promised information and check its residuals.

### What counts as success depends on the requested job

- **Geometric combination:** the trace satisfies the prescribed mechanical constraints.
- **Recoverable joint encoding:** both finite input records can be decoded from the declared output package.
- **Common parent:** specified reductions of one system reproduce both input equations or specified solution families.
- **Dynamical equivalence:** a map intertwines the two evolution laws, with a stated domain and inverse or quotient convention.
- **Physical unification:** the common model also gives the appropriate observables, causal structure, regimes and dynamics.
- **Experimental validation:** independent measurements agree with predictions not inserted through calibration or inverse design.

These are different deliverables. A construction can succeed at the first two without failing merely because it does not yet achieve the fifth. Conversely, a successful drawing is not itself a certificate for all six.

## 2. One project, several mathematical modules

The drafts are attempts to develop one instrument, not independent confirmations. Their strongest parts fit together as follows.

### A. The mechanical Donut

A sphere in a toroidal enclosure, two input grooves, a moving crossbar, an orthogonal rotating pen or laser, and an annular transport constraint. This is the most concrete account of the proposed calculator. [S01, S06, S16]

The original *Great Annulum* includes a self-intersection anchor and an antipodal self-tangent condition; the narrative also calls for an even number of annular circuits per carrier circuit. Those are genuine design choices. The Python implementation instead uses a simple great-circle contact frame and a noninteger ratio, 43/11. It is therefore **one formalized variant**, not an exact implementation of every historical constraint.

### B. The Universal Indicatrix (UI)

The generator

\[
y(\lambda)=r(\lambda)\,\mathcal R(\lambda)x_0,
\qquad x_0\in S^3,\quad \mathcal R\in SO(4)
\]

represents a nonzero four-dimensional curve by radius and direction. It is a sensible general-purpose trajectory interface. A smoothly chosen moving frame supplies a rotation history; different frame choices can encode the same curve. An implementation needs one fixed convention, not a proof that no alternative convention exists. At zeros of the curve, use separate patches or a declared continuation rule. [S08, S11, S14]

### C. A variational search model

The bending-plus-shell-plus-target functional provides an explicit candidate rule for selecting curves. It is separate from the currently frozen Donut kinematics. No minimization is performed by the supplied Python solver. [S11, S12]

### D. A holonomy-based comparison variant

The canon/ReDonut materials explore relative frame transport and holonomy as a relational output. That is useful when the equations genuinely determine connections or transported frames. It needs basepoint alignment, gauge conventions, path ordering and branch handling. It should not silently replace the physical crossbar mechanism. [S02, S03]

### E. Sector-specific physics adapters

Particle masses, CP quantities, pulsars, neutrinos and proposed electrogravitational experiments are proposed uses of the geometric machinery. Most currently lack the complete chain from encoded inputs through solved geometry to independently checked observables. They belong in an application registry, not in the universal tool's definition. [S01, S09–S14]

**Architectural decision:** keep these modules interoperable through explicit maps. Do not insist that the entire instrument be expressed as one giant Lagrangian. The user's preference in *Finding the Donut*, pp. 19–23—**Lagrangian plus UI**, with transparent connections—is viable.

## 3. A precise, buildable curve-first construction

Here is the strongest practical version supported by the archive. It preserves the mechanical picture instead of substituting an unrelated inference engine.

### 3.1 Declare the input object

“Equation” may mean a formula, a sampled field, a particular solution or a family of solutions. Record which one enters the machine, including domain, boundary conditions, units and parameterization.

For the supplied executable, the inputs are **finite sampled velocity fields**. The encoder does not receive an arbitrary PDE and derive its solutions. This distinction determines what can legitimately be recovered afterward.

### 3.2 Encode the input record on the sphere

Fix an ordered finite spectral representation \(c_1,\ldots,c_K\), with a support/index map. Serialize it into a one-dimensional trigonometric polynomial, schematically

\[
f(\theta)=\sum_{j=1}^{K}
[\Re(c_j)\cos j\theta+\Im(c_j)\sin j\theta],
\]

with the declared normalizations. Use

\[
\chi_N(\theta)=\chi_0+\Delta\chi\tanh(g f_N(\theta)),
\qquad
\chi_S(\theta)=\pi-[\chi_0+\Delta\chi\tanh(g f_S(\theta))]
\]

and the spherical embedding

\[
\gamma(\theta)=a(\sin\chi\cos\theta,
\sin\chi\sin\theta,\cos\chi).
\]

The bounded latitude map gives smooth, closed, pole-winding grooves. Decode by inverse tanh, Fourier recovery and the support map. Preserve the coefficient norm and normalization factor: they carry real information, not expendable bookkeeping.

This can encode a finite record into a curve without pretending that a single physical trajectory is the entire original dynamical law. The codec is a serialization construction; its usefulness for discovering relations must be assessed separately.

### 3.3 Specify the moving assembly

Let \(C(\tau)\) be the sphere center and \(Q(\tau)\in SO(3)\) its orientation. With declared traversal laws \(\alpha,\beta\), set

\[
A=C+Q\gamma_N(\alpha),\qquad
B=C+Q\gamma_S(\beta),
\]
\[
M=(A+B)/2,\qquad d=(B-A)/\|B-A\|.
\]

Transport a perpendicular frame \((n_1,n_2)\) along the direction path \(d(\tau)\), using the supplied minimal-rotation/Bishop-style rule or a continuously specified equivalent. Set

\[
v(\tau)=\cos\phi\,n_1+\sin\phi\,n_2.
\]

The drawing curve is

\[
\boxed{\Gamma(\tau)=M(\tau)+\mu_*(\tau)v(\tau)}
\]

where \(\mu_*\) is the **smallest positive** intersection parameter with

\[
F_T(x,y,z)=(x^2+y^2+z^2+R^2-r^2)^2
-4R^2(x^2+y^2)=0.
\]

This already is an equation of the output curve. A later unconstrained ODE fit is **not required** to give the trace mathematical meaning. Several historical assistant responses incorrectly made such fitting seem necessary.

The remaining tasks are branch continuity, grazing events, valid contact geometry and the recovery certificate. A physical pen, a laser and a mathematical ray need not have identical contact constraints; choose the intended realization explicitly.

### 3.4 Add search only where needed

If closure or minimum bending is required, solve for allowable traversal, track or pen-control histories subject to the construction's constraints. Do not label externally prescribed histories as optimized.

For a regular spatial curve, a parameter-independent bending criterion is

\[
\int\kappa_g^2\,d\ell
=\int\frac{\|\Gamma'\times\Gamma''\|^2}
{\|\Gamma'\|^5}\,d\tau.
\]

This requires nonzero speed and smooth branches. The simpler \(\int\|\Gamma''\|^2d\tau\) is also a legitimate **parameter-fixed** objective, but it is not the same functional. Fix speed, duration or parameter conventions to prevent the optimizer from winning merely by slowing down.

Test output position closure and, when requested, tangent closure. Full ball/frame return is a stronger optional requirement. A closed output may coexist with a nonclosed lifted state; conversely, a periodic carrier does not establish that the output closes.

### 3.5 Return a recoverable result package

At minimum return the input type, encoding convention, scale/support metadata, controls, frame convention, explicit trace equation and verification residuals. For a common-parent claim, include the actual reduction maps.

There is no requirement that the final torus trace alone be an injective encoding of everything. But if recovery depends on side information, say so and preserve it. In the current implementation, the inverse test stops at the **input sphere curves**, before the many-to-one mechanical projection. A decoder from \(\Gamma\) to both inputs is not supplied.

## 4. What the uploaded program actually establishes

Both solver uploads are byte-identical. The notebook imports the original unchanged and adds diagnostics absent from its own report. [S04, S05]

### 4.1 The finite codec works well in its safe regime

At the defaults, the retained counts are 1 and 240 complex coefficients. Relative field reconstruction errors are:

- A: **2.12 × 10⁻¹⁶**;
- B: **5.28 × 10⁻¹⁶**.

Replacing stored original coefficient **values** with NaNs while keeping their count leaves the A decoder accurate: it reconstructs from the curve and the declared support/scale metadata, rather than secretly copying coefficient values.

There are nevertheless explicit limits:

- Positive scaling of the field leaves the normalized sphere geometry unchanged; U and 2U give exactly the same groove. Their retained norm metadata differs by two.
- The threshold discards small coefficients. The claim is exact recovery of the retained finite representation to numerical precision, not arbitrary continuous-field recovery.
- The accepted Nyquist boundary \(K=M/2\) loses sine information. A small accepted test gives relative error **0.7071**. Require \(K<M/2\), or implement Nyquist handling separately.
- The zero field is rejected and needs an explicit representation.
- The exported NPZ contains original fields and coefficients, but does not separately save every scale/shape item expected by the current decoder. It is not a standalone curve-only archive format.
- The normalization uses a sampled maximum, not a proved continuous supremum. The tanh remains bounded, but conditioning and overshoot need their own checks.

These are straightforward engineering obligations, not an objection to encoding data geometrically.

### 4.2 A small surface residual is not enough

The default torus polynomial residual is **2.84 × 10⁻¹⁴**, and the pin residual is **8.90 × 10⁻¹⁶**. However, checking every default ray against the torus quartic finds **28 wrong first-hit selections out of 16,000**, with maximum ray-parameter error **2.427**.

The reason is the torus's nonconvexity. A ray can leave one tube segment, pass through the hole and enter another. Expanding a bracket until its endpoint is outside, then bisecting by an inside/outside sign, need not select the first crossing.

A transparent counterexample has \(R=.65,r=.55\), origin \((.65,0,0)\), direction \((-1,0,0)\). Its positive intersections are **0.55, 0.75 and 1.85**. The code returns **1.85**, not 0.55. Default radii also exhibit the defect; it is not restricted to this example.

**Repair:** enumerate and polish positive real quartic roots, choose the smallest valid root, and monitor tangencies and branch changes. A small wall residual only certifies *some* intersection.

### 4.3 The output is not closed at the default endpoint

After \(\tau=2\pi\), the point gap is **0.53826** in code units. Refining to 128,000 samples gives **0.52256**, not an approach to zero. The endpoint depends on discretized frame transport, so coarse-resolution differences should not be mistaken for a convergence certificate. The orientation Frobenius gap is **0.79686** at every common endpoint convention.

The body annulus changes by \(-2\pi(43/11)\); the ball therefore has no one-lap orientation return. Eleven carrier laps restore this rational annular phase, but **do not by themselves prove output closure**, because transported-frame holonomy and other controls must also be checked. The original requested even-multiple annular rule is a different constraint.

**Repair:** implement a closure solve, with explicit point/tangent tolerances and optional lifted-state conditions. Do not infer closure from integer input traversal rates alone.

### 4.4 Pinning is implemented; no-slip rolling is not

For the code's frame convention, let \(\gamma\) be the body annulus angle and \(\psi\) the carrier angle. Differentiating the contact-frame relation gives

\[
\Omega_z=\dot\psi-\dot\gamma.
\]

The material velocity at the outer contact is

\[
v_{\rm contact}=[R\dot\psi+a(\dot\psi-\dot\gamma)]e_\varphi.
\]

The uploaded choice \(\dot\psi=1,\dot\gamma=-(R+a)/a\) gives **2(R+a)=4.3**, confirmed numerically as **4.299998**. A fixed-wall no-slip condition at that particular contact instead requires \(\dot\gamma=(R+a)\dot\psi/a\).

That sign repair is only for the stated single contact. The default sphere radius also equals the torus tube radius, creating additional contact considerations. Do not claim a full rigid-body rolling model merely by fixing one sign.

The clean interim description is **prescribed annulus-and-pin kinematics**, which remains a valid digital geometric mechanism. A physical rolling implementation needs the actual contacts, allowed slip, support and drive specified.

### 4.5 It is not yet a Navier–Stokes equation solver

The trial fields are

\[
A=(\sin z,0,0),\qquad
B_\epsilon=(-\sin y/D,\sin x/D,0),
\quad D=\epsilon^2+2-\cos x-\cos y.
\]

Both are divergence-free. That is useful, but insufficient to certify stationary NS solutions.

For A, advection vanishes and \(\Delta A=-A\): \(e^{-\nu t}A\) solves the unforced viscous time-dependent equation, whereas holding A fixed requires forcing for \(\nu>0\).

For B, write \(\psi=\log D\), \(B=(-\psi_y,\psi_x,0)\) and \(\omega=\Delta\psi\). The pressure-eliminated steady unforced residual is

\[
B\cdot\nabla\omega-\nu\Delta\omega.
\]

At \(\epsilon=.35\), analytic evaluation on a shifted 96 × 96 grid gives RMS **0.28154** for \(\nu=0\) and **2.24928** for \(\nu=.1\): these are not steady unforced solutions. They can still be valid initial data for an appropriate evolution problem.

The supplied program has no viscosity input, pressure solve, time evolution or PDE residual. Its current achievement is a **finite-field geometric encoding and trace generator**, not NS solution finding or regularity proof.

![Two separate audit outputs: uploaded Donut trace, and synthetic exact-model sidebands](Whirligig_diagnostics.png)

*Left: sampled uploaded output, including its unclosed endpoint and uncorrected ray selections; a display, not proof of curve smoothness. Right: an independently solved linearized four-dimensional model, not the same mechanical simulation. All values are synthetic.*

## 5. The strongest existing bridge: the exact-backhall construction

The sandboxed note is the most disciplined mathematical result in this upload set. Its narrower claims survive independent recomputation. [S12]

### 5.1 The source action and exact orbit

For periodic, dimensionless \(s\), fixed target G and positive \(\kappa,k\), take

\[
J[H;G]=\int_0^{2\pi}\left[
\frac\kappa2\|H''\|^2+
\frac{\lambda_s}{2}(\|H\|^2-R^2)^2+
\frac k2\|H-G\|^2\right]ds,
\qquad \lambda_s\ge0.
\]

Its Euler–Lagrange equation is

\[
\kappa H^{(4)}+2\lambda_s(\|H\|^2-R^2)H+k(H-G)=0.
\]

Choose

\[
H_0=(a\cos ms,a\sin ms,b\cos ns,b\sin ns),
\quad a^2+b^2=R^2.
\]

Then the deliberately designed target

\[
\boxed{G_*=H_0+(\kappa/k)H_0^{(4)}}
\]

makes H₀ an exact solution. This is constructive inverse design, not a prediction of the drive.

### 5.2 An independent strengthening: unique global minimum for this target

The note proves positive second variation and a strict local minimum. Its specific construction actually permits a stronger result. Holding G* fixed, expand about H₀ and use periodic integration by parts and the source equation:

\[
\boxed{
J[H_0+\eta;G_*]-J[H_0;G_*]
=\int_0^{2\pi}\left[
\frac\kappa2\|\eta''\|^2+
\frac k2\|\eta\|^2+
\frac{\lambda_s}{2}
(2H_0\cdot\eta+\|\eta\|^2)^2
\right]ds.}
\]

Every term is nonnegative, and \(k>0\) makes the difference strictly positive for any nonzero periodic \(\eta\in H^2\). Thus **H₀ is the unique global minimizer for this particular fixed, inverse-designed target**. The notebook checks the identity to **3.61 × 10⁻¹⁶** for a test perturbation.

This extension does not imply uniqueness of every Whirligig problem and is not a uniqueness requirement imposed on the broader tool.

### 5.3 What the curvature identity means

The exact identity

\[
R^2\|H_0''\|^2-\|H_0'\|^4
=a^2b^2(m^2-n^2)^2
\]

measures R² times squared tangential acceleration for this constant-speed family. For nonzero speed v, its intrinsic geodesic curvature satisfies

\[
\kappa_{\rm geo}^2=
\frac{a^2b^2(m^2-n^2)^2}{R^2v^4}.
\]

This is a clean geometric diagnostic: equal absolute windings give great-circle motion; unequal ones give genuine two-frequency bending. It is not automatically a quantum eigenvalue.

### 5.4 A real, restricted operator equivalence

The beam-on-elastic-foundation model

\[
EI\,w_{xxxx}+K(w-g)=0
\]

has periodic Fourier response

\[
\frac{w_j}{g_j}=\frac{1}{1+\alpha j^4},
\qquad
\alpha=\frac{EI}{K}\left(\frac{2\pi}{L}\right)^4.
\]

On the selected shell-respecting orbit the Whirligig has exactly this transfer, with \(\alpha=\kappa/k\). If \(\lambda_s=0\), the whole corresponding linear operator has this beam form; with \(\lambda_s>0\), general off-shell perturbations introduce additional coupling.

The map is useful and testable. From one independently commanded source/response harmonic infer

\[
\alpha=(g_m/w_m-1)/m^4;
\]

then predict another harmonic with no new stiffness fit. Prescribing G independently is crucial: recovering it afterward from the response would turn the test into an identity.

### 5.5 The SU(2) lift is valid, without proving quantum dynamics

Writing \(z_1=(H_1+iH_2)/R\), \(z_2=(H_3+iH_4)/R\), set

\[
U=\begin{pmatrix}z_1&-\bar z_2\\z_2&\bar z_1\end{pmatrix}.
\]

Then \(U^\dagger U=I\), \(\det U=1\), and

\[
\|H''\|^2=\frac{R^2}{2}\operatorname{tr}(U''^\dagger U'').
\]

This gives an explicit translation between curve and matrix representations. The correct groups are \(S^3\simeq SU(2)\), generating rotations in SO(4), and \(\mathrm{Spin}(4)\simeq SU(2)_L\times SU(2)_R\). Neither SU(4) nor a global SO(3)–SU(2) isomorphism follows.

### 5.6 Recomputed numbers and a useful nonlinear signature

For \(m=2,n=3,a=b=1/\sqrt2,R=1,\kappa=.02,k=1,\lambda_s=5\):

- source amplification factors: **1.32 and 2.62**;
- curvature defect: **6.25**;
- action: **7.330592297886**;
- analytic equation residual: **3.33 × 10⁻¹⁵**;
- fourth-difference vector errors: **0.20747, 0.05193, 0.01299, 0.00325** on 128–1024 points;
- SU(2) unitarity/determinant errors: below **7 × 10⁻¹⁶**.

Linearization gives

\[
[\kappa D_s^4+k+4\lambda_sH_0H_0^T]h=kf.
\]

For \(f=\cos(s)e_1\), the first coordinate has amplitudes **0.577131** at winding 1 and **0.0753501** at winding 3; the third coordinate acquires **0.1495585** at winding 2. The latter is absent from the uncoupled beam. The 128-point iterative and 64-point dense solves agree on that cross-plane amplitude within **9.3 × 10⁻¹⁵**.

The first plane contains only odd Fourier modes and the second only even modes for this parity class, confirmed numerically to roundoff. This is a genuine conditional signature of the proposed four-channel shell coupling. It becomes an experimental prediction only after an apparatus realizes and independently characterizes that coupling.

## 6. GR–QM: preserve the ambition, replace the missing bridge

### 6.1 The defensible objective

The tool could help find **one explicit mathematical route** between a relativistic model and a quantum model, or construct a nontrivial common parent with stated reductions. The route need not be unique, short or globally invertible across both entire theories.

This is much closer to the user's stated goal than either extreme found in earlier generated responses: “all curves already unify physics” or “nothing counts without a universal canonical equivalence.” Neither is the right requirement.

### 6.2 Why the current headline proof does not establish that route

The podcast's worldline-universality argument, approximately **14:00–23:50**, moves from “a sufficiently elaborate curve can encode events and properties” to “GR and QM therefore admit a common consistent physical dynamics.” The missing step is explicit structure preservation.

A finite record can indeed be serialized into a curve. But a decoding convention can serialize mutually inconsistent rule sets too. Common representability does not show that their dynamical constraints admit a joint realization.

There is also a narrower physical issue: an ordinary future-directed timelike worldline cannot pass through arbitrary spacelike-separated events. A serialization curve need not be a realizable particle history. Distinguish those roles rather than abandoning either one.

The existence of a coherent physical relationship remains a **research premise or philosophical motivation**, not a result established by this encoding argument. No debate about the user's philosophy is needed to state the computational obligation.

### 6.3 The proposed curvature–Laplacian hinge needs reconstruction

The summaries identify relativistic geodesic curvature, extrinsic curve bending and S³ Laplace–Beltrami eigenvalues. They are different objects:

- a spacetime geodesic has zero covariant acceleration in its own metric;
- \(\|H''\|^2\) depends on embedding and parameter choice unless appropriately normalized;
- a Laplacian acts on functions over a manifold, not on the coordinates of an arbitrary one-dimensional orbit.

On a round S³,

\[
-\Delta Y_l=\frac{l(l+2)}{R^2}Y_l
\]

is a valid spectral fact. It does not imply that a chosen worldline bending scalar equals that eigenvalue. Equality of one number would still not prove equivalence of operators, domains, degeneracies or observables.

The displayed hydrogen-style projection

\[
P(K)=\frac{\hbar^2}{2m_eR^2K},\qquad K=n^2/R^2,
\]

also loses an energy scale: \(\hbar^2/m_e\) has units of energy times length squared, not energy. A repaired hydrogen model needs a dimensionally correct Hamiltonian or independently derived energy map, appropriate boundary conditions and a derived Coulomb/length scale—not just insertion of a desired \(1/n^2\) pattern. [S11, S13]

### 6.4 The Euclidean/Lorentzian step must be explicit

The UI's ordinary norm and SO(4) rotations are Euclidean control geometry. They may still be used as a representation of a relativistic model, provided the encoding carries the Lorentzian metric, causal restrictions and time convention into the decoder.

Two current shortcuts do not do that:

1. Substituting a Minkowski norm into the Euclidean S³ normalization fails for null or spacelike directions without a different construction.
2. An ensemble \(\langle vv^T\rangle\) is positive semidefinite. Its ordinary inverse, when it exists, is positive definite. It cannot produce Lorentzian signature by inversion alone.

An additional projection/signature rule can be postulated and tested. It must be labeled as added structure, not described as already derived from the positive covariance matrix.

The UI energy also needs a choice. With \(\Omega=\mathcal R'\mathcal R^{-1}\), the curve speed satisfies

\[
\|y'\|^2=(r')^2+\|\Omega y\|^2,
\]

not generally \((r')^2+r^2\|\Omega\|_F^2\). Rotations in the stabilizer can change the full frame's angular norm while leaving the point unchanged. Either assign physical meaning to the full frame or use the point-trajectory kinetic term.

### 6.5 A common-parent repair the archive specifically needs

A generated construction in *Redefining Success* writes

\[
\dot z=(f(x),g(y))+C(x,y)
\]

on \(X\times Y\), while requiring both coordinate projections of C to vanish. **Those conditions force C=0.** Cross terms do not evade this; they still have x and y components. Minimizing coupling size then simply returns the uncoupled product.

The repair is not to prohibit a common parent. It is to use the correct design:

- add auxiliary geometric state q and specify non-coordinate observation maps;
- recover A and B on declared invariant sectors, restrictions or controlled limits; or
- find an invariant relation \(\Phi(x,y)=0\) satisfying \(D_x\Phi f+D_y\Phi g=0\).

For example, if \(y=T(x)\), the exact relation condition is \(DT(x)f(x)=g(T(x))\). A set-valued or higher-dimensional relation is equally acceptable when that is the intended result. The task is to exhibit **one** and verify it.

### 6.6 The next GR–QM benchmark should be small and explicit

A useful first bridge is classical geodesic motion and a quantum particle on the **same declared round S³**. The geometry supplies the classical kinetic Hamiltonian and the Laplace–Beltrami operator. If one chooses

\[
\widehat H=-\frac{\hbar^2}{2M}\Delta_{S^3},
\]

its spectrum is \(\hbar^2l(l+2)/(2MR^2)\). That would exercise geometric encoding, operator translation, units and mode recovery in a controlled model.

**Important:** this is a proposed benchmark, not a new computation performed here; the quantization rule is an explicit input. It is neither Schwarzschild gravity nor a derivation of quantum mechanics from GR. Its value is to establish a complete, inspectable translation before claiming a stronger one.

For a genuine GR–QM application, then specify the actual relativistic background, state spaces, boundary conditions and target quantum operator. The deliverable should include:

1. the two original equations and the precise objects encoded;
2. the generated common geometry and controls;
3. the maps recovering each equation or solution family;
4. residuals showing evolution/reduction consistency;
5. matched physical observables and their regime of validity;
6. an inventory of assumptions imported rather than derived.

Neither topological winding nor an SU(2) lift alone supplies quantum probabilities, spin-statistics or Einstein dynamics. Path-family calculations additionally need a measure, action/phase weighting, boundary conditions and convergence treatment. Adding these explicitly is legitimate; claiming they appeared automatically is not.

## 7. Other uses: what survives and what must wait

### Geometric computing, visualization and constrained design — retain

The codec, UI controls, mechanical trace and exact inverse-forcing sector can support trajectory synthesis, geometric comparison, constrained curve design and teaching. These are real uses even before physical unification. Quantitative claims of faster or simpler derivations require benchmarks; none is demonstrated by generated praise.

### Elastic response and coupled-mode engineering — strongest near-term application

The beam transfer, held-out harmonic relation and parity-resolved sidebands provide an actual calculation and falsification path. Start with a digital four-channel realization; then consider a driven elastic analogue with independently known source and measured response. Do not call its synthetic output a measurement.

### Holonomy and topological comparison — retain with repairs

Relative holonomy can be informative after identifying basepoints/fibres and a gauge convention. Use path-ordered transport for noncommuting matrices. A plain integral of frame-form differences is not general nonabelian relative holonomy.

Also repair the archive's shortcuts: flat connections may have global holonomy on a nonsimplyconnected base; nonzero curvature does not force every chosen loop pair to differ; a scaled Maurer–Cartan form \(A=\epsilon\omega\) has \(F=\epsilon(\epsilon-1)\omega\wedge\omega\), so \(\epsilon\ne0\) alone is insufficient. Matrix logarithms need branch conventions, and a three-component Lie-algebra mismatch needs an explicit map before becoming two torus drift rates.

### Flattening and harmonic comparison — retain the distortion field

The user's flattening intuition is useful. For

\[
X(u,v)=((R+r\cos v)\cos u,(R+r\cos v)\sin u,r\sin v),
\]

\[
ds^2=(R+r\cos v)^2du^2+r^2dv^2.
\]

The code's coordinates \(U=Ru,V=rv\) therefore have metric

\[
ds^2=\left(1+\frac rR\cos(V/r)\right)^2dU^2+dV^2.
\]

This explicitly describes the distortion. A tensor field is indeed a field; earlier assistant objections on that point were unhelpful. The embedded donut is not intrinsically flat: its Gaussian curvature is \(\cos v/[r(R+r\cos v)]\). Keep seams, winding data and this metric when flattening rather than treating the image as an isometric unrolling.

A single closed torus orbit also does not recover arbitrary two-dimensional Fourier data: along \((u,v)=(p\tau,q\tau)\), mode \((j,k)\) reduces to frequency \(jp+kq\), causing aliasing. Knot class or winding is a useful descriptor, not a lossless fingerprint of an arbitrary equation.

### Nuclear masses, helium effects and CP quantities — keep as application specifications

The He-3/Tc-98 smoothing, Jarlskog-shadow, 17 mK and 0.0196 fm claims do not arrive with solved configurations, derivation logs or independently matched measurements in this set. The framework JSON's alleged He-3 numerical solution is explicitly a **“thought test”**, with equations “solved numerically (simulated here).” It is not execution evidence.

The dimensional-anchor story also needs repair: \(R_\infty=\alpha^2m_ec/(2h)\) is one relation, not an independent determination of every quantity on its right. A dimensional calibration does not change the value of the fixed dimensionless expression \(B=3/(4\pi)\). The displayed proton/electron expression \(3(1+8.2\times10^{-5})/(2B^5)\) evaluates to roughly **1934.5**, not 1836. Such mismatches need revised derivations, not stronger “snap” language. Also, 270° is \(3\pi/2\), not \(3\pi/4\).

Define the missing maps—braid geometry to energy, smoothing as a computed functional, flavour/sector conventions—and retain numbers as targets or provisional outputs until recomputed. These claims are not necessary for the geometric calculator to function.

### Pulsars, dark matter and relativistic thresholds — retain as hypotheses

The Vela/glitch, critical-speed and luminosity claims are not accompanied by a fitted radial model, input dataset, uncertainty propagation or independent solver output. Repackaging them as letters and abstracts in *ST–QM–GR–SM* does not add independent derivations. A pointwise visibility formula is not a stellar luminosity calculation; \((.2387/.4847)^2\approx.2425\) implies about 75.7% reduction for that formula, not an exact universal 80%.

### Electrogravity and rotational history — do not promote to apparatus predictions yet

The battery/centrifuge proposal is a genuine proposed use, but the generated fractional mass-shift range of **10⁻⁹–10⁻¹²** is not derived from a complete constitutive law. The same discussion mixes a raw tension measured in newtons with other gravitational quantities and, elsewhere, subtracts that force from a positional target G. Those are model-typing failures, not precision issues.

Before designing a detection experiment, derive a dimensionally consistent force or mass observable, its dependence on voltage/spin/history and ordinary electromagnetic, thermal and mechanical backgrounds. No anomalous gravitational effect or safe operating design is established by the archive. Comparing old and new turbines alone would confound many ordinary changes.

## 8. Consolidation and completion order

### Keep as the core

1. Fixed curve-first encoding and explicit metadata.
2. The literal groove–crossbar–rotating-readout mechanism as one well-defined construction.
3. UI radius/rotation controls with a declared frame convention.
4. Exact parametric output equations; no compulsory post-hoc equation guessing.
5. The sandboxed inverse-forcing theorem, beam transfer and SU(2) map.
6. Residual-based acceptance and explicit restrictions on each claimed relation.

### Repair before extending the Donut implementation

1. Correct first-hit root selection and add tangency/continuity diagnostics.
2. Resolve prescribed pinning versus physical no-slip rolling, and equal-radius contacts.
3. Make zero-field/Nyquist behavior and metadata serialization robust.
4. Add resolution tests for frame transport and geometric observables.
5. Implement the requested closure/search problem rather than implying it has already been solved.
6. Demonstrate recovery from the declared final result package; distinguish that from a trace-only inverse.

### Keep separate pending evidence

The broad GR–QM “hinge,” hydrogen inversion, Lorentz-signature emergence, nuclear/flavour constants, stellar effects and electrogravity remain **named placeholders with specific mathematical obligations**, not discarded ideas and not established consequences.

### Recommended next completed example

Use the exact four-dimensional forced orbit as the first end-to-end relation certificate: input action and independently specified drive, explicit orbit, beam-reduction map, SU(2) representation, held-out harmonic and perturbation-sideband residuals. That example is already largely available and has now been independently checked.

In parallel, repair the mechanical Donut and demonstrate a modest two-input round trip. Only then use the same certificate structure on a chosen relativistic/quantum pair. This builds the intended instrument without relying on the archive's most ambitious unsolved claims.

## Bottom line

**The Whirligig is worth retaining as a geometric relation-finding instrument. Its construction is substantially more concrete than the slogans surrounding it, but its implemented guarantees are narrower than those slogans.** The most productive consolidation is not to abandon the sphere and Donut, nor to announce unification from their existence. It is to preserve the mechanism, make every encoding and recovery step explicit, repair the observed numerical defects, and develop a library of small, exact connecting constructions—starting with the one that already works.

### Accompanying files

- `Whirligig_claim_and_equation_ledger.csv` — claim-by-claim selection, repair and promotion criteria.
- `Whirligig_independent_checks.ipynb` — executed, reproducible numerical audit and independent exact-model calculations.
- `Whirligig_numerical_checks.csv` — machine-readable metrics from that notebook.
- `Whirligig_diagnostics.png` — the two-panel diagnostic shown above.
- `Whirligig_source_manifest.md` — provenance, source roles and reading coverage.
