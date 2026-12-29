# PRIORITY CONTINUITY — SAT/H(s)H RECONSTRUCTION
**Date:** 2026-12-29  
**Role:** Bramwell, working under Nathan's direction  
**Status:** Preliminary first-pass archive reconstruction. This note is additive; it does not supersede prior continuity, source documents, or Nathan's 2026-12-29 synopsis.

## 1. Governing direction and archive hierarchy

Nathan's 2026-12-29 synopsis is the current instruction for this reconstruction. Work from the SAT archive as the active theory-document repository, with HsH conversations and NLM uploads as primary historical sources for reasoning, corrections, calculations, and provenance. Do not allow the cleanest, newest, or most polished document to win by presentation alone.

- **Primary theory corpus:** `Satobloc/SAT_THEORY_ARCHIVE_2023-25` (SAT / GLASS).
- **Development and conversation corpus:** `Satobloc/HsH`.
- **External research quarry:** `Satobloc/HSH_RESOURCES`; outside material is not SAT authority.
- **Future curated library:** `Satobloc/FACTORY_FLOOR`; not yet the place to relocate active theory work.
- **Bramwell primary workspace:** `SAT_THEORY_ARCHIVE_2023-25/..BRAMWELL_WORKSPACE`.
- **Bramwell secondary workspace:** `HsH/..BRAMWELL_WORKPLACE`; retain the primary/secondary relationship.
- **Batch-workflow reference:** `KleineMcKnightMusic`; its hosted repository execution and two-touch request/pickup model is relevant infrastructure, not theory authority.

Preserve false starts and competing branches. For each mathematical item, keep separate: direct user statement, sourced standard identity, assistant proposal, exact derivation, numerical implementation, calibration, holdout result, physical interpretation, and speculation. Do not silently promote a claim because a document labels it “final,” “proved,” or “zero deviation.”

## 2. Current search status

### Independent Mysearch

The current HsH main-branch file `tools/mysearch/search_archive_content.py` (blob SHA `2e25ada68f1d7659a9ea121fabfbf62e4fcda8a3`) is a self-contained Python implementation. The inspected import block contains only standard-library modules; it is not a wrapper around Mersearch and does not import Mersearch code. This is a materially newer state than the December 10 continuity note, which accurately described an earlier dependent implementation but is now stale on this point.

A full three-archive request was submitted by a dedicated YAML path-triggered workflow:
- Request ID: `my-sat-reconstruction-20261229-01`
- Workflow run: `52604582085`
- Job: `162778906141`
- Triggering commit: `558aa44e5cf7be318395466bf1c4d77e0569f973`
- Query spans 4DHH/hyperhelical, UI, BYO and Particle Zoo Lagrangians, Blockwave, standalone/Unodrop, back halls, torqueing, star-shaped map, looping, Fractalscope/coarse graining, Three Spheres, Gendarme, Whirligig, Hagalaz, He-3, Kelvin, Velcro, Interbraid, and Electrogravity.
- HsH, SAT, and HSH_RESOURCES checkouts succeeded. At last inspection, the search/index pass itself was still running; no completion count or result readback is claimed.

Do not launch an overlapping Mysearch run until this request is read back. On completion inspect its manifest and compact receipts under `HsH/indexes/mysearch_requests/my-sat-reconstruction-20261229-01`. The workflow publishes compact receipts and provenance, not raw complete hit lists; use those as navigation into source material, not exhaustive proof.

### Existing Mersearch trails

Prior three-archive search batches are already available:
- Dec 19: 4DHH source-first search (75 distinct paths).
- Dec 19: standalone / Unodrop (found `SAT UNODROP.txt`).
- Dec 23: 4DHH / Blockwave / Unit Cell source sieve (1,297 distinct paths).
- Dec 26: BYO / Particle Zoo source recovery (525 distinct paths).

These counts are search receipts, not validated theoretical findings. Four Mersearch request lanes already have extant requests; do not overwrite or repurpose them without verifying their actual completion and outputs.

## 3. Recovered 4DHH kernel: what is presently concrete

### Recursive superhelix family

A user-selected “core equation pack” is preserved in `2026 MATH REVAMP TAKE 1.txt` (SAT blob SHA `399e194475ba55294202ea175b9f5d56f227c3c5`). The recovered recursive scalar harmonic construction is:

`H_*(1,s)=f_1^*(s),quad H_*(k,s)=f_k^*(s)\prod_{j=1}^{k-1}H_*(j,s),quad f_k^*\in\{\sin,\cos\}`

