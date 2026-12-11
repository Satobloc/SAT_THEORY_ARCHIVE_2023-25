# SAT-MATH-002 — Nuclear mass scaling, Q-resolution, braid smoothing, and Tc-98

**Date:** 2026-12-11  
**Status:** ACTIVE SOURCE-RECONCILIATION / PARTIAL NUMERICAL RECONSTRUCTION  
**Parent:** SAT-MATH-001 (bookkeeping scope only)  
**Purpose:** reconcile the historical inverse-$1/Q$ isotope table with the later resolved $Q=3A$ proportional-mass branch; recover the full geometric mass law and verify which quantities its equations actually predict.

## 0. Relationship to SAT-MATH-001

SAT-MATH-001 closes only this bookkeeping question:

- $A=Z+N$ is the number of nucleons.
- At resolved quark-filament level, three constituents per nucleon imply $Q_{\rm strand}=3A$.
- At nucleon-coarse-grained resolution, $Q_{\rm coarse}=A$ can be used as an effective strand count only when that resolution is declared.
- H-1 is the proton: resolved $Q=3$, first-order nucleon braid.

This does **not** make every historical or later quantity named $Q$ identical. The archive uses $Q$ for different resolution levels and for an integrated topological charge. A numerical formula cannot be transferred between those uses without an explicit map.

## 1. Source genealogy and status

The following records do not all have the same authorial or mathematical status. They are preserved as versioned evidence, not promoted into one synthetic "master" formula.

| Record | Version / role | What it says | Disposition here |
|---|---|---|---|
| `ORDERS.txt` — blob `1f9cec2b7468a87e689239d7b0d00f8e8ad825a5` | Original constituent-count note | Q counts fundamental quark-filaments; a nucleon is Q=3; He-3 Q=9; Li-4 Q=12; allows coarse-graining nucleons as one effective strand | Controlling for the local count argument in M001; preserve source uncertainty |
| `HYPERFOAM THEORY/HELIUM STANDARD ATOM.txt` — blob `5e0f43950244bd5173799ec74b985944cf169ac2` | Older isotope-table branch | $m_{\rm eff}\approx m_0/Q$; table assigns He-3 Q=3, Li-4 Q=4, Si-26 Q=26, Ge Q=72.6, Tc-98 Q=98 | Historical/coarse-grained $Q=A$ branch; not interchangeable with resolved $Q=3A$ |
| `2026/SAT HISTORICAL GLOSSARY.txt` — blob `bebf5d380146541858bc13eedf383dda5cd65ff7` | February 2026 terminology/version summary | Says the Proportional Mass Law $m\propto Q$ supersedes the older $1/Q$ suppression law, which it describes as an accidental structural reversal; says SAT.UC supersedes the earlier Version 1 quick-fix | Evidence of declared supersession, not itself a derivation |
| `SAT EARLY 2026 — HOMESTRETCH/SAT CORE PACK.txt` — blob `ec3cd7975f49251847242199f7e49765f0c39199` | Later synthesis / equation summary | Uses $Q=\sum W_i+L=3A$, a baryon baseline $m_{\rm linear}=Qm_0/(2B)$, and high-nuclear smoothing $m_{\rm eff}=m_{\rm linear}S(Q,n)$ with $S\approx0.2621$; separately gives $B_{\rm geo}$, $B_{\rm stable}$ and a bridge correction | Later working branch; full $S(Q,n)$ and calibration provenance remain to be recovered |
| `SAT UNODROP.txt` — blob `53437e7d734b8e77894a7465a8cd37cc8ac8462a` | Calculation/workflow record | Tc-98: $Q=3A=294$, $m_0\approx1.0073\times10^{-27}$ kg, $m_{\rm linear}=Qm_0/(2B)$, $S\approx0.2621$, claimed $m_{\rm eff}\approx1.6257\times10^{-25}$ kg. Another part uses $B\approx0.24177$ and reports about $1.605\times10^{-25}$ kg | Conflicting B choices and claimed result; reproduce explicitly, do not average them |
| `..BRAMWELL_WORKSPACE/BRAM_CONVOS/WHIRLY_COMP.txt` — blob `c9621fc2bbcfadc9216ea68adb3de2bad69a4fd5` | Worker/assistant compilation; not a primary source | Distinguishes $B_{\rm geo}=3/(4\pi)$ from $B_{\rm stable}\approx0.24177$; calls raw linear mass an incorrect final law with 26–27% drift; gives a broader $Qm_0B^{f(Q,\delta)}S(Q,n)(1+\Delta_{\rm bridge})$ law | Useful version map; not proof of $f$ or $S$ |
| `00 PROPER DIMENSIONALITY .txt` — blob `e4836ca1f57e9da5996cf1eaad10ee436e49545a` | Derivation narrative / working note | Says $S\approx0.2621$ follows from recursive harmonic structure and HSUCV packing and scales the raw baseline; attributes it to phase snap and quarter-turn holonomy | Mechanism is described, but a reproducible expression for $S(Q,n)$ was not located in the cited section |
| `SCALING.txt` — blob `dcf23fbeda258da813f54360ab1a7f33243c7089` | Mechanism narrative | Places smoothing in the timewave coupling and says it reduces effective drag as density increases; names $S(Q,n)$ | Qualitative dependency only; explicit constitutive law still missing |
| `2026/SAT MATH — BACKBONE.txt` — blob `1854995be3311f565739f2be64269cbb0385a82f` | Large multi-version synthesis | Contains Q=3A and $m_{\rm eff}=Qm_0B^{f(Q,\delta)}S(Q,n)$, as well as other historical mass sections | Mixed compilation; cannot be treated as a single internally consistent derivation |
| `2026/SAT AUDIT — Refine .txt` — blob `247bda4b85a6849c9b0e7e8d8ac6b57cfccdf121` | Mixed dialogue transcript; speaker attribution not established in excerpt | Records an explicit contradiction between Q=3A in subatomic audits and Q=A in isotope tables, four-orders-of-magnitude mismatch under cross-application, unresolved $m\propto Q$ vs $1/Q$, and the proton/neutron mass gap | Valuable internal discrepancy record; not treated as Nathan Direct without speaker evidence |

