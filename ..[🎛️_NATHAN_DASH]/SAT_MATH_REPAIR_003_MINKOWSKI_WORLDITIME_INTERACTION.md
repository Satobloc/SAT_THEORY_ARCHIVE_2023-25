# SAT-MATH-003 — Covariant worldline/timesheet kinematics and interaction map

**Date:** 2026-12-11  
**Status:** ACTIVE SOURCE-LED GEOMETRY RECONSTRUCTION / FIRST COVARIANT MAP WRITTEN  
**Scope:** Formalize established Minkowski kinematics in the minimal worldline/timesheet picture, preserve the source's later move from angle-proxy to interaction, and define the typed interface that a genuine energy-transfer law must fill.

## 1. Source sequence — preserve the successive constructions

### 1.1 The July 3 SAT source

**SAT ALL TOGETHER SYNTHESIS.txt**, blob **86cf006ca5ebf58263552c7515a9c9d575caae37**, is the primary source for the verbal construction. It begins with the two elements of the Minkowski diagram: a particle worldline and a three-dimensional timesheet/resolving surface.

The source identifies the worldline/timesheet relationship as the geometric representation of kinematics. It then proposes the intersection angle as a correlate of motion and explores whether particle properties can be represented through worldline oscillation, helices and braids.

The source explicitly marks internal oscillation/helix, triple braid, meson double braid, nested spin/flavor coils, active-boundary interpretation and energy-transfer mechanism as successive representational choices or hypotheses. They must not be flattened into axioms of the initial two-primitive map.

The source then proposes that the timesheet be an active participant: it transfers energy to worldlines, and worldline disturbances should produce a reciprocal deformation of the timesheet. It describes resistance/friction as an intuitive picture but leaves the exact interaction mechanism open. In the later discussion it clarifies that the mass ratios belong in the geometry of the worldlines; mutual filament/timesheet distortion should be derived from that structure, not used to manufacture mass scales backward.

### 1.2 The later angle-to-interaction correction

**SRENA SAT2.txt**, blob **fe01fc85b1874c1573843724f035ee292fd48961**, is a role-labelled flat transcript and companion to the Saucepan export **saucepan_complete_chat_log_103_msgs.json**, blob **d9a25072ed462c714cdd04f2fb1bce4860d4b12d**. The transcript is a source locator; its role labels are not cryptographic identity authentication.

The sequence in that text is important:

1. A simplified 1D worldline/3D-timesheet picture is used first.
2. An assistant then overstates the angle proxy as “mass is the intrinsic angle.”
3. The next user-labelled intervention explicitly says to model mass differently: **instead of the angle alone, posit an interaction**, with the possibility that the moving timesheet carries energy.
4. A later user-labelled intervention requires the timesheet to respond to the force it exerts: it may slow, bend or both. The user then reintroduces helices and braids, still setting tubes aside at that stage.

The 2026-10-29 Hale/Srena source-gap report records an additional intervening turn missing from the 103-message JSON export. It says the user specified 90° measured from the sheet as the zero-transfer baseline. Because that exact turn is absent from the JSON export, treat this as a recovered cross-witness report, not as an independently re-authenticated raw message. Geometrically, a tangent perpendicular to a sheet is parallel to its normal; this is consistent with the zero-relative-motion limit derived below.

### 1.3 Current governing geometry

HsH's [Primary Operational Guideline, 2026-11-08](https://github.com/Satobloc/HsH/blob/main/WORKSPACES/COMMON/NATHAN_DIRECT_2026-11-08_METHODOLOGY_AND_MODEL_OVERVIEW.md) sets the minimal working start as:

1. worldline/worldtube, with finite-core worldtube preferred when internal structure matters;
2. timesheet as the complementary geometric structure.

A responsive/reactive medium is a provisional third primitive, admitted only while testing whether the two-primitive construction can absorb it.

The method is to map known systems with standard covariant equations first, identify the 4D morphology and possible transmission channels, then locate candidate geometric correlates and interactions. The current mass interpretation must therefore use the later interaction construction, not freeze the earlier angle-as-mass shorthand.