and the aggregate filament expression is:

`X(s)=\sum_{k=1}^{N}R_k H_*(k,s).`

The notation still needs typing: domain/range of each (f_k^*), meaning and type of (R_k), dimensions, phase/frequency parameters, admissible orders, and how this recursively generated curve is related to curvature, torsion, a frame, and the Minkowski input. The 2026 audit trail explicitly says the mapping from the recursive harmonic product to curvature/torsion invariants remains underspecified. Treat this as a recovered generator, not a completed dynamics or a closed Lagrangian.

The same pack gives a particle-ensemble construction:

`X_particles=\mathcal F[X_0,\mathcal R,\{\delta_i\}]
=\bigoplus_i\mathcal R_i(X_0(\lambda+\delta_i)).`

The meaning of the direct-sum operation, rotations, shifts, interactions, and closure conditions still require explicit definitions. Keep separate internal coil order, braid degree, strand count, and resolved constituent count.

### Universal Indicatrix / TX kinematics

The BYO Lagrangian source (`2026/SAT CORE — BYO LAGRANGIAN.txt`, SHA `47ee684888525d9d71a6dd701041685681f3dc49`) is explicit that UI/TX is a **trajectory/configuration generator**, not itself the physical Lagrangian:

[
y(\lambda)=r(\lambda)R(\lambda)x_0,qquad x_0\in S^3,quad R\in SO(4).
]

Set (n=Rx_0) and (Omega=R'R^{-1}\in\mathfrak{so}(4)). Then:

[
y'=r'n+r\Omega n,qquad |y'|^2=(r')^2+r^2|\Omega n|^2.
]

This is an exact kinematic identity. It is the angular velocity of the selected direction (n) that appears in the trajectory speed; it is not interchangeable with an unrestricted Frobenius norm of the full frame generator. The action/measure and physical selection of the (SO(4)) rotation planes remain open. Nor does an (SO(4)) kinematic construction by itself provide Lorentzian causal structure; preserve the distinction between this representation and the covariant Minkowski input map.

### Do not use the namesake PDF as the kernel

The archive's `4DHH LAGRANGIAN (nolat).pdf` is a generated multi-sector assembly/claim registry, not a clean lattice-free 4DHH kernel. The accompanying September audit and extracted text indicate retained HSUCV/lattice/Z3 and related claims despite the filename. Retain it as a historical artifact; do not use it as the foundational starting equation. The large `[[SAT26 TOOLBOX]]/SAT 2026 4DHH-UC BUILDOUT DEV.txt` is an 805 KB / 10,946-line mixed compilation, containing duplicated toy models, generated reports, and later Lagrangian restructures. It is a source quarry, not a canonical specification.

## 4. Action, metric, and dynamical closure

No complete, source-grounded SAT action is yet recovered. Several distinct candidates must not be merged by notation alone:

1. A UI scale/rotation expression, which is a kinematic/geometric measure candidate, not yet a complete action with a justified measure.
2. Older 4DHH/UC “master Lagrangians,” many of which import a manually tuned lattice, mass rules, (B), fixed phase values, or Z3.
3. A later finite-core, shell-time trial family recorded in `SAT_HSH_SYNTHESIS_STATE.md` (SHA `a39106a1231555dbfd5091e488f5d4b771f4da48`):

[
S=\int d\tau\,ds\left[
\frac{\mu}{2}|\partial_\tau X|^2
-\frac{T}{2}|\partial_sX|^2
-\frac{\kappa}{2}|\partial_s^2X|^2
-U(X,\text{frame},\text{medium})
\right],
]

with extra pair/contact terms and separate medium fields when required. This is a candidate family only; fields, dimensions, symmetries, constitutive terms, boundary data, frame variables, and clock/readout remain unclosed. Keep shell/observer evolution (	au) distinct from material/arclength (s).

The corresponding fluctuation operator candidate is:

[
D(\omega,k)=-\omega^2M+k^2K+k^4B+M_0^2.
]

It is a place to test stability, dispersion, thresholds, and characteristic cones. The Lorentzian readout has not been derived; setting (K/M=c^2) by hand is a calibration/premise, not a derivation.

**Metric obstruction:** a positive-semidefinite tangent covariance (langle v_\mu v_\nu\rangle), and its inverse when nonsingular, remain positive definite/semidefinite. That cannot alone yield a Lorentzian metric. Any map from the Minkowski input to an effective metric must explicitly identify the clock, signature, causal cone, resolver, and the principal-symbol/observation structure that produces them. The old covariance-inverse Lorentzian claim is quarantined pending a valid derivation.

