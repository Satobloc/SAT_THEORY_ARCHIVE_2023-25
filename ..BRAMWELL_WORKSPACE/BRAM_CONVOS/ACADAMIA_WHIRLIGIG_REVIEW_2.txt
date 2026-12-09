# Whirligig: construction, hemisphere encoding and information preservation

**Scope:** continuous construction only. No physical-sector claims, numerical sampling experiments, no-slip assumption or mini-app changes.

## Main finding

The latest clarification identifies the intended crossbar as an **oblique, moving near-diameter**: it crosses one input curve on one side of the sphere and the other curve on the opposite side. It is **not pinned to the sphere center**. Its midpoint can move as the two intersections move.

There are exact, continuous hemisphere encodings with explicit inverses. Moreover, the full labeled crossbar configuration can preserve both intersection points exactly. These two stages can therefore be established analytically, without sampling.

**Preservation through the final pointer-to-torus readout is not yet established by the available specifications.** This is a specific remaining construction question, not a numerical objection and not a requirement that the bare output identify its inputs without settings. The exact pointer coupling and the analemma-driven orientation must be fixed before a full preservation argument is possible.

## 1. Which historical version matches this clarification?

| Construction strand | What to retain | What not to import |
|---|---|---|
| User's evolving construction in *FINDING THE DONUT*, pp. 25–27 | Moving cord, midpoint, perpendicular plane, pointer, sphere inside torus tube, guiding attachment | Earlier “pinned at the origin” trial must not override the current moving near-center crossbar |
| Opening description in *REDEFINING SUCCESS* | Opposite-hemisphere curves feeding crossbar/gimbal motion and a torus trace | Subsequent assistant demands for a canonical mapping or unique output |
| *SIMPLIFICATION TAKE 1* | Some component names | Its “pinned to the origin” statement conflicts with the latest clarification |
| *Donut canon* opening construction | Useful notation for curves and midpoint | Its relative-frame mismatch and additive torus displacement are a different readout; adding εV to a torus point does not generally remain on the torus |
| *ReDonut* | Hemisphere placement as a broad description | No-slip, automatic isometry, unique fingerprints and automatic deconvolution are unsupported additions |
| Uploaded Python | Explicit formulae for some components | Its great-circle guide, chosen transport frame and pen law do not settle the intended Great Analemma mechanism |

**Recommended baseline:** the user's sphere/Great Analemma/moving-crossbar/perpendicular-pointer construction, updated by the current near-diameter clarification. Keep the older variants separate rather than combining all their constraints.

Use **Great Analemma** below. “Great Annalema” and the older “Great Annulum/annulum” refer to the component being discussed, not authority to replace it with a circular annulus. Correcting the name does not itself specify the exact guide shape.

## 2. Exact projection of a planar equation onto a hemisphere

This is the simplest general-purpose recipe when the input is a planar equation or planar solution curve. It is a **proposed explicit encoding**, not a claim that the old specifications already chose it.

Let the sphere radius be b. First put the input coordinates into declared dimensionless form x,y, retaining the unit scales. Choose a fixed known L > 0.

For an equation F(x,y)=0, define

\[
\Phi_+(x,y)=\frac{b(x,y,L)}{\sqrt{x^2+y^2+L^2}}.
\]

This maps the plane continuously and one-to-one onto the **open northern hemisphere**. For the second input use

\[
\Phi_-(x,y)=-\Phi_+(x,y),
\]

which lies on the open southern hemisphere.

For either sign the exact inverse is

\[
x=L\frac{X}{Z},\qquad y=L\frac{Y}{Z}.
\]

Consequently the spherical curve has the equation

\[
F\!\left(L\frac{X}{Z},L\frac{Y}{Z}\right)=0,
\quad X^2+Y^2+Z^2=b^2,
\]

restricted to the assigned sign of Z. If denominators are cleared algebraically, retain Z ≠ 0 and the hemisphere restriction so that spurious equatorial solutions are not introduced.

### Polar form

Write the original planar coordinates as x = r cos θ, y = r sin θ. The hemisphere's projected polar radius is

\[
\rho=\frac{br}{\sqrt{r^2+L^2}},\qquad
r=\frac{L\rho}{\sqrt{b^2-\rho^2}}.
\]

Thus a polar graph r = r(θ) becomes