## 2. Fix the mathematical types

Work first in a local Minkowski chart with coordinates \(x^\mu=(ct,x^1,x^2,x^3)\) and signature

\[
g_{\mu\nu}=\operatorname{diag}(-1,+1,+1,+1).
\]

The 3D timesheet \(\Sigma_s\) is a spacelike hypersurface, locally embedded by \(i_s:\Sigma\to M\). Let \(n^\mu\) be its future-directed unit timelike normal:

\[
g_{\mu\nu}n^\mu n^\nu=-1.
\]

Its induced spatial projector is

\[
h^\mu{}_\nu=\delta^\mu{}_\nu+n^\mu n_\nu,
\qquad h^\mu{}_\nu n^\nu=0.
\]

If the timesheet is a family of hypersurfaces, its local bending is represented by the second fundamental form

\[
K_{\mu\nu}
=h_\mu{}^\rho h_\nu{}^\sigma\nabla_\rho n_\sigma.
\]

The sign of \(K_{\mu\nu}\) depends on the normal convention. This is the timesheet's extrinsic geometry inside the chosen ambient spacetime; it is not, by itself, a derived stress-energy law or the intrinsic curvature tensor of a gravitational spacetime.

A point-particle worldline is a curve \(X^\mu(\tau)\), parametrized by proper time, with four-velocity

\[
U^\mu=\frac{dX^\mu}{d\tau},
\qquad
g_{\mu\nu}U^\mu U^\nu=-c^2.
\]

A single timesheet intersects this 1D worldline at an event when the incidence is transverse. A finite-core worldtube is a different object: a 4D support region whose intersection with a 3D timesheet is a 3D spatial cross-section. Do not treat the point intersection of a worldline as though it were already the finite-core cross-section of a worldtube. The worldline-to-worldtube thickening map must be specified when that extension is used.

## 3. Derive the covariant relative kinematics

The Lorentz factor of the worldline relative to the local timesheet normal is the scalar

\[
\boxed{\gamma_\Sigma=-\frac{U_\mu n^\mu}{c}.}
\]

Project the four-velocity into the timesheet:

\[
U_\perp^\mu=h^\mu{}_\nu U^\nu.
\]

The relative spatial velocity is

\[
v^\mu=\frac{U_\perp^\mu}{\gamma_\Sigma},
\qquad v_\mu n^\mu=0.
\]

Thus the four-velocity decomposes as

\[
\boxed{U^\mu=\gamma_\Sigma(c n^\mu+v^\mu).}
\]

Using \(U_\mu U^\mu=-c^2\) and \(n_\mu v^\mu=0\),

\[
-c^2
=\gamma_\Sigma^2(-c^2+v_\mu v^\mu),
\]

so

\[
\boxed{\gamma_\Sigma
=\frac{1}{\sqrt{1-v_\Sigma^2/c^2}}},
\qquad
v_\Sigma^2=v_\mu v^\mu.
\]

Define relative rapidity \(\chi_\Sigma\) by

\[
\gamma_\Sigma=\cosh\chi_\Sigma,
\qquad
\frac{v_\Sigma}{c}=\tanh\chi_\Sigma.
\]

This is the covariant relation. It uses the Minkowski metric and local timesheet normal; it does not depend on the coordinates used to draw the diagram.

### 3.1 Recover the diagram angle without confusing it with the invariant

In a local orthonormal diagram with time coordinate scaled as \(ct\), the worldline direction in a 1+1 representation is proportional to \((c,v_\Sigma)\). Let \(\alpha_E\) be its Euclidean drawing angle from the timesheet normal/time axis, and \(\phi_E\) the complementary drawing angle measured from the sheet itself. Then

\[
\tan\alpha_E=\frac{v_\Sigma}{c},
\qquad
\phi_E=\frac{\pi}{2}-\alpha_E.
\]

Therefore the perpendicular-to-sheet limit is

\[
v_\Sigma=0
\Longleftrightarrow
\chi_\Sigma=0
\Longleftrightarrow
\alpha_E=0
\Longleftrightarrow
\phi_E=90^\circ.
\]