### Current working lineage

The archive declares the inverse $1/Q$ law superseded by the proportional-mass branch. That is the **version direction** to use for forward reconstruction. The old table remains useful as a historical and diagnostic branch, not a concurrent law to average with the newer one.

The stronger newer formula is still not complete in the source set examined here. In particular, $f(Q,\delta)$ is given only by a few lookup values, and $S(Q,n)$ is named and assigned a value but not yet recovered as a fully explicit, independently derived function.

## 2. Keep the resolution labels separate

Use distinct symbols in all new derivations until a source proves an identity:

- $A=Z+N$: nucleon count.
- $Q_{\rm strand}=3A$: resolved quark-filament count from the three-filaments-per-nucleon rule.
- $Q_{\rm coarse}=A$: nucleon-level coarse-grained count when each nucleon is represented as one effective strand.
- $Q_{\rm top}$: integrated topological/intersection charge if it is a distinct functional of winding, linking, writhe, and/or intersection density.

The old isotope table's numbers $3,4,26,72.6,98$ track $A$-like values, not resolved $3A$ values. But its own prose also calls Q an integrated topological charge/effective intersection density. Therefore do not assert merely from the table that $Q_{\rm top}=Q_{\rm coarse}$; recover the defining map. The later $Q=3A$ branch is a separate resolved assignment.

A legitimate coarse-graining relation must define how a resolved configuration projects to the effective nucleon-level count and what information is discarded. It cannot silently change the symbol's meaning inside a mass equation.

## 3. What the old table actually computes

The older table uses $m_{\rm eff}=m_0/Q$ with $m_0=1.0073\times10^{-27}$ kg and $Q=A$ for the listed isotope rows. For Tc-98:

\[
m_{\rm old}(\mathrm{Tc98})=\frac{1.0073\times10^{-27}}{98}
=1.0278571\times10^{-29}\;\mathrm{kg}.
\]