\[
X=\rho(\theta)\cos\theta,\quad
Y=\rho(\theta)\sin\theta,\quad
Z=+\sqrt{b^2-\rho(\theta)^2}.
\]

Negate all three coordinates for its southern counterpart. The angles are understood in their appropriate polar charts; the Cartesian inverse remains valid at the pole.

This is **central projection to a hemisphere**, not taking an arbitrary vector and normalizing away its magnitude: the fixed third coordinate L makes the original radial magnitude recoverable through X/Z and Y/Z.

**What is preserved:** the complete selected planar locus, and its parameterization if one was supplied and retained. No Fourier truncation, point sampling or fitted replacement occurs.

**What this does not promise:** that a selected solution determines every differential equation that admits it, or that an arbitrary high-dimensional solution family can be reduced to one planar curve without an additional faithful encoding. These are representation-scope questions before the mechanism is operated.

## 3. Exact polar-graph recipe for a scalar function

For a scalar input f(t), this alternative puts the parameter directly into longitude and the value into polar angle. It is particularly useful for keeping the two curves on opposite sides while the crossbar remains close to the center.

Choose and record:

- value offset c and positive value scale s;
- polar center α₀ and half-width δ satisfying 0 < α₀ − δ < α₀ + δ < π/2;
- a known longitude map θ(t).

Define

\[
\alpha_f(t)=\alpha_0+\frac{2\delta}{\pi}
\arctan\!\left(\frac{f(t)-c}{s}\right).
\]

The northern polar curve is

\[
n_f(t)=b\begin{pmatrix}
\sin\alpha_f(t)\cos\theta(t)\\
\sin\alpha_f(t)\sin\theta(t)\\
\cos\alpha_f(t)
\end{pmatrix}.
\]

For the second input g(t), use the same construction with its recorded value offset/scale and set

\[
s_g(t)=-b\begin{pmatrix}
\sin\alpha_g(t)\cos\theta(t)\\
\sin\alpha_g(t)\sin\theta(t)\\
\cos\alpha_g(t)
\end{pmatrix}.
\]

For every finite value, both curves stay strictly within their assigned hemispheres and away from the poles. Negative function values are retained; they are not discarded by taking an absolute value to obtain a polar radius.

### Exact inverse

For a northern point, recover θ = atan2(Y,X) with its recorded branch and α = arccos(Z/b). For a southern point first negate the position, then do the same. Finally,

\[
f(t)=c+s\tan\!\left[\frac{\pi}{2\delta}
(\alpha_f(t)-\alpha_0)\right],
\qquad t=\theta^{-1}(\theta).
\]

The projected polar radius is simply ρ = b sin α, also strictly invertible on the chosen angular band.

### Parameter and closure instructions

- **Nonperiodic interval:** use a longitude span smaller than 2π, for example θ(t) = θ₀ + Δθ(t−t₀)/(t₁−t₀), with 0 < Δθ < 2π. This is an exact open encoding. Do not join its endpoints to pretend the input is periodic.
- **Periodic input with period T:** use θ(t) = θ₀ + 2π(t−t₀)/T, interpreting t modulo T. Continuous periodic data produce a closed curve; smooth closure requires the corresponding derivative matching.
- Retain direction, start marker, period/domain and any multiple-cover branch identity.
- An isolated pole, divergent value or multivalued branch needs an explicit chart/domain treatment, not clipping.

Arctan compression is exactly invertible in real arithmetic. Very large magnitudes are compressed strongly, so finite-precision hardware can have poor conditioning; that is different from an exact geometric identification of unequal finite values.

### Worked continuous example

For f(t) = sin t and g(t) = cos t on t modulo 2π, take c = 0, s = 1, α₀ = π/4, δ = π/12, θ = t + θ₀. Then

\[
\alpha_f=\frac\pi4+\frac16\arctan(\sin t),\quad
\alpha_g=\frac\pi4+\frac16\arctan(\cos t).
\]

The inverse is f = tan[6(α_f−π/4)] and likewise for g. This specifies the curves and inverse exactly; it is not a sampled demonstration.

**Scope warning with a concrete example:** the identically zero solution satisfies both y′ = 0 and y′ = y. Encoding that solution preserves the solution but cannot, by itself, identify which differential equation was selected. If equation identity matters, the declared input representation must carry the governing operator/conditions too. This does not prevent using a chosen solution as the explicitly declared input object.

