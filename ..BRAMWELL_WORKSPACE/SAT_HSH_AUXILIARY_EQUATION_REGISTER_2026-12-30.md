# SAT / H(s)H Auxiliary Equation Register
**Date opened:** 2026-12-30  
**Purpose:** Neutral, provenance-oriented holding register for equations found during archive reconstruction that are not currently selected for the primary mathematical reconstruction ledger.  
**Authority:** This is an auxiliary source register, not a theory canon, endorsement, validation report, or list of recommended foundations.

## Inclusion and handling
- Record equations that may help another theory worker, even when they are not candidates for the present SAT construction.
- Preserve source identity, date, version context, equation form, stated definitions, sector association, authorship/provenance, and known caveats.
- Keep entries concise. Do not reverse-engineer missing definitions or silently repair incomplete expressions.
- Mark whether an expression is a standard external identity, assistant-authored proposal/extraction, user-specified constraint, derived relation, or implementation equation.
- Exclusion from the primary ledger means **not selected as a current construction basis**; it does not mean mathematically false, useless, or permanently rejected.
- When an expression is demonstrably unrelated to the current SAT construction, retain it here only as a reference lead.

## Source record 001 — Reboot Geometry Project
**Conversation title:** *Reboot Geometry Project*  
**Conversation ID:** `6ae8827f-e414-83e9-a4ab-f7464e52e958`  
**Source:** [Raw HsH conversation export](https://github.com/Satobloc/HsH/blob/main/SAT_THEORY_DOCS/COMPENDIUM_1/ND%20Reboot%20Geometry%20Project%20-%20raw%20%281%29.json)  
**Repository path:** `SAT_THEORY_DOCS/COMPENDIUM_1/ND Reboot Geometry Project - raw (1).json`  
**Git blob:** `e8d6e179299745a4d56c2302d08297648ccd7d2c`  
**Conversation dates:** 2026-11-02 12:30:56 UTC – 2026-11-06 04:17:01 UTC  
**Export:** 2,234 messages; 11,807,259 characters.  
**Related export:** `DEVELOPMENT_FULL_CONVOS/CONVOS_23/26.11.02•26.11.05•Reboot Geometry Project - raw (1).json`, same conversation ID, different blob and update time; preserve as a distinct snapshot.  
**SAT version context:** Historical Whirligig/Donut work is explicitly identified in a contemporaneous source note as **SAT-2026-PRE-HsH**, unless a newer source explicitly carries it forward. The conversation also discusses the HsH transition; do not retroactively treat every expression here as current H(s)H theory.  
**Main subject:** Whirligig / Analemma geometry, spherical seam curves, torus–sphere contact and constrained kinematics.  
**Provenance note:** Most displayed formulas below were written by the assistant in the conversation, often from external mathematical references or as working kinematic proposals. Nathan supplied geometric requirements and corrections. These are not to be attributed to Nathan as authored equations.

### 001-A. Classical Viviani curve
**Form:** Implicit intersection of a sphere and circular cylinder.  
**Sector:** Standard differential / algebraic geometry; possible spherical-curve comparison.  
**Provenance:** Assistant reproduced standard equations after Nathan pointed to the Viviani-curve reference; not an SAT equation.

[
x^2+y^2+z^2=r^2,
qquad
x^2+y^2-rx=0.
]

Definitions: sphere radius (r), sphere centered at the origin; the second equation is a circular cylinder of radius (r/2), tangent to the sphere at ((r,0,0)). The curve passes through the north and south poles and self-crosses at the cylinder/sphere tangency point.  
**Source location:** Conversation message 354, 2026-11-02 18:22 UTC.  
**Status:** Standard identity; comparison geometry only.

### 001-B. Elliptic-cylinder / sphere intersection
**Form:** Implicit quadric intersection, then explicit parametric branches.  
**Sector:** Standard algebraic geometry / spherical curves; Whirligig construction exploration.  
**Provenance:** Assistant-derived from the semiaxes Nathan proposed ((R), (R/2)); the exact calculation is assistant-authored.

[
rac{x^2}{R^2}+rac{z^2}{(R/2)^2}=1,
qquad
x^2+y^2+z^2=R^2.
]

With (x=Rcos t), (z=(R/2)sin t),

[
mathbf C_pm(t)=
Regin{pmatrix}
cos t\
pmrac{sqrt3}{2}sin t\
rac12sin t
end{pmatrix}.
]

The two branches are great circles intersecting at (E=(R,0,0)) and (W=(-R,0,0)). They cross rather than form a tangential self-kiss. A generalized semiminor axis (b<R) gives

[
mathbf C_pm(t)=
Regin{pmatrix}
cos t\
pmsqrt{1-b^2/R^2}sin t\
(b/R)sin t
end{pmatrix}.
]

**Source location:** Conversation message 382, 2026-11-02 19:14 UTC.  
**Status:** Exact assistant derivation for the stated geometry; not the desired pole-kissing Analemma and not a SAT foundation.

### 001-C. Spherical Lissajous family
**Form:** Parametric spherical curve family.  
**Sector:** Standard spherical-curve mathematics; search lead for self-intersections and pole contacts.  
**Provenance:** Assistant quoted a family attributed in the conversation to Wolfgang Erb's mathematical treatment; not derived in SAT.

[
ell(t)=
egin{pmatrix}
sin(m_2t)cos(m_1t-alphapi)\
sin(m_2t)sin(m_1t-alphapi)\
cos(m_2t)
end{pmatrix}.
]

Definitions: (m_1,m_2) are frequency parameters; (alpha) is a phase parameter. The conversation says the family studies repeated pole passages and nonpolar self-intersections, but does not establish that a member satisfies the particular crossing/kissing constraints being sought.  
**Source location:** Conversation message 354, 2026-11-02 18:22 UTC.  
**Status:** Literature lead; candidate family only, not identified as the target curve.

### 001-D. Spherical seam-curve differential system
**Form:** Second-order vector ODE and equivalent first-order system.  
**Sector:** Standard spherical differential geometry / curve construction; used in Whirligig exploration.  
**Provenance:** Assistant attributed the system and special parameter pair to an MIT note, “Differential Equation for the ‘Seam Curve’.” This is an external standard-geometry construction, not SAT-derived.

[
mathbf r''(s)=
kappa(s)ig(mathbf r(s)	imesmathbf r'(s)ig)-mathbf r(s),
qquad
kappa(s)=acos(bs),
]

or

[
mathbf r'=mathbf v,qquad
mathbf v'=acos(bs)(mathbf r	imesmathbf v)-mathbf r.
]

The conversation identifies (a=0.9251), (b=0.94) as a self-touching, four-petal case on the unit sphere, with unit-sphere initial conditions. It reports

[
rac{S}{P}=rac{2}{b},
]

where (S) is the seam-curve length and (P=2pi r) is the sphere circumference; the stated ratio is approximately (2.1276596). The source conversation also contains a correction acknowledging that an earlier plot did not verify the claimed geometry. Treat the parameter claim and geometric realization as a literature-reported construction requiring independent reproduction, not as an authenticated SAT result.  
**Source location:** Conversation messages 425 and 431, 2026-11-02 19:48–19:49 UTC.  
**External reference cited in source conversation:** [MIT seam-curve note (PDF)](https://people.csail.mit.edu/bkph/movies/ball_seam_equation.pdf).  
**Status:** Standard/external candidate curve; not a SAT equation.

### 001-E. Ordinary baseball-seam parametrization (explicit non-match)
**Form:** Spherical parametric curve.  
**Sector:** Standard spherical-curve geometry; comparison / rejected candidate for the particular Whirligig contact conditions.  
**Provenance:** Assistant transcribed Paul Bourke's parametrization; the assistant later explicitly concluded it does not pass through the required equatorial points.

[
x(t)=sin	heta(t)cosphi(t),quad
y(t)=sin	heta(t)sinphi(t),quad
z(t)=cos	heta(t),
]

[
	heta(t)=rac{pi}{2}-left(rac{pi}{2}-aight)cos t,
qquad
phi(t)=rac t2+asin(2t),
qquad 0le tle4pi.
]

The source notes (a=0.44) as a reference example and says the attempted plot used (a=0.4). It does not pass through (E=(1,0,0)) or (W=(-1,0,0)), so it cannot satisfy the specific equatorial self-tangency requirements discussed there.  
**Source location:** Conversation message 439, 2026-11-02 19:56 UTC.  
**Status:** Explicit non-match for that task; retained for provenance and to prevent re-testing the same false lead.

### 001-F. Torus circumference matching relation
**Form:** Geometric length constraint and derived scale relation.  
**Sector:** Whirligig mechanical geometry; torus/spherical-curve matching.  
**Provenance:** Assistant-derived conditionally from the seam-curve length ratio in 001-D and a selected torus geometry.

[
2pi(R-r)=L,qquad
L=rac{2}{b}(2pi r)=rac{4pi r}{b},
]

hence

[
R=rleft(1+rac{2}{b}ight).
]

Here (r) is the sphere radius and torus tube radius, (R) is the torus major radius, and (R-r) is its inner radius. At (b=0.94), (R/r=3.127659574ldots). This scale relation is conditional on the cited curve-length ratio and on the chosen identification of curve length with the torus inner circumference; it is not a universal SAT scale law.  
**Source location:** Conversation message 441, 2026-11-02 19:58 UTC.  
**Status:** Conditional geometric matching calculation; not independently validated as a physical mechanism.

### 001-G. Dual-curve tangent-constrained kinematics
**Form:** Differential constraint plus moving-frame / rotation mapping.  
**Sector:** Whirligig kinematics; rigid-body geometry.  
**Provenance:** Assistant-formulated after Nathan clarified that the moving tangent, not a conventional rolling law, should drive the mechanism. The later HTML source inspection reports these relations encoded in a particular browser implementation.

Equal arc-length progression:

[
rac{ds}{dt}=(R-r)rac{dphi}{dt},
qquad
rac{dphi}{ds}=rac{1}{R-r},
qquad
L=2pi(R-r).
]

Define torus frame vectors

[
mathbf e_r=(cosphi,sinphi,0),qquad
mathbf e_phi=(-sinphi,cosphi,0).
]

Let (Q(s)) be sphere orientation, and (mathbf p(s)), (mathbf t(s)) be body-fixed contact position and unit tangent. The proposed constraints are

[
Q(s)mathbf p(s)=-mathbf e_r(phi),
qquad
Q(s)mathbf t(s)=mathbf e_phi(phi).
]

The browser-source extraction later expresses the orientation as a mapping between body and destination frames, (Q(u)=D(u)B(u)^{-1}), with (B=[mathbf p,mathbf t,mathbf p	imesmathbf t]) and (D=[-mathbf e_r,mathbf e_phi,-mathbf e_z]). The source also records

[
mathbf C(u)=R(cos 2pi u,sin 2pi u,0),
]

[
mathbf A(u)=(R-r)(cos 2pi u,sin 2pi u,0),
]

where (u) is normalized circuit progress. These are implementation equations for one Whirligig model, not an SAT field equation or a universal rolling condition.  
**Source locations:** Conversation messages 501 and 646, 2026-11-02 20:37 and 21:36 UTC.  
**Status:** Assistant-derived mechanism constraints / implementation record; preserve as an engineering reference, not a proposed theory foundation.

### 001-H. Pointer phase
**Form:** Prescribed kinematic phase.  
**Sector:** Whirligig mechanism implementation.  
**Provenance:** Assistant reports this as explicitly encoded in the inspected HTML source.

[
	heta_{mathrm{pointer}}(u)=2pi u.
]

Here (u) is normalized circuit progress. The pointer makes one relative revolution per complete petal-curve traversal. The crossbar is described as lying along the sphere-local (Z) axis.  
**Source location:** Conversation message 646, 2026-11-02 21:36 UTC.  
**Status:** Implementation detail; not a theory equation.

## Scope boundary
This register is intentionally permissive and descriptive. It does not promote these constructions into the current SAT basis. The primary ledger remains the selective record of best current candidates for an actual calculated SAT construction. Equations recorded here may be revisited if a future derivation establishes a precise geometric role, provenance link, and compatibility with current foundations.


## A2. Early Whirligig formalization proposals — assistant-generated, not source-authenticated

**Source:** `WHIRLIGIG -- REDEFINING SUCCESS.txt`, blob `fa7d8d419eb1e7c1b356816d73eec5453915ae10`, and `Donut canon.txt`, blob `be985c292bfcae7352983d596c38e7f172f6029d`. These are mixed dialogues and generated formalizations. The opening problem statement in *Redefining Success* is Nathan-authored; most displayed formula packages below are assistant proposals, not Nathan-authored equations.

### A2.1 Product-space / joint-curve proposal
[
C_1\times C_2\subset\mathbb R^4
]
as a direct joint representation of two input curves; alternatives proposed include convolution-like operations, projection, or a fiber-bundle construction. This is a menu of possible structures, not a selected operation.

### A2.2 Differential-form and vector-field proposals
[
\omega=df\wedge dg,qquad
h=\alpha f+\beta g+[f,g].
]
The wedge product is a joint differential object when (f,g) are suitable scalar fields; the Lie bracket is defined for vector fields. The source dialogue shifts types without fully specifying them, so these expressions cannot be combined into one formula. The bracket idea is developed more concretely in the separate 6 Oct commutator sandbox and is recorded as an alternate candidate in the primary ledger.

### A2.3 Assistant-authored Donut/SO(3) construction
The early *Donut canon* proposes sphere curves (R,Q:S^1\to S^2), moving frames (F_R,F_Q\in SO(3)), and a pointwise mismatch
[
\Omega(s,t)=F_R^{-1}\dot F_R-F_Q^{-1}\dot F_Q\in\mathfrak{so}(3),
]
followed by a midpoint (W=(R+Q)/2), an auxiliary direction (dot V=\Omega\times V), and torus output
[
Y(t)=X_T(\theta_1(t),\theta_2(t))+\epsilon V(t).
]
A later generated rewrite replaces local mismatch with path-ordered holonomies
[
H_R=\mathcal P\exp\!\int_R A,\quad
H_Q=\mathcal P\exp\!\int_Q A,\quad
\Omega=H_R^{-1}H_Q.
]
These are historically relevant attempts, but the source lacks a consistent basepoint/fibre identification, exact connection, map from (mathfrak{so}(3)) to the two torus phase rates, branch/closure conditions, and proof that the offset curve remains on the torus. A nonzero curvature assumption is not by itself enough to guarantee a nonzero difference for every selected pair of loops. The later source-grounded moving-crossbar / perpendicular drawing-vector geometry is distinct; do not substitute these assistant formulas for it.

**Disposition:** HIST / ASSIST / OPEN. Preserve for provenance and possible component reuse only after types and geometry are repaired. Not current Whirligig construction basis.


## A3. 2025 SAT-O / SAT-4D field and worldline actions — historical comparators

### A3.1 June 2025 SAT 4D live draft: worldline and hyperhelix
**Source:** `_AUTO_EXTRACTED_TEXT/SAT_4D_LIVE_DRAFT-10Jul2025 - Copy.txt`, blob `75fa60ebd9273995332437ff10dbf7c069620b40`; 101-page extraction of `SAT_4D_LIVE_DRAFT-10Jul2025 - Copy.pdf`, SHA-256 `40e571ba1ca8d25b3bc2e0d4c182321a3d24351816381bb5bc59b8320a6457a5`. Front matter dates the canonical summary June 2025.

The early hyperhelix is written
[
\gamma^\mu(\lambda)=
(\lambda,A_x\sin(k_x\lambda+\phi_x),
A_y\sin(k_y\lambda+\phi_y),
A_z\sin(k_z\lambda+\phi_z)),
\]
with tangent (v^\mu=d\gamma^\mu/d\lambda), and a single-filament action
[
S[\gamma]=\int d\lambda\,L(\gamma^\mu,v^\mu),\qquad
L=\frac12m v^\mu v_\mu-V_{\rm tension}(\gamma).
]
The document explicitly calls the norm Minkowskian. It is an early (R^{3,1})/SAT-O construction, not the current native positive-definite (++++) SAT/H(s)H form. The tension potential is not specified, and the status of (lambda) (affine parameter versus physical time) must be recovered before reusing the action.

A worldline-length action also appears later:
[
S_{\rm filament}[\gamma,g]=-T\int d\lambda\,
\sqrt{g_{\mu\nu}(x(\lambda))
\frac{dx^\mu}{d\lambda}\frac{dx^\nu}{d\lambda}},
\]
followed by a worldline path-integral expression. Preserve as historical standard-form comparator; do not identify it with the present finite-core worldtube action.

### A3.2 June 2025 tentative timesheet/θ4 field
The same source proposes:
[
S_{\mu\nu}=\nabla_\mu u_\nu+\nabla_\nu u_\mu,
\qquad
S(x)=f(\nabla_\mu\theta_4,\nabla_\mu u^\mu,\mathrm{Top}[\gamma_i]),
\qquad
R_{\mu\nu}\sim\nabla_\mu\nabla_\nu S(x).
]
It also gives a tentative mass relation
[
m(x)\sim T\sin^2\theta_4(x),
]
and defines
[
\cos\theta_4(x)=
\frac{v_\mu(x)u^\mu(x)}
{\|v(x)\|\,\|u(x)\|}.
]
These are explicitly speculative, not a closed field equation. The source's convention makes (	heta_4) the angle between the filament tangent and the time-flow normal (u); if the angle is instead measured from the timesheet itself, the complementary angle is required. The relation (m\sim T\sin^2\theta_4) is dimensionally incomplete unless the proportionality coefficient carries the needed units or (T) is defined as a mass scale.

### A3.3 October 2025 SAT/Blockwave continuum action
**Source:** `A_Theory_of_Everything/10-31-2025 SAT FULL THEORY/10-20-25 FULL THEORY.txt`, blob `6956c011e1ab70b0e2cad9b2b8a99fa4915eb4da`; document identifies itself as FULL THEORY 10/29/2025.

The appended nonrelativistic morphogenic field section gives
[
\mathcal L=
\frac12\rho\,\mathbf v^2
-\rho W(\Phi)
-\frac\kappa2(\nabla\Phi)^2
+\lambda\rho\Phi(\nabla\cdot\mathbf v),
]
where (ho) is density, (mathbf v) a velocity field, (Phi) a scalar, (W) a potential per unit mass, and (kappa) a gradient/curvature coefficient. The document includes Euler–Lagrange derivations and coupled continuum equations. It is a different, nonrelativistic field model—not a derivation of the native 4D worldline/timesheet equations. It may be a useful continuum comparator for density/velocity/scalar coupling, but should not be merged into the Particle Zoo filament action without an explicit coarse-graining map.

**Disposition for A3:** HIST / STD comparator / OPEN; preserve as older formulation history and possible continuum analogue. These sources are valuable for tracing the evolution of the geometry and the mass/timesheet intuition. They do not displace the current best candidates in the primary reconstruction ledger.