This supplies the exact kinematic meaning of the diagram's right-angle baseline. If the 90° zero-transfer statement in the missing-turn report is used, it is geometrically consistent with zero relative velocity between the worldline and timesheet at that event.

**Important:** \(\alpha_E\) and \(\phi_E\) are Euclidean presentation angles in a selected orthonormal diagram. They are not Lorentz invariants. The relative rapidity \(\chi_\Sigma\), equivalently \(-U\cdot n/c\), is the covariant quantity. A source equation that uses an “angle” must say which of these is intended.

## 4. Relate worldline curvature to acceleration and force

Define four-acceleration

\[
A^\mu=\frac{D U^\mu}{D\tau},
\qquad
U_\mu A^\mu=0.
\]

For timelike proper-length parameter \(s=c\tau\), the unit tangent is \(T^\mu=U^\mu/c\). The invariant curvature of the worldline is

\[
\boxed{\kappa=\frac{\sqrt{A_\mu A^\mu}}{c^2}.}
\]

In 1+1 motion with constant rest mass \(m\), coordinate speed \(v\), Lorentz factor \(\gamma\), and longitudinal three-force \(F=dp/dt\),

\[
p=\gamma m v,
\qquad
F=m\gamma^3 a,
\qquad a=\frac{dv}{dt}.
\]

The proper-acceleration magnitude is \(\sqrt{A_\mu A^\mu}=\gamma^3|a|\). Consequently,

\[
\kappa
=\frac{\gamma^3|a|}{c^2}
=\frac{|F|}{m c^2},
\]

and only in this specified regime can one write

\[
\boxed{m=\frac{|F|}{\kappa c^2}.}
\]

This is a standard relativistic kinematic/dynamic mapping, not a new SAT mass law. It gives a constructive reading of the source intuition: at a given known longitudinal force, greater inertial mass corresponds to less worldline curvature. Curvature alone does not determine mass unless the applied force/interaction is also specified. In 3D, parallel and transverse acceleration components enter differently; the 1+1 formula must not be applied indiscriminately.

## 5. Make the interaction the load-bearing object

The source's later construction is not “mass equals angle.” It is:

\[
\text{worldline/timesheet interaction}
\longrightarrow
\text{energy-momentum exchange}
\longrightarrow
\text{worldline response and timesheet response}.
\]

A mathematically complete version requires a common interaction functional and equations for both participants. The following is a **typed target interface**, not a chosen or derived SAT action:

\[
S_{\rm int}[X,i_s]
=\int d\tau\,
\mathcal L_{\rm int}
\bigl(X,U,n,h,K,\ldots\bigr).
\]

Here \(\mathcal L_{\rm int}\) must have units of energy. It may depend on the worldline, the local sheet orientation, the sheet's extrinsic geometry and any further source-defined local state. Its functional form is not specified by the verbal sources and must not be invented to close the gap.

Varying a common action with respect to the worldline and to the timesheet embedding must produce reciprocal responses. At the stress-energy level, in a flat-background description, the exchange must satisfy

\[
\partial_\mu T_{\rm wl}^{\mu\nu}=Q^\nu,
\qquad
\partial_\mu T_{\Sigma}^{\mu\nu}=-Q^\nu,
\]

so

\[
\boxed{\partial_\mu
\left(T_{\rm wl}^{\mu\nu}+T_{\Sigma}^{\mu\nu}\right)=0.}
\]

\(Q^\nu\) is the as-yet-undefined four-momentum exchange density. These equations state the conservation bookkeeping that the model must satisfy; they do not supply the constitutive law for \(Q^\nu\), \(T_\Sigma^{\mu\nu}\), or \(\mathcal L_{\rm int}\).

This is the exact mathematical gap between the verbal proposal and a working interaction theory. It is not a reason to abandon the proposal. It is the place where the next source-led derivation belongs.

## 6. What this construction establishes — and what it does not