A fourth-order shape sub-action appears in generated notes, but its variables, dimensions, boundary conditions, physical interpretation, and stability sign must be audited before reuse. The 2026 cycle audit itself records an incomplete map from (H(k,\lambda)) to curvature/torsion and revokes premature “validated” labels.

## 5. Working theory map from Nathan's current synopsis

The following are the current hypotheses and mapping targets to recover and test, not claims of completed derivation:

- **Input / method:** standard covariant physics mapped into 4D Minkowski worldline geometry; geometry is used to constrain what remains unknown. Geometry should be reconstructed from the accepted equations, not free-invented to match a desired sector.
- **Core geometric structures:** worldline/filament and timesheet; a responsive medium is a permitted candidate, especially for EM, but its necessity must be tested rather than assumed. Block-universe constructions are methodological representations, not ontological commitments.
- **Candidate sector maps:** QCD as coil-braiding; GR on the timesheet; spin as 4D spin/coiling; flavor as Zitterbewegung and/or twist/precession along the helical axis/plane; EM via timesheet or responsive-medium/Kelvin-vortex mechanics. These need distinct source lineage and explicit observables.
- **Interaction split:** Electrogravity is the long-range filament–timesheet/medium response family; Interbraid is direct braid-on-braid or along-braid force. Strong confinement and residual strong are Interbraid candidates. Electromagnetism and electroweak/weak dynamics must be separated carefully rather than forcing one “Velcro” mechanism to carry both.
- **Kelvin / Velcro:** Kelvin-vortex stirring is the current EM candidate; older Velcro/intermeshing material may still contain a weak/electroweak mechanism. The user has explicitly suggested splitting a former conflated mechanism rather than simply deleting it. Do not promote either without a common geometric and dynamical account.
- **He-3 Holotype Atom:** a high-priority bridge between strand/braid structure and nuclear phenomenology. Older He-3 formalizations depend on HSUCV, fixed B, Z3, and a nine-filament construction; re-examine the source geometry and strand/braid accounting without inheriting those assumptions.
- **H(s)H:** worldline-to-finite-worldtube transition; histories, finite cores, boundaries, and intersection/readout structures must be typed separately. ER/Kerr-like structures, Fermi exclusion through mutual infall, closed-string/pants correspondences, vacuum worldtubes orthogonal to the timesheet, and the Crullerverse/Klein-fabric cosmology are candidate developments, not closed results.
- **New lattice question:** older hand-tuned unit-cell/HSUCV constructions and Z3 fusion gate are retired/quarantined unless they arise from the geometry. Nathan's 2026-12-29 synopsis now raises a *new emergent-lattice hypothesis* from the w-linear history/worldtube direction and 3D cobordism with the timesheet (possibly D4-like), linked to Three Spheres. This is an open geometry problem, not permission to restore old imposed lattice parameters or Z3.

## 6. Solver family — distinct roles

- **UI/TX:** active SAT geometric solver/component; scale/relative-frame configuration generator. Do not assign it a physical action or universal constants by name alone.
- **Whirligig / Whirligig / Donut:** active SAT geometric comparison/transform solver. Its full mechanical operation, invariant, information preservation, decoding, and derivative/ODE-solver capability must be demonstrated on exact fixtures. The ReDonut rolling-sphere/no-slip/holonomy description contains assistant speculation and is not the locked solver definition.
- **Three Spheres:** active SAT geometric solver and an excellent exact geometric test bed. The spherical backend demonstrates three equal (S^3) hypersurfaces in (\mathbb R^4), with centers at equilateral-triangle vertices, a common (S^1) carrier, and a collapse bifurcation at (d=\sqrt3R). Its status is exact geometry with numerical verification, not physical ontology.
- **Gendarme Graticule:** current source-recovery and fidelity work. The 2D graticule is described as a cross-section of a toroidal construction, with two transverse axes/four quadrants and a central primary-circumference tangent doubling the sectors to eight. The map from the global torus to the local graticule remains incomplete. Recent HsH audits distinguish display coordinates from underlying calculation and flag assistant-origin involution/cancellation proposals.
- **Hagalaz:** live integrating/composition operator over solver outputs, not simply another stand-alone solver. Its role is to compare compatible and conflicting outputs and carry the mappings between solver types. The common schema and exact operator sequence remain open.