## 4. The corrected near-center crossbar

Let C be the sphere center in world coordinates, U its orientation, and A,B the two selected curve intersections. A straight bar passes through A and B; these are its contacts with the spherical input curves, not necessarily the physical ends of a manufactured rod.

Write

\[
W=\frac{A+B}{2},\quad
h=\frac{\lVert B-A\rVert}{2},\quad
 d=\frac{B-A}{\lVert B-A\rVert}.
\]

The full line is

\[
\ell(\lambda)=W+\lambda d.
\]

Because A and B lie on the same sphere,

\[
(W-C)\cdot d=0,\qquad
h^2+\lVert W-C\rVert^2=b^2.
\]

Therefore W is the line's closest point to the sphere center. **“Approximately through the center” means that \(\lVert W-C\rVert\) is small, not necessarily zero.** A numerical tolerance for “near” is an optional design choice, not a condition already stated by the user.

The updated specification must allow W to move. Do not fix the bar to a central pivot or force A and B to be exact antipodes. Exact antipodality may occur at individual instants; imposing it throughout can couple two otherwise independent polar graphs unnecessarily.

“Northwestern” and “southeastern” describe example opposite placements in a chosen view. They are not instructions to keep the contacts in fixed world quadrants while the sphere rolls.

## 5. An explicit placement that realizes the clarification

The antipodally arranged **charts** in section 3 do not make their actual points antipodal unless the two values produce equal polar angles.

At a common longitude θ, take A = C + U n_f and B = C + U s_g. Their angular separation is

\[
\gamma=\pi-|\alpha_f-\alpha_g|,
\]

and their bar offset is

\[
\lVert W-C\rVert=b\left|\sin\frac{\alpha_f-\alpha_g}{2}\right|<b\sin\delta.
\]

Thus both inputs can vary independently while the crossbar remains a near-diameter. A northern longitude in a northwestern sector has its southern counterpart π away in a southeastern sector.

This is a **proposed faithful loading arrangement**, not an assertion that the historical attachment already enforces equal-longitude follower selection. If the actual internal planes select unequal longitudes, calculate the separation from the actual two selected points instead. Forcing equal longitude would otherwise be an unauthorized mechanism change.

For the worked sin/cos example, both polar angles lie within π/24 of π/4. Hence |α_f−α_g| ≤ π/12 and the bar offset is at most b sin(π/24), about 0.131b. That bound follows from the exact encoding, not sampled coordinates.

## 6. Information preservation through the bar: an exact result

Given the **labeled, oriented full bar state** (W,d), and known C,b, reconstruct

\[
h=\sqrt{b^2-\lVert W-C\rVert^2},
\]

\[
A=W-hd,\qquad B=W+hd.
\]

Then remove the known rigid pose:

\[
r=U^T(A-C),\qquad q=U^T(B-C),
\]

and apply the hemisphere inverse maps.

This proves that the mapping

\[
(A,B)\longleftrightarrow(W,d)
\]

is information preserving for distinct labeled sphere contacts, with the prescribed orientation convention. The half-length need not be separately transmitted when C and b are known.

The degeneracy A = B is excluded by strict opposite-hemisphere placement. With an unoriented bar, an endpoint-swap ambiguity must be resolved by labels, hemisphere membership or the retained traversal history.

**Important:** W alone is not the bar state. For A = C + b n and B = C − b n, W = C for every n. The orientation d still carries the changing common direction. Conversely, d alone generally does not carry the bar's offset.

This is why replacing the whole crossbar with only its midpoint, or suppressing its translation by pinning it at the center, changes the information accounting.

To preserve entire curves rather than just the contacts visited, the continuous traversal must cover each declared input domain. The phase/branch history must identify how that coverage occurred. Unvisited input segments cannot influence the output merely by existing on the sphere.

## 7. Where the final preservation question remains open

The pointer plane is

\[
\Pi=\{W+v:\ v\cdot d=0\}.
\]

The plane **together with its marked origin W and continuously chosen normal d** retains the bar state. A plane alone does not. In fact, since (W−C)·d = 0, every such perpendicular-midpoint plane also passes through the sphere center C. Moving W therefore moves the pointer origin *within* that plane; replacing W by C discards real information. An unoriented plane also forgets the normal's sign.