**Derived here from the standard Minkowski map:**
- the typed worldline, timesheet normal and induced projector;
- the invariant relative Lorentz factor and rapidity;
- the relation between relative velocity and Euclidean diagram angles in a selected local drawing;
- the right-angle-to-sheet zero-relative-motion limit;
- the invariant relation between worldline curvature, proper acceleration and the applied longitudinal force in 1+1 motion.

**Not derived here:**
- a constitutive law for energy transfer between worldline and timesheet;
- the magnitude or tensor form of the reciprocal sheet response;
- mass ratios or particle mass scales;
- a field equation for gravity or a derivation of Einstein's equations;
- the finite-core worldtube interaction term or worldtube-to-worldline projection map;
- helices/braids as forced particle topology.

The old \(Q\), \(B\), \(Z_3\), 24-cell, \(S(Q,n)\) and mass-ratio formulas are not used in this derivation. Their historical inconsistencies are retained separately in SAT-MATH-002 and do not govern this two-primitive Minkowski map.

## 7. Immediate next mathematical operations

1. Recover the exact covariant equations for one well-characterized physical system and map its worldlines and timesheets into the definitions above.
2. Recover the original source-defined timesheet propagation/normal field and the exact meaning of the interaction/transfer variable.
3. Derive a source-consistent \(\mathcal L_{\rm int}\), or show that the response can be represented by a deformation of an existing primitive without adding a separate medium.
4. Derive \(Q^\nu\) and both participant responses from that action; verify total energy-momentum conservation.
5. Take the inertial, weak-interaction and Newtonian limits and compare the derived response to the already-known equations for that same physical system.
6. Only after the interaction map is explicit, extend from the point/worldline simplification to finite-core worldtubes and internal braids.

Do not choose the easiest algebraic formula if it ceases to describe the source-defined geometry. Do not invent a measured system, numerical parameters or calibration to make the derivation run. This is an exact symbolic/covariant reconstruction from the source grammar and standard Minkowski kinematics.

## Sources and status boundaries

- Nathan-led source text: **SAT ALL TOGETHER SYNTHESIS.txt**, Git blob **86cf006ca5ebf58263552c7515a9c9d575caae37**.
- Role-labelled companion transcript: **SRENA SAT2.txt**, Git blob **fe01fc85b1874c1573843724f035ee292fd48961**.
- Source-gap and angle-to-interaction chronology report: HsH **WORKSPACES/COMMON/PUBLISHED_SUBMISSIONS/hale-srena-mass-angle-interaction-20261029t18z-s0-001.md**, Git blob **3533212acd2bff0fe3c0d44ab7380facaf562b27**. This is an assistant-authored source-fidelity report; its recovered missing-message evidence is cross-witness, not a raw complete export.
- Current operational guide: HsH **WORKSPACES/COMMON/NATHAN_DIRECT_2026-11-08_METHODOLOGY_AND_MODEL_OVERVIEW.md**, Git blob **c61bb3a2fe01fd22170703b2d39aa593b71765ef**. It is assistant-organized capture of Nathan's direct statement, not a verbatim transcript.
- **ORDERS.txt** and older mass formulas are separate historical mass-sector materials; they are not inputs to the covariant kinematic derivation above.


## 8. Verification and next geometric identity

### M3-06 — algebra/sign verification

The Lorentzian projector obeys

\[
h^\mu{}_\nu n^\nu
=(\delta^\mu{}_\nu+n^\mu n_\nu)n^\nu
=n^\mu+n^\mu(-1)=0.
\]

For the decomposition \(U^\mu=\gamma_\Sigma(cn^\mu+v^\mu)\), with \(n\cdot v=0\),

\[
U_\mu U^\mu
=\gamma_\Sigma^2(-c^2+v_\Sigma^2).
\]

Setting this equal to \(-c^2\) gives

\[
\gamma_\Sigma^2
=\frac{c^2}{c^2-v_\Sigma^2}
=\frac{1}{1-v_\Sigma^2/c^2}.
\]

The relative rapidity identities follow directly from \(\gamma=\cosh\chi\) and \(\beta=\tanh\chi\). The Euclidean diagram relation is \(\tan\alpha_E=\beta\), so the angle measured from the sheet is \(\phi_E=\pi/2-\arctan\beta\). At \(\beta=0\), \(\phi_E=\pi/2\).