The file `SAT GEOMETRIC SOLVERS.txt` and the Hagalaz source in the primary Bramwell workspace are important starting references. Do not assign (B), (0.246), 24-cell, or Z3 as intrinsic solver properties.

## 7. Method documents: retain the procedure, re-audit the payload

- **One-file / standalone / Unodrop / full synthesis:** broadly equivalent whole-system reconstruction procedures, with different operationalizability. `A_STANDALONE_VERSION.txt` is particularly useful for separating known inputs, calibration, derivation, unknowns, and holdout predictions. Its embedded old master action/mass formulas are not automatically current.
- **Back Halls:** corridor/branch/plateau exploration. Preserve the useful search for forks, dead ends, instability, non-transitive loops, and outlier routes. Many concrete neutrino-ladder numerical claims in this file are generated and require independent input/provenance review.
- **Looping Protocol:** cross-sector loop testing and consistency propagation. The document's early claims about a (c_2) bridge, (G), particle scales, neutrinos, PPN, and EM are not established by the text itself; recover each equation from its action and compare with current standard physics before using it.
- **Star-Shaped Derivation Map:** the intended route is sector observation → standard covariant equation → geometric mapping → core generator/action → return down into independent sectors, tracing every bridge and testing closed-loop discrepancies.
- **Fractalscope / fractalcope and cross-scale coarse-graining:** treat as a resolution-control methodology, not an assertion that one formula has already been proven scale-invariant. Declare the microscopic configuration, coarse-graining operator, scale, effective fields, information loss/non-uniqueness, and readout at each step. The newer synthesis ledger explicitly disallows assuming a lossless BV pushforward.
- **Constant/geometric torqueing:** use only when it means tracing a specific geometric mismatch through all dependent quantities. Do not use “torqueing” as parameter nudging or fit adjustment.

## 8. Source map and current disposition

| Source | Role in reconstruction | Current disposition |
|---|---|---|
| `2026 MATH REVAMP TAKE 1.txt` | User-selected May/June 2026 core equation pack and conversation context | High-value primary source; extract equations, separate author/provenance |
| `2026/SAT CORE — BYO LAGRANGIAN.txt` | UI generator vs action distinction | High-value focused source |
| `[[SAT26 TOOLBOX]]/SAT 2026 4DHH-UC BUILDOUT DEV.txt` | Large 4DHH development history | Quarry only; mixed generated/duplicated material |
| `4DHH LAGRANGIAN (nolat).pdf` / auto-extract | Generated six-block assembly | Historical, not clean kernel; visual PDF inspection not yet performed |
| `SAT_HSH_SYNTHESIS_STATE.md` | Current disciplined object/action/readout map | High-value current synthesis, not final ontology |
| `INGESTION_LEDGER.md` | Provenance, contradictions, quarantine, source audit | High-value source ledger |
| `SAT GEOMETRIC SOLVERS.txt` | Solver-family taxonomy | High-value architecture source |
| `..BRAMWELL_WORKSPACE/BRAM_CONVOS/HAGALAZ.txt` | Solver integration | High-value active solver map |
| `A_STANDALONE_VERSION.txt` | Whole-system operational procedure | Reusable method; old equations need review |
| `THE_BACK_HALLS.txt`, `LOOPING_PROTOCOL.txt` | Corridor search and cross-sector loops | Method quarry; old quantitative bridge claims unverified |
| `H(s)H HEAVY TOOLBOX.txt` | External mathematical/reference collection and generated material | Large mixed quarry; not a canonical theory file |
| `SAT 2026 CORE — HELIUM STANDARD ATOM 2.txt` | He-3/nuclear model branch | Candidate source; older lattice/Z3/B dependencies must be stripped or rederived |
| `Spherestest README.md`, `SPHERES2QC.txt` | Exact Three-Spheres geometry implementation | Executable mathematical fixture, no ontology claim |

## 9. Visual inspection and calculation requirement

Nathan's current requirement is that the **same exact equations and inputs** generate both the numerical output and the geometric rendering. Do not calculate one thing and separately draw an illustrative picture. Each important result should expose its exact source equations, parameter values, coordinate conventions, geometric rendering, and comparison observable. Visually inspect the actual rendered result for whether it depicts the intended identity and which information is hidden or distorted.

The actual PDF binary for the namesake 4DHH Lagrangian has not yet been rendered and visually inspected; the current classification comes from its auto-extracted text and adjacent archive audit. Do not claim visual validation.

## 10. Prioritized next work