NIST lists the Tc-98 **neutral-atom** relative atomic mass as $97.9072124(36)$ u. Converting with $1\,\mathrm{u}=1.66053906660\times10^{-27}$ kg gives approximately

\[
m_{\rm atom}(\mathrm{Tc98})=1.6257875\times10^{-25}\;\mathrm{kg}.
\]

The ratio is about $1.5817\times10^4$ (4.199 decades). Thus the old table cannot be applied to the same Tc-98 mass target as the later branch without a major change in the meaning of Q, the mass map, or both.

**Do not label this a direct falsification of every old geometric construction.** It shows that the old displayed table/formula, as written, does not reproduce the later Tc-98 mass target. The missing link is a source-defined projection from its integrated topological Q to the resolved nucleon/filament representation.

## 4. Reproduce the later Tc-98 arithmetic

The later calculation specifies:

\[
A=98,\qquad Q_{\rm strand}=3A=294,\qquad
m_0=1.0073\times10^{-27}\;\mathrm{kg},\qquad S=0.2621.
\]

For the declared geometric projection value

\[
B_{\rm geo}=\frac{3}{4\pi}=0.238732414637843,
\]

the intermediate baseline is

\[
m_{\rm linear}=\frac{Qm_0}{2B_{\rm geo}}
=6.2024715087\times10^{-25}\;\mathrm{kg}.
\]

Applying the stated smoothing factor gives

\[
m_{\rm eff}=m_{\rm linear}S
=1.6256677824\times10^{-25}\;\mathrm{kg}.
\]

If the separately stated bridge correction $\Delta_{\rm bridge}=8.2\times10^{-5}$ is then applied,

\[
m_{\rm eff,bridge}=m_{\rm linear}S(1+\Delta_{\rm bridge})
=1.6258010872\times10^{-25}\;\mathrm{kg}.
\]

Relative to NIST's neutral-atom value, the unbridged result is about $-0.00736\%$ and the bridged result about $+0.000835\%$.

### B choice is material

The same linear-times-smoothing calculation with

\[
B_{\rm stable}=0.24177
\]

instead gives

\[
m_{\rm eff}=1.6052429793\times10^{-25}\;\mathrm{kg},
\qquad
m_{\rm eff,bridge}=1.6053746092\times10^{-25}\;\mathrm{kg},
\]

about $-1.26\%$ relative to the neutral-atom value after the bridge.

The source set distinguishes $B_{\rm geo}$ and $B_{\rm stable}$, but the Tc-98 calculation's intended B choice must be cited explicitly. Do not substitute one for the other to force a match.

### Atomic mass is not nuclear mass

NIST's isotope table value is a neutral-atom mass. It includes the electrons and electronic binding. The calculation sometimes calls its result a “nuclear mass” or bare isotope mass. Those are not the same referent.

Subtracting 43 electron rest masses from the neutral-atom mass, without electronic binding corrections, gives only a rough estimate of the nucleus and shifts the Bgeo bridged result to about +0.0249% relative to that rough estimate. This is not an authoritative nuclear mass. Use the AME nuclide mass excess / nuclear mass data and the required electron-binding correction before describing the comparison as a nuclear-mass validation.

## 5. A separate proton/electron ratio inconsistency

The later summary also gives

\[
\mu=\frac{m_p}{m_e}=\frac{3}{2B^5}(1+\Delta_{\rm bridge})
\approx1836.152673.
\]

With the stated bridge correction:

- $B_{\rm geo}=3/(4\pi)$ gives $\mu\approx1934.5053$, about $+5.36\%$ from the stated target.
- $B_{\rm stable}=0.24177$ gives $\mu\approx1815.9957$, about $-1.10\%$ from the target.
- The B required by this equation to produce $1836.152673$ is about $0.24123683$, which is neither of the two stated B values.

This is not permission to introduce a third calibrated constant. It is a source/formula inconsistency to trace: verify which B belongs in which sector, the exact exponent/gear equation, whether the bridge factor is applied once or twice, and whether the stated target or intermediate values changed between versions.

## 6. Geometric work still required