For 1+1 motion with constant \(m\), differentiating \(p=\gamma mv\) gives \(F=dp/dt=m\gamma^3a\). The proper-acceleration norm is \(\sqrt{A_\mu A^\mu}=\gamma^3|a|\). Thus

\[
\kappa=\frac{\sqrt{A^2}}{c^2}
=\frac{\gamma^3|a|}{c^2}
=\frac{|F|}{mc^2}.
\]

The expressions are mutually consistent with signature \((-+++)\), proper-time normalization, and the stated longitudinal/constant-rest-mass restriction. No Lean execution is claimed; this is an explicit analytic verification of the displayed identities.

**M3-06 result:** PASS for signs, normalization and 1+1 curvature/force relation.

### M3-07 — derive the relative-rapidity transport identity

The relative Lorentz factor is

\[
\gamma_\Sigma=-\frac{U_\mu n^\mu}{c}
=\cosh\chi_\Sigma.
\]

Differentiate along the worldline, using \(A^\mu=DU^\mu/D\tau\):

\[
\frac{d\gamma_\Sigma}{d\tau}
=-\frac{1}{c}
\left(A_\mu n^\mu+
U_\mu U^\alpha\nabla_\alpha n^\mu\right).
\]

Since \(d(\cosh\chi_\Sigma)/d\tau
=\sinh\chi_\Sigma\,d\chi_\Sigma/d\tau\),

\[
\boxed{
\sinh\chi_\Sigma\,\frac{d\chi_\Sigma}{d\tau}
=-\frac{1}{c}
\left(A_\mu n^\mu+
U_\mu U^\alpha\nabla_\alpha n^\mu\right).
}
\]

This identity separates two sources of relative-angle/rapidity change:

1. \(A_\mu n^\mu\): the worldline's proper acceleration projected onto the timesheet normal;
2. \(U_\mu U^\alpha\nabla_\alpha n^\mu\): change in the timesheet normal sampled along the worldline.

The second term is not an optional correction. A changing or deformed timesheet changes the measured relative rapidity even when the worldline's coordinate representation is held fixed. Conversely, an accelerated worldline can change its relative rapidity against a fixed timesheet.

For a hypersurface-orthogonal unit normal, define the normal-congruence acceleration and the mixed extrinsic-curvature map by

\[
a_n^\mu=n^\alpha\nabla_\alpha n^\mu,
\qquad
K^\mu{}_\nu
=h^\mu{}_\rho h^\alpha{}_\nu\nabla_\alpha n^\rho.
\]

Using \(U^\mu=\gamma_\Sigma(cn^\mu+v^\mu)\),

\[
\boxed{
U^\alpha\nabla_\alpha n^\mu
=\gamma_\Sigma\left(c\,a_n^\mu+K^\mu{}_\nu v^\nu\right).
}
\]

Here \(a_n^\mu\) describes acceleration of the timesheet-normal congruence; \(K^\mu{}_\nu\) describes spatial variation of the normal across the sheet. This formula makes the sheet's local kinematics explicit. It is not yet a constitutive law for the sheet's response to a worldline.

The undivided identity is regular at \(\chi_\Sigma=0\), but it becomes \(0=0\) there and does not determine the initial rate of departure from zero relative velocity. In a 1+1 local reduction, introduce a unit spacelike tangent \(e^\mu\) within the sheet and write

\[
U^\mu=c(\cosh\chi_\Sigma\,n^\mu+\sinh\chi_\Sigma\,e^\mu).
\]

Since \(e_\mu e^\mu=1\), \(e_\mu n^\mu=0\), and \(e_\mu D_Ue^\mu=0\), projection of \(A^\mu=D_UU^\mu\) onto \(e^\mu\) yields

\[
A_\mu e^\mu
=c\left(
\cosh\chi_\Sigma\, e_\mu D_Un^\mu
+\cosh\chi_\Sigma\,\frac{d\chi_\Sigma}{d\tau}
\right),
\]