**P0 — recover the complete 4DHH construction**
1. Finish reading the current three-archive Mysearch run and triage its receipts/source hits.
2. Trace the core recursive generator and particle-ensemble operator back to the original conversations; type all variables, transformations, dimensions, phase conventions, and admissible operations.
3. Identify the exact covariant Minkowski inputs and their worldline diagrams; explicitly map them into 4D geometry.
4. Establish the exact connection among the recursive generator, UI/TX, frame data, curvature/torsion, and the timesheet.

**P0 — establish a shared geometric calculation/render pipeline**
1. Use one exact geometry source for equations, computation, and render.
2. Begin with tractable 4D kinematic and Three-Spheres fixtures; compare analytic and numerical results.
3. Build visual readout with coordinate keys and explicit projections. Inspect what the rendering actually represents.

**P1 — close the dynamical and interaction structure**
1. Derive, do not postulate, the action for worldline/timesheet mutual response; distinguish a responsive medium from the timesheet-only alternative.
2. Resolve Lorentzian metric/signature and causal readout without covariance-inverse shortcuts.
3. Reconstruct Electrogravity/Kelvin and Interbraid independently; then investigate the possible Velcro/weak-sector remainder.
4. Revisit He-3 as a geometric holotype with no imposed lattice or Z3 gate.

**P1 — translate SAT to H(s)H**
1. Explicitly lift centerlines to finite-core worldtubes, with boundaries, frames, intersections, and resolving surfaces.
2. Test Kerr/ER, Fermi/exchange, string-pants, orthogonal vacuum-worldtube, and Crullerverse hypotheses as distinct mapped constructions.
3. Keep the black-hole/big-bang/dark-energy proposal in a separate cosmology hypothesis dossier until its geometry and observation map exist.

**P2 — repository and execution infrastructure**
1. Inventory the full indices and root-level files; design a secondary consolidated root-material folder without moving anything yet.
2. Audit the two-touch batch approach in KleineMcKnightMusic before designing any new HsH batch infrastructure.
3. Build Factory Floor as a curated library of vetted canonical documents, formalism references, and shared tools only after the source map and statuses are stable.

## 11. Immediate safeguards

- Do not overwrite prior Bramwell continuity, old theory documents, or pending Mersearch lanes.
- Do not treat generated summaries as higher authority than their source conversations.
- Do not silently reintroduce the manually tuned lattice, Z3 gate, fixed B/phase snaps, or old mass formulas.
- Do not erase the newly proposed emergent-lattice possibility; test it separately from its historical imposed versions.
- Do not call an equation a derivation until it follows from the declared geometry/action and survives an independent check.
- Keep theory reconstruction separate from archive-engineering and repository reorganization.


## 12. Additional source corrections: vacuum worldtubes and the Pythagorean comma

### Vacuum as a worldtube configuration

Nathan's current H(s)H clarification is that vacuum is also a worldtube configuration: vacuum worldtubes are oriented at 90 degrees to the timesheet. This is not simply “empty space” between matter filaments. The distinction between a filament/worldtube's full history morphology and its timesheet intersection/readout must be maintained when deriving both the vacuum baseline and matter excitations. This may alter the vacuum carrier, action, and solver representations; it should be brought into the 4DHH kernel reconstruction rather than left as an isolated H(s)H analogy.

### Pythagorean comma construction — provenance correction

The source conversation in `..BRAMWELL_WORKSPACE/BRAM_CONVOS/FAILURE_RIGIDITY.txt` (October 22, 2026) contains a direct correction from Nathan: when an earlier discussion used “coholonomy”/holonomy language, Nathan stated, **“It’s teleparallel transport.”** The construction must not be silently renamed as holonomy or presented as a holonomy-derived quantization law. Holonomy was a ChatGPT contribution to the discussion, not the origin of the user's geometric insight.

Recovered geometric elements from the user-authored passages:
- The Pythagorean comma is represented as a rigid bar joining two points; rotating the bar to vertical brings the points into alignment while separating them vertically by half the bar's length.
- In the mechanical analogy, a steel ring has overlapping ends joined by the bar; twisting the bar both creates vertical separation and tensions/slightly uncoils the ring.
- The larger construction is not merely a wire wound around a torus: it is a finite-thickness wire that is already a helix, with that helix wrapped around a torus.
- Nathan specified that the spacing between rungs of the helix is exactly twice the wire diameter. The helical/toroidal winding relations and finite thickness determine the possible interscrewing and the comma-like separation.
- The source then connects the model to spin-frequency coils, a universe-scale torus, timesheet rungs/temporons, and the distinction between matter and vacuum orientation. Those extensions remain to be reconstructed and typed rather than treated as a finished equation.