A pointer direction and torus mark satisfy

\[
v\cdot d=0,\qquad \Gamma=W+\mu v,\qquad F_T(\Gamma)=0.
\]

These conditions alone do not show that Γ plus the allowed construction record preserves all information in W,d. Merely saying that v lies in the perpendicular plane leaves many possible couplings.

### A continuous illustration of the missing condition—not a proposed replacement

Use the section-3 loading with f = g. Then A and B are antipodal, W = C, and d varies with their common polar angle. Let

\[
e_\theta=(-\sin\theta,\cos\theta,0)
\]

in sphere coordinates. The direction Ue_θ is perpendicular to every such d. If the incompletely specified readout selected v = Ue_θ, then Γ would depend on C,U,θ and the chosen torus-intersection branch, but **not on the common input value**. Many distinct equal-input pairs would give the same trace with the same settings and known pose.

This is an admissible direction under the perpendicular-plane condition alone. It is not claimed to satisfy the intended full pointer rotation law, which is precisely the law still needing definition. The example identifies why that law matters: **a varying bar can carry information that one chosen pointer direction fails to transmit**.

A complete, specified sweeping law may avoid this loss, including by retaining information across time rather than at each instant. Its actual law—not an assumed Bishop frame, no-slip rule or added pen motor—must be analyzed.

### The correct criterion

Let p denote admitted settings and let H denote the explicitly allowed linking/transport history. On the declared input class, ask whether

\[
(\Gamma,H,p)\quad\text{retains the encoded input content}.
\]

Different settings may give the same curve. The curve alone need not identify its sources. The information proof may use the admitted record. But if a proof uses a full saved bar trajectory, say so explicitly: that proves preservation of the **augmented record**, not that the torus readout itself transmitted everything. Storing copies of the inputs is not an explanation of the readout's fidelity.

This is a design-validation condition, not a replacement for the instrument's target-generation purpose.

## 8. Remaining construction questions, in order

1. **Crossbar contact selection:** which actual rotating planes/attachments select A and B? Are the proposed opposite-longitude polar charts compatible, or do the existing planes produce another near-diameter rule?
2. **Pointer coupling:** what precisely rotates V inside the perpendicular plane, relative to the bar and Great Analemma? Does a full sweep occur while a bar configuration is held, or do all components evolve simultaneously? Do not assume either arrangement.
3. **Great Analemma pose control:** give its exact curve/branch construction and identify how the complete attachment/internal-plane assembly fixes, or permits, twist about the center-to-pivot line. No no-slip law is to be inserted.
4. **Readout record:** specify which torus intersection is marked and which phase/branch histories accompany the curve. A first-positive-root rule is not automatically the intended rule.

Once these are fixed, the remaining preservation problem is definite enough for an analytic inverse argument or an exact continuous collision test. No sampled simulation is needed to pose that question.

## Recommended specification decision

Adopt the corrected moving near-diameter crossbar now. Add the invertible hemisphere projection recipes as available input adapters, with their scopes stated. Mark preservation through the input encoding and full bar as **analytically established under the stated conditions**. Mark end-to-end torus-readout preservation as **pending the exact pointer/attachment coupling**, rather than either asserting it or declaring the design lossy.

## Construction sources examined

- `FINDING THE DONUT (nolat).pdf`, pp. 25–27: successive user construction variants and original named components.
- `WHIRLIGIG -- REDEFINING SUCCESS.txt`: initial two-curve crossbar description and rolling-path clarification.
- `SAT 2026 WHIRLIGIG — Donut canon.txt`, opening construction: relative-frame/torus-flow substitute.
- `SAT 2026 WHIRLYGIG — ReDonut.txt`, opening descriptions: hemisphere arrangement and assistant-added no-slip/isometry claims.
- `WHIRLIGIG SIMPLIFICATION TAKE 1.txt`: origin-pinned summary conflict.
- `continuous_ns_whirligig_solver.py`, construction description: implementation-specific guide/frame choices.
- Current user correction: Great Analemma terminology and angled, moving, opposite-side crossbar.

The positive information statements above are direct analytic results for the declared formulas. They are not numerical evidence or claims that every historical variant already implements those formulas.