hence

\[
\boxed{
\frac{d\chi_\Sigma}{d\tau}
=\frac{A_\mu e^\mu}{c\cosh\chi_\Sigma}
-e_\mu U^\alpha\nabla_\alpha n^\mu.
}
\]

Using the normal/extrinsic-curvature split above, with \(v^\mu=v_\Sigma e^\mu\) and \(K_{ee}=e_\mu K^\mu{}_\nu e^\nu\),

\[
\boxed{
\frac{d\chi_\Sigma}{d\tau}
=\frac{A_\mu e^\mu}{c\gamma_\Sigma}
-\gamma_\Sigma\left(c\,a_{n,e}+v_\Sigma K_{ee}\right),
}
\]
where \(a_{n,e}=e_\mu a_n^\mu\). At the right-angle/zero-relative-velocity baseline,

\[
\left.\frac{d\chi_\Sigma}{d\tau}\right|_{\chi_\Sigma=0}
=\frac{A_\mu e^\mu}{c}-c\,a_{n,e}.
\]

For an inertial timesheet congruence (\(a_{n,e}=0,\ K_{ee}=0\)), this reduces to \(d\chi_\Sigma/d\tau=A_e/c\). In that restricted 1+1 case, the worldline curvature is \(\kappa=|d\chi_\Sigma/d\tau|/c\), agreeing with the previously verified \(\kappa=|F|/(mc^2)\) when \(F\) is the specified longitudinal force.

This local relation is a genuine geometric coupling between worldline acceleration and timesheet-normal evolution. It still does **not** specify why the timesheet normal changes, what energy-momentum it carries, or how it reacts. Those are the next source-defined dynamical questions.

## 8. Verification and next geometric identity

### M3-06 — algebra/sign verification

The Lorentzian projector obeys

\[
h^\mu{}_\nu n^\nu
=(\delta^\mu{}_\nu+n^\mu n_\nu)n^\nu
=n^\mu+n^\mu(-1)=0.
\]

For the decomposition \(U^\mu=\gamma_\Sigma(cn^\mu+v^\mu)\), with \(n\cdot v=0\),

\[
U_\mu U^\mu
=\gamma_\Sigma^2(-c^2+v_\Sigma^2).
\]

Setting this equal to \(-c^2\) gives

\[
\gamma_\Sigma^2
=\frac{c^2}{c^2-v_\Sigma^2}
=\frac{1}{1-v_\Sigma^2/c^2}.
\]

The relative rapidity identities follow directly from \(\gamma=\cosh\chi\) and \(\beta=\tanh\chi\). The Euclidean diagram relation is \(\tan\alpha_E=\beta\), so the angle measured from the sheet is \(\phi_E=\pi/2-\arctan\beta\). At \(\beta=0\), \(\phi_E=\pi/2\).

For 1+1 motion with constant \(m\), differentiating \(p=\gamma mv\) gives \(F=dp/dt=m\gamma^3a\). The proper-acceleration norm is \(\sqrt{A_\mu A^\mu}=\gamma^3|a|\). Thus

\[
\kappa=\frac{\sqrt{A^2}}{c^2}
=\frac{\gamma^3|a|}{c^2}
=\frac{|F|}{mc^2}.
\]

The expressions are mutually consistent with signature \((-+++)\), proper-time normalization, and the stated longitudinal/constant-rest-mass restriction. No Lean execution is claimed; this is an explicit analytic verification of the displayed identities.

**M3-06 result:** PASS for signs, normalization and 1+1 curvature/force relation.

### M3-07 — derive the relative-rapidity transport identity

The relative Lorentz factor is

\[
\gamma_\Sigma=-\frac{U_\mu n^\mu}{c}
=\cosh\chi_\Sigma.
\]

Differentiate along the worldline, using \(A^\mu=DU^\mu/D\tau\):

\[
\frac{d\gamma_\Sigma}{d\tau}
=-\frac{1}{c}
\left(A_\mu n^\mu+
U_\mu U^\alpha\nabla_\alpha n^\mu\right).
\]