For the mathematical reconstruction, keep translational displacement/Burgers-vector-like defect, teleparallel transport, and rotational holonomy as distinct structures until the source geometry demonstrates an exact relation. The “comma” is not yet a universal SAT invariant, a definition of (B), or a blanket quantization mechanism. The exact geometric construction and its calculation/rendering are the next deliverables.

### Provenance guard

The October 22 source also contains direct user statements about spin as spin, flavor as precession in bosonic/photonic/neutrino configurations, Kelvin-vortex-type mechanics, and uncertainty over whether responsive-medium solitons and filament excitations are distinct or equivalent. These statements are important antecedents to the December 29 synopsis; keep the unresolved equivalence questions visible rather than flattening them into one asserted mechanism.


## 13. Particle Zoo source audit and governing user corrections

### Particle Zoo Lagrangian: valuable geometry, mixed provenance, not a final action

The source `_AUTO_EXTRACTED_TEXT/SAT PARTICLE ZOO LAGRANGIAN (nolattice).txt` (extracted from the 114-page PDF; text SHA `d3ba17b60d87c379618c2ad8cb1a9188bb2e9db9`) begins with an explicit **TENTATIVE** status. Its own front matter states that informal/casual source language is generally Nathan's dialogue while much of the formal exposition is LLM-written, and that the material collects sessions under differing assumptions and methods. That makes it a high-value geometry and provenance source, not a uniform authored specification.