The arithmetic above only verifies what the written expressions calculate. It does not derive the geometric smoothing factor or establish an independent prediction.

The next derivation must start from the actual 4D worldline/filament ensemble and its permitted composite geometry:

1. Recover the explicit embedding of the A nucleon worldlines and their three-strand internal braids into the composite nuclear worldtube.
2. Identify the precise geometric quantity whose projection/intersection density is $Q_{\rm top}$; derive its relationship, if any, to $Q_{\rm strand}=3A$ and $Q_{\rm coarse}=A$.
3. Derive the timewave/projective-resistance contribution from the action, including the coupling that changes with inter-braiding.
4. Derive $S(Q,n)$ from the recursive harmonic/HSUCV geometry. The current $S\approx0.2621$ appears as a repeated scalar and as a claimed packing/holonomy consequence, but the explicit integral, closed form, or solver output establishing it has not yet been recovered.
5. Derive $f(Q,\delta)$ beyond the listed lookup values. A table of exponents for Q=1, Q=3 and mass-ratio cases is not a general derivation for Q=294.
6. Define the regimes/units and distinguish $m_{\rm linear}$ as an intermediate from any deprecated final law.
7. Derive the neutron-proton mass gap from the geometry rather than treating nucleons as identical in a mass table. The archive itself lists this as an unpassed hurdle.
8. Separate nuclear mass from neutral atomic mass, including electron and binding-energy contributions.
9. Only then rerun the isotope table with the same definitions and constants across all entries.

Do not invent physical inputs, alter B or S to fit a target, or present a repeated table value as an independent measurement. The existing data/permission gates remain in force.

## 7. M-002 status and exit criteria

**Completed**
- M001 count correction: $Q_{\rm strand}=3A$ at resolved quark-filament scale; $Q_{\rm coarse}=A$ remains a separate permitted coarse-grained label; H-1 is a first-order Q=3 proton.
- Historical source branches and stated supersession of the inverse $1/Q$ model recovered.
- Tc-98 calculations reproduced for Bgeo and Bstable.
- NIST neutral atomic mass distinguished from the nuclear-mass referent.

**Open**
- Explicit defining map for $Q_{\rm top}$ and coarse-graining.
- Full $S(Q,n)$ derivation.
- Full $f(Q,\delta)$ derivation.
- Bgeo/Bstable sector map and p/e ratio inconsistency.
- Neutron/proton mass difference and isotope-structure dependence.
- Independent source-data reproduction using correct atomic/nuclear mass target.

**M-002 exit condition:** one source-linked, dimensionally consistent derivation must define Q at each resolution, derive the mass operator and smoothing function from the SAT geometry/action, use the same mapping over subatomic and nuclear regimes, reproduce the declared observables without target-dependent parameter switching, and pass an independent arithmetic/geometric audit. Until then the newer proportional/smoothing branch is the working revision lineage but not a closed mass derivation.

## 8. Provenance and external target

The NIST Tc-98 value is a neutral-atom relative atomic mass: 97.9072124(36) u. Its use here is a comparison target only. The AME2020 database provides separate nuclide mass-excess and related nuclear data; use the original AME tables/papers for a proper nuclear-mass comparison. Do not use the old spreadsheet/table row as a substitute.

## FLOW Tock-Tick

`SAT-MATH-002: ⌖◉⌕@⧖⤳▣✓⇢`

M2-01 Orient to the mass-sector sources; M2-02 select the Q-resolution and law-version conflict; M2-03 investigate the old and new isotope branches; M2-04 geometrize/reconstruct the 4D worldtube and timewave mass map; M2-05 connect that map to the explicit mass operator and smoothing function; M2-06 record the derived form; M2-07 independently verify source-data and atomic/nuclear target referents; M2-08 make the deliberate handoff only after the exit condition is met.

Current cursor: M2-05 has not been completed. The exact next operation is to recover the worldtube/timewave geometry and explicit (S(Q,n)) derivation from the cited action and source conversations.

`SAT-MATH-002: ⌖◉⌕⧖⤳@▣✓⇢`