Since \(d(\cosh\chi_\Sigma)/d\tau
=\sinh\chi_\Sigma\,d\chi_\Sigma/d\tau\),

\[
\boxed{
\sinh\chi_\Sigma\,\frac{d\chi_\Sigma}{d\tau}
=-\frac{1}{c}
\left(A_\mu n^\mu+
U_\mu U^\alpha\nabla_\alpha n^\mu\right).
}
\]

This identity separates two sources of relative-angle/rapidity change:

1. \(A_\mu n^\mu\): the worldline's proper acceleration projected onto the timesheet normal;
2. \(U_\mu U^\alpha\nabla_\alpha n^\mu\): change in the timesheet normal sampled along the worldline.

The second term is not an optional correction. A changing or deformed timesheet changes the measured relative rapidity even when the worldline's coordinate representation is held fixed. Conversely, an accelerated worldline can change its relative rapidity against a fixed timesheet.

For a hypersurface-orthogonal unit normal, define the normal-congruence acceleration and the mixed extrinsic-curvature map by

\[
a_n^\mu=n^\alpha\nabla_\alpha n^\mu,
\qquad
K^\mu{}_\nu
=h^\mu{}_\rho h^\alpha{}_\nu\nabla_\alpha n^\rho.
\]

Using \(U^\mu=\gamma_\Sigma(cn^\mu+v^\mu)\),

\[
\boxed{
U^\alpha\nabla_\alpha n^\mu
=\gamma_\Sigma\left(c\,a_n^\mu+K^\mu{}_\nu v^\nu\right).
}
\]

Here \(a_n^\mu\) describes acceleration of the timesheet-normal congruence; \(K^\mu{}_\nu\) describes spatial variation of the normal across the sheet. This formula makes the sheet's local kinematics explicit. It is not yet a constitutive law for the sheet's response to a worldline.

At \(\chi_\Sigma=0\), the boxed rapidity-derivative equation should be used in its undivided form; dividing by \(\sinh\chi_\Sigma\) would be singular at the zero-relative-velocity baseline. The source's right-angle-to-sheet state is therefore a regular geometric state, not an instruction to divide by zero.

**M3-07 next derivation question:** recover the source-defined timesheet evolution law and determine whether \(a_n^\mu\) and \(K^\mu{}_\nu\) are independent data, constrained by a single timesheet field equation, or induced by the worldtube/filament interaction. Do not choose among these possibilities before the source equations are recovered.

## FLOW Tock-Tick

\[
\texttt{SAT-MATH-003: ⌖◉⌕⧖▣✓@⤳▣✓⇢}
\]

M3-06 is verified. M3-07 has now been derived as a kinematic identity. The next unfinished Tick is \(\texttt{⤳}\): connect the normal-field/extrinsic-curvature quantities to the original source-defined timesheet dynamics and interaction. The conservation/action interface remains a target, not an asserted law.

## FLOW Tock-Tick

**SAT-MATH-003: ⌖◉⌕⧖▣@✓⇢**

M3-01 orient to the current minimal geometric model; M3-02 select the source sequence and later angle-to-interaction correction; M3-03 recover the primary and companion sources; M3-04 derive the covariant relative-kinematic map; M3-05 record the reciprocal interaction interface. Next: M3-06 **✓** — independently verify the signs, normalization and curvature relation against the source-defined conventions before integrating it downstream.

## FLOW Tock-Tick

\[
\texttt{SAT-MATH-003: ⌖◉⌕⧖▣✓⧖▣@⤳▣✓⇢}
\]

M3-01 orient; M3-02 select the source sequence; M3-03 recover the primary/companion sources; M3-04 derive covariant relative kinematics; M3-05 record the reciprocal interaction interface; M3-06 verify signs and normalization; M3-07 derive relative-rapidity transport in a changing timesheet; M3-08 record that identity and its domain limits. The next unfinished operation is M3-09 \(\texttt{⤳}\): connect \(a_n^\mu\) and \(K^\mu{}_\nu\) to the source-defined timesheet propagation/interaction law. Then record and independently verify the resulting coupled equations.