What it usefully contains:
- A concrete (X(s)=(x,y,z,w)) parametrization of a filament as a nested 4D superhelix, including amplitudes, winding numbers, phases, and cross-plane modulation.
- Six elementary coordinate-plane rotations in (SO(4)): (xy,xz,xw,yz,yw,zw).
- A generic action *slot* (S[X]=\int F(X,X',X'',\ldots)\,ds), with tension, bending, twist, and linking suggested as possible contributions. This is not itself a defined, dimensionally complete action.
- Particle-ensemble and particle-class constructions: persistent single coils, braided quark families, Borromean baryon proposals, Hopf-linked meson proposals, and a distinct “parasitic” excitation class.
- A candidate Lagrangian skeleton with a filament kinetic term, pair/triple braid interactions, and a timesheet/timewave coupling:
  [
  \mathcal L_{SAT}=\sum_i\mathcal L_{\mathrm{filament},i}
  +\sum_{i<j}\mathcal L_{\mathrm{interaction},ij}
  +\sum_i\mathcal L_{\mathrm{timewave},i},
  ]
  [
  \mathcal L_{\mathrm{filament},i}=\frac12m_i|dX_i/d\lambda|^2,quad
  V_{ij}=k_{ij}f_{\mathrm{braid}}(X_i,X_j)g_\theta(\theta_{4,i},\theta_{4,j}),
  quad
  \mathcal L_{\mathrm{timewave},i}=\alpha_i(\dot X_i\cdot\hat T)^2.
  ]
  These are scaffolding, not a closed action: the measure, parameter type, metric/signature, constraints, units, coupling derivations, and field variables are incomplete. The mass coefficient (m_i) is also already present as an input, so the displayed kinetic term does not derive mass.

Important mismatch: despite the filename “nolattice,” the PDF explicitly proceeds to a 24-cell/lattice embedding and later invokes lattice-dependent constructions. The label is not evidence that the contents are free of lattice assumptions.

The Particle Zoo text describes neutrinos and photons as “True Bosons” and uses a “parasitic” excitation picture. Preserve that as a model-specific classification proposal, but do not silently equate it with Standard Model spin/statistics or particle ontology. The current synopsis is more open: neutrino behavior may be a responsive-medium soliton or an alternative angular view/filament excitation; the distinction remains unresolved. Likewise, the old single “Velcro” mechanism is used for both EM and weak interactions in this document. The December 29 synopsis instead asks us to separate Kelvin-vortex EM from a possible Velcro electroweak/weak remainder. That is a genuine version change to test, not an edit to make retroactively inside the old source.

A nearby He-3 “Standard Atom” packet is likewise an old candidate, not a clean holotype derivation. It asserts a nine-filament/three-Borromean-triplet picture but imports HSUCV, (Q=9), fixed (B=3/(4\pi)), a Z3 cap, (270^\circ) phase locking, and other now-quarantined assumptions. Rebuild its strand accounting and observables from the primitive construction before retaining any of those details.

### Explicit Nathan controls against mathematical patching

The user-authored passage in `H(s)H Dev +/HsH ARCHITECTING.txt` (same file SHA `e24d6a7fc80d6193282690e9d8124f2dab171918`, around lines 276–300) is a controlling historical correction:
- (0.5), (270^\circ) CP phase, neutrino (\theta_4=90^\circ), and photon (\theta_4=0^\circ) were conventions/placeholders, not derived values.
- Do not include a lattice or Z3 fusion gate unless the geometry forces it.
- Treat braid smoothing, collective attenuation, elastic modulus, holonomy bridge, and similar correction mechanisms skeptically. They may be physical properties, but must not be inserted to repair a mismatch. First recheck the mathematics; if independent calculations force a common omitted factor, compare alternatives and vet it across independent problems and use cases.
- Avoid self-validating project catchphrases (“fail-rigid,” “geometric corner,” “projective resistance,” “topological filter,” etc.) when they substitute for the actual reasoning. Use standard physical and mathematical language, state exactly what was calculated, and distinguish a translation of known physics from a genuinely novel result.

This passage agrees with the December 9 Bramwell training baseline and the December 29 synopsis. It should govern treatment of old particle/action packets even where their formal prose sounds more certain.


## 14. FIE/RMS foundations and the controlling geometry-first procedure

### FIE: foundational ancestry, not a frozen current mechanism list

The original **The Fundamental Intuitions of SAT** is in `DEV CONVERSATION/FUNDAMENTAL INTUITIONS.txt` (SAT blob `0318d803fc4bb948d781d1aa0d9257dc2bcead77`). Its front annotation is explicitly Nathan's, dated 19 September 2026: the original intuitions remain the core bedrock in general terms, have been extended but not superseded, and H(s)H should fulfill their spirit while resting on SAT and CODATA. The compact source's 0th–2nd intuitions are the worldline/filament picture, a propagating time-surface wavefront, and the perceived particle as their intersection. Its four pillars then require preserving successful Standard Model structure; reciprocal filament–wavefront energy/momentum interaction; reciprocal backreaction and timesheet curvature; and intersectional helical structure as a possible way to map particle properties. Its standard-model, GR and QM import propositions express a preservation rule unless evidence or internal theory forces change.

The extended six-page version, **THE FUNDAMENTAL INTUITIONS — EXTENDED**, is dated 2 February 2025 and updated 26 February 2026. Its extracted text is `_AUTO_EXTRACTED_TEXT/THE FUNDAMENTAL INTUITIONS — EXTENDED.txt` (SHA `9b94093053f28be8bf64ee227d3382d2296f63ea`; source extraction says six pages, PyMuPDF, no OCR). A second extracted file, `THE FUNDAMENTAL INTUITIONS — EXTENDED 2.txt`, is a duplicate presentation and not independent evidence. A December 27 HsH rereview recorded all six extracted pages read, but did not visually inspect the original PDF pages or recompute the original PDF hash.

The extended FIE preserves the same foundation but adds useful candidate constraints:
- The 7th intuition considers forces and interactions extending along the 4D filament history in both temporal directions (“backbleed”), with a proposed geometric self-limitation against causal violation.
- The 9th intuition proposes (\theta_4) as a contributor to mass; it supplies no quantitative mass law.
- Proposition D proposes bosonic behavior as force transfer/rippling across a filament network.
- Proposition E proposes an aligned vacuum-filament lattice and near-zero intersection angle. This is historical source content, **not** a current assumed lattice. Nathan's December 29 emergent-lattice thought must be tested independently from this older imposed-lattice proposal.
- Proposition G distinguishes external forces affecting a worldline vector from internal forces represented as superimposed helical oscillations.
- Extensions A–E explore coordinated bosonic timesheet waves, a common wave-equation picture, string-like traces, holonomy-associated quantization, and photon/neutrino single-coil/vacuum-filament readings. These retain candidate/speculative status. In particular, don't retroactively attribute the older holonomy wording to Nathan's distinct Pythagorean-comma insight, which he explicitly corrected to teleparallel transport in the October 22 source.

**Current reconciliation:** FIE remains a conceptual ancestor and constraint on the aim of SAT/H(s)H, but its specific lattice, raw angle-to-mass, string-theory, photon/neutrino, and backbleed mechanisms are not automatically live. Current source controls retain positive-definite Euclidean four-dimensional geometry ((++++)) as the operative construction-side convention and prohibit an assumed background lattice/Z3 gate. Keep the separate requirement from the December 29 synopsis to use covariant Minkowski/worldline diagrams as empirical input maps. Do not collapse the metric of the standard-physics input representation, the construction geometry, and the physical ontology into one unexamined statement.

### RMS: epistemic discipline, not a SAT physical primitive

RMS means **Radical Meta-Skepticism**. The SAT archive's `RMS (Radical Meta-Skepticism).txt` (SHA `5f1ff79903f524242c0e2ed150f89e317780b6e9`) presents an Equivalence Principle for propositions sharing the same evidence and having no predictive distinction; it distinguishes what is currently unknown from propositions framed as unknowable; and it describes a personal, adaptable taxonomy of perceptual fields using dimensions such as clarity, granularity, coherence, and control.

Do not turn the Equivalence Principle into an unsupported theorem that observationally equivalent models are metaphysically identical or “equally true.” The companion `RMS_CRITIQUE_AND_RESPONSE.txt` (SHA `4a87c7f47f7b024598ba64d68f1ec248407947d1`) explicitly records the objection that observational equivalence need not settle truth or unobserved differences. More importantly, the correction document `CORRECTION TO RMS CRITIQUE .txt` (SHA `f77dd3d360d8f0357e36e671ae04c4bf04972281`) states a stronger current operational position: SAT/H(s)H is ontologically agnostic in the RMS sense; it does not claim access to reality-in-itself. It is pragmatically committed to empirically constrained 4D maps isomorphic to direct observables and to the strongest geometrically admissible interpretations of indirectly inferred phenomena.

RMS therefore constrains what we may claim from a model; it is not another field, force, worldtube, or primitive in SAT. It also cautions against confusing an accurate representation of observations with a demonstrated ontology.

### Geometry-first map → examine → identify

The controlling protocol is stated in the user-correction material and expanded in the HsH Primary Operational Guideline (2026-11-08, clarified 2026-12-12). Preserve it in this order:

1. **Choose a real, characterized system** that actually contains the phenomenon being examined. The minimal system is the simplest standard-science system that contains that phenomenon; it need not be one isolated particle. A force may require an interacting pair or larger system.
2. **Map all known features using accepted physics and covariant equations** into the agreed four-dimensional diagram. Retain the full standard-variable mapping, coordinates, measured values, uncertainty, and provenance. This empirical map can be incomplete, but its mapped known behavior should not be made wrong by an interpretive guess.
3. **Temporarily purge or bracket standard physical labels for the geometric-inspection phase**, without losing traceability to the original variables and measurements. Inspect the mapped topology, worldline/worldtube arrangement, timesheet relations, intersections, deformations, and invariant differences directly.
4. **Do not guess a geometric identity first.** A candidate can enter only when the mapped geometry presents a difference, invariant, constraint, failure, or necessity. A name, analogy, familiar form, or attractive mechanism is not evidence.
5. **If the map yields no candidate, record a null result or open question and move on.** Do not import an unsupported mechanism to fill the gap.
6. **Constrain candidates against all known sectors and prior geometrical commitments**, ordered from least disruptive to more extensive extensions. If responsive-medium dynamics are needed, test them against the timesheet-only version rather than assuming their necessity in advance.
7. **Reintroduce the standard variables and calculate the candidate's return map.** It must recover the benchmark quantitatively, with dimensions, uncertainty, boundary conditions and the appropriate observables. Only then compare holdout predictions and cross-sector implications.
8. **Propagate corrections through the connected derivation map.** Do not independently tune one sector or discard a failed spoke while leaving dependent results untouched.

The November 8 guideline also gives a model-selection preference for human-graspable geometry, while explicitly distinguishing intelligibility from empirical adequacy. Treat that as a methodological preference, not evidence. It describes worldtube/filament and timesheet as the minimal starting structures, with a responsive medium as a provisionally useful third-structure candidate whose necessity or reducibility must be tested. That is compatible with the December 29 synopsis allowing a responsive medium where it works better, especially for EM, but it does not license adding further primitives.

**Immediate correction to this Bramwell reconstruction:** some earlier language in this note says “candidate interpretation” and describes sector maps as working hypotheses. Those labels remain useful for cataloguing existing proposals, but the *method for generating new candidates* must follow the above map-first rule. The archive reconstruction must distinguish the source's historical proposal from what an empirically built 4D map independently forces.
