# SAT-MATH-002 — Nuclear mass scaling, Q-resolution, braid smoothing, and Tc-98

**Date:** 2026-12-11  
**Status:** HISTORICAL FORMULA FORENSICS / PARKED FROM THE ACTIVE MODEL BUILD  
**Parent:** SAT-MATH-001 (bookkeeping scope only)  
**Purpose:** preserve, compare and arithmetically check historical mass-formula branches without treating them as the current governing SAT/H(s)H mass law. The active geometry-first route is now SAT-MATH-003.

## Status correction — historical/quarantined branch, 2026-12-11

The HsH `INGESTION_LEDGER.md` (blob `8c095421bcc00d58059eddbcfdb7a62a1486bc13`) records that the later `H(s)H 2026 STARTUP DOCS.txt` synthesis classifies the older 24-cell/HSUCV, fixed-`Z_3`, (Q\leq3), hard-coded phase/particle assignments and **old exact mass formulas** as historical/quarantined. The startup synthesis also says mass was subsequently demoted from a fixed (Q)-formula to a geometric closure/resolution-cost problem involving curvature, torsion, pitch, length, orientation, medium deformation and binding. Its particle identity is a possible tuple of strand count, order, chirality, phase, holonomy, closure and interaction history, not a single integer.

The ingestion ledger is an assistant-assembled routing summary, not a substitute for the underlying source. Nevertheless, it is sufficient to stop treating the old mass formulas as the current active law. M002 remains valuable as a forensic record: it identifies incompatible meanings of (Q), version conflicts, target-dependent arithmetic and exact algebra errors. It does **not** authorize use of those formulas in the current SAT/H(s)H model.

**Forward-work rule:** do not derive a new (S(Q,n)), (B), (delta), bridge or mass-ratio fit by extending this historical branch. First recover the current worldline/worldtube–timesheet interaction geometry and covariant equations, then determine whether any of these historical expressions can be recovered as a limiting/effective result. If not, leave them historical.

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
| `..BRAMWELL_WORKSPACE/BRAM_CONVOS/INTERCONNECTED_FRAMEWORK.txt` — blob `70bc3b192d2cfeddd72aa6a2126544fa4880d97d` | Worker/conversation synthesis; direct author attribution not established | Gives the explicit candidate (S(Q,n)=B^{1-\delta}\approx0.262065), a Q=3A mass law, a piecewise exponent list, and a proton/electron ratio formula | New explicit power ansatz found; `\delta` is not defined, no Q/n dependence is specified on the right-hand side, and several adjacent equations do not arithmetically agree |
| `2026/SAT MATH — BACKBONE.txt` — blob `1854995be3311f565739f2be64269cbb0385a82f` | Large multi-version synthesis | Contains Q=3A and $m_{\rm eff}=Qm_0B^{f(Q,\delta)}S(Q,n)$, as well as other historical mass sections | Mixed compilation; cannot be treated as a single internally consistent derivation |
| `2026/SAT AUDIT — Refine .txt` — blob `247bda4b85a6849c9b0e7e8d8ac6b57cfccdf121` | Mixed dialogue transcript; speaker attribution not established in excerpt | Records an explicit contradiction between Q=3A in subatomic audits and Q=A in isotope tables, four-orders-of-magnitude mismatch under cross-application, unresolved $m\propto Q$ vs $1/Q$, and the proton/neutron mass gap | Valuable internal discrepancy record; not treated as Nathan Direct without speaker evidence |

### Historical version lineage — not a current law

The archive's internal February 2026 glossary records a change from the inverse $1/Q$ table to a proportional-mass branch. This is a historical version transition, not a derivation and not proof that the later formula is current. The newer H(s)H startup summary subsequently classifies the old exact mass formulas as historical/quarantined. Keep both branches for source archaeology; neither is a current mass law until it is re-derived from the active worldtube/timesheet geometry and approved through the current status controls.

The newer branch has a more explicit candidate expression than first recovered: a later worker/conversation synthesis writes $S(Q,n)=B^{1-\delta}\approx0.262065$. This is a power ansatz, not yet a derivation. It does not specify $\delta$ or show how $\delta$ depends on $Q,n$; without such a definition the right-hand side is constant and the displayed function arguments do no work. The explicit source is `..BRAMWELL_WORKSPACE/BRAM_CONVOS/INTERCONNECTED_FRAMEWORK.txt` (blob `70bc3b192d2cfeddd72aa6a2126544fa4880d97d`).

### Newly recovered smoothing expression — and its exact limitation

The later `INTERCONNECTED_FRAMEWORK.txt` source gives

\[
S(Q,n)=B^{1-\delta}\approx0.262065.
\]

It declares $B=3/(4\pi)\approx0.238732414$, but the reviewed source does not define the bare mass-sector $\delta$ or supply a derivation of it from the recursive harmonic/HSUCV packing geometry. The expression also has no explicit $Q$ or $n$ dependence on its right-hand side. It can be a genuine $S(Q,n)$ only if an additional relation $\delta=\delta(Q,n)$ is provided, or if the source intends a universal constant $S$ rather than a Q- and order-dependent function.

Solving the displayed expression backwards with the stated $B_{geo}$ and target $S$ gives

\[
\delta_{\rm implied}=1-\frac{\ln(0.262065)}{\ln(3/(4\pi))}
\approx0.06509946.
\]

This is an algebraic inversion of the stated target, not a source-derived or independently measured value of $\delta$. With $B_{stable}=0.24177$ the same target implies a different $\delta\approx0.05677384$. The source must state which B applies before this parameter can be interpreted.

The nearby mass exponent is written $f(Q,\delta)$, but only three cases are tabulated ($Q=1$, $Q=3$, and the proton/electron ratio); no general function of $Q$ or $\delta$ is given. The argument $\delta$ is not used in the listed cases. Thus the displayed master mass law is still incomplete for general nuclear $Q$ such as 9 or 294.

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

## 4. Reproduce the later Tc-98 arithmetic — preserve versioned inputs

The archive does not have one fully consistent set of inputs. Two source branches give slightly different numerical versions of the smoothing factor and mass anchor. Reproduce them separately rather than blending their most favorable values.

NIST lists the Tc-98 **neutral-atom** relative atomic mass as $97.9072124(36)$ u, corresponding to approximately $1.6257875109\times10^{-25}$ kg. This is a comparison target only; it is not the bare nuclear mass.

### Branch A — rounded working inputs in SAT UNODROP

[
A=98,\qquad Q_{\rm strand}=294,\qquad m_0=1.0073\times10^{-27}\,\mathrm{kg},\qquad S=0.2621.
]

With $B_{geo}=3/(4\pi)=0.238732414637843$,

[
m_{linear}=\frac{Qm_0}{2B_{geo}}
=6.2024715087\times10^{-25}\,\mathrm{kg}.
]

With no bridge multiplier,

[
m_{eff}=m_{linear}S
=1.6256677824\times10^{-25}\,\mathrm{kg},
]

which is $-0.00736\%$ relative to the neutral-atom value.

If the separately listed $\Delta_{bridge}=8.2\times10^{-5}$ is applied,

[
m_{eff,bridge}=1.6258010872\times10^{-25}\,\mathrm{kg},
]

which is $+0.000835\%$ relative to the neutral-atom value.

This is the rounded-input calculation behind the earlier near-match. Its status is conditional on which version of $m_0$, $S$ and the bridge rule is intended. The Tc-98 line in `SAT UNODROP.txt` itself reports the linear-times-smoothing expression; application of the bridge factor must be justified separately.

### Branch B — explicit power expression and more precise mass anchor in INTERCONNECTED_FRAMEWORK

The later file `..BRAMWELL_WORKSPACE/BRAM_CONVOS/INTERCONNECTED_FRAMEWORK.txt` gives $S=B^{1-\delta}\approx0.262065$ and $m_0\approx1.007276\times10^{-27}$ kg. Keeping those exact stated inputs,

[
m_{linear}=\frac{294(1.007276\times10^{-27})}{2B_{geo}}
=6.2023237282\times10^{-25}\,\mathrm{kg}.
]

Then

[
m_{eff}=m_{linear}(0.262065)
=1.6254119678\times10^{-25}\,\mathrm{kg}.
]

If the bridge factor is included,

[
m_{eff,bridge}=1.6255452516\times10^{-25}\,\mathrm{kg}.
]

Those are $-0.02310\%$ and $-0.01490\%$ respectively relative to the NIST neutral-atom mass. The explicit $S=0.262065$ branch therefore does **not** reproduce the earlier $+0.000835\%$ result with the same precision.

### B choice is material

For Branch B inputs, replacing $B_{geo}=0.2387324146$ with $B_{stable}=0.24177$ gives

[
m_{eff}=1.6049903787\times10^{-25}\,\mathrm{kg},\qquad
m_{eff,bridge}=1.6051219879\times10^{-25}\,\mathrm{kg}.
]

The bridged value is about $-1.2711\%$ relative to the neutral-atom target. The source set distinguishes $B_{geo}$ and $B_{stable}$, but the Tc-98 calculation's intended B must be stated from the governing source, not selected to force agreement.

### Atomic mass is not nuclear mass

The NIST value is a neutral-atom mass, including the electrons and electronic binding. The calculation sometimes calls its result “nuclear mass” or bare isotope mass; those are different referents. Subtracting 43 electron rest masses without electron-binding corrections gives only a rough nuclear-mass estimate of approximately $1.6253958074\times10^{-25}$ kg. Against this rough value, Branch B with the bridge is about $+0.00919\%$; this is still not an authoritative nuclear-mass comparison. Retrieve the AME nuclide mass excess/nuclear mass and apply the proper electron-binding correction before calling the comparison a nuclear-mass result.

**No independent prediction is established here.** The values $m_0$, $S$, B-sector choice and bridge term have not been demonstrated to be independent of the isotope target or other calibration data. The two close numerical variants must not be pooled as if they were one fixed, predeclared equation.

## 5. A separate proton/electron ratio inconsistency

The Interconnected Framework gives

\[
\mu=\frac{m_p}{m_e}=\frac{3}{2B^5}(1+\Delta_{bridge})
\approx1836.152673.
\]

Direct substitution does not support the displayed value:

- With $B_{geo}=3/(4\pi)=0.2387324146$, the formula gives $\mu\approx1934.5053$, about $+5.36\%$ from the stated target.
- With $B_{stable}=0.24177$, it gives $\mu\approx1815.9957$, about $-1.10\%$ from the target.
- Solving this same formula backwards for $1836.152673$ gives $B\approx0.24123683$, neither of the two stated B values.

There is a second, exact algebra error in the same source. Substituting $B=3/(4\pi)$ gives

\[
\frac{3}{2(3/(4\pi))^5}=\frac{512\pi^5}{81}\approx1934.34665,
\]

not $128\pi^5/81$ as printed. The printed simplification is smaller by a factor of four; multiplying it by $1.000082$ still does not give the quoted mass ratio.

This is not permission to introduce a third calibrated constant. Verify which B belongs in each sector, whether the factor $1/2$ is correct, the exact proton/electron gear equations, and whether the bridge is applied once or twice. Keep the formula's algebra separate from any later recalibration.

## 6. Geometric work still required

The arithmetic above only verifies what the written expressions calculate. It does not derive the geometric smoothing factor or establish an independent prediction.

The next derivation must start from the actual 4D worldline/filament ensemble and its permitted composite geometry:

1. Recover the explicit embedding of the A nucleon worldlines and their three-strand internal braids into the composite nuclear worldtube.
2. Identify the precise geometric quantity whose projection/intersection density is $Q_{\rm top}$; derive its relationship, if any, to $Q_{\rm strand}=3A$ and $Q_{\rm coarse}=A$.
3. Derive the timewave/projective-resistance contribution from the action, including the coupling that changes with inter-braiding.
4. Derive the bare mass-sector $\delta$ and show whether it is $\delta(Q,n)$. The power ansatz $S(Q,n)=B^{1-\delta}$ is now recovered, but the source does not define $\delta$, show its Q/order dependence, or derive it from the recursive harmonic/HSUCV geometry. Recover the explicit geometric map or variational expression that fixes it.
5. Derive $f(Q,\delta)$ beyond the listed lookup values. A table of exponents for Q=1, Q=3 and mass-ratio cases is not a general derivation for Q=294.
6. Define the regimes/units and distinguish $m_{\rm linear}$ as an intermediate from any deprecated final law.
7. Derive the neutron-proton mass gap from the geometry rather than treating nucleons as identical in a mass table. The archive itself lists this as an unpassed hurdle.
8. Separate nuclear mass from neutral atomic mass, including electron and binding-energy contributions.
9. Only then rerun the isotope table with the same definitions and constants across all entries.

Do not invent physical inputs, alter B or S to fit a target, or present a repeated table value as an independent measurement. The existing data/permission gates remain in force.

## 6.1 Internal equation consistency checks now exposed

The Interconnected Framework adds exact expressions, but they expose further reconciliation obligations:

1. **Two Tc/He baseline normalizations.** The metrological table writes the He-3 mass as $Qm_0B^{-1}S(Q,n)(1+\Delta_{bridge})$, while its Tc-98 entry and the separate mass law use $Qm_0/(2B)\,S$. For the same Q, m0, B and S, these differ by exactly a factor of two. A sector-specific derivation may justify this, but none is supplied adjacent to the table; do not silently select one.
2. **The p/e arithmetic does not follow from its stated B.** The text states $\mu=3/(2B^5)(1+\Delta_{bridge})\approx1836.152673$ while also setting $B=3/(4\pi)$. Direct substitution gives $\mu\approx1934.5053$, not 1836.152673. The displayed simplification to $128\pi^5/81\times1.000082$ is also not 1836.152673. This is an actual arithmetic/parameter inconsistency, not just missing provenance.
3. **The m0 anchor varies.** The Interconnected Framework uses $m_0\approx1.007276\times10^{-27}$ kg; other mass notes use $1.0073\times10^{-27}$ kg. Trace which measured or derived rest-mass quantity m0 denotes and use one declared precision/definition per calculation.
4. **The constituent sum may double-count a shadow term.** The same source writes $Q=3A=\sum_i W_i+L$ and calls $L$ a leptonic shadow count. It does not say whether L is zero for a bare nucleus, already included in the projection, or an additional contribution for neutral atoms. Define the counting set and the meaning of L before using the equality generally.
5. **The bridge factor remains a correction term, not yet a derived consequence.** Its numerical value $8.2\times10^{-5}$ appears in the formula, but the source set still needs an independently traceable derivation from the relevant mechanical/geometric coupling. It may not be used to improve a residual until its definition and origin are fixed.

These are not a replacement for the geometrical derivation. They identify exactly which definitions and algebra must be repaired before claiming a unified mass operator.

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

**Forensic close condition:** the source lineage, resolution changes, arithmetic and algebraic defects are recorded without loss of provenance. That forensic purpose is substantially complete. Any future attempt to recover a mass law from these expressions is a new derivation task: it must start from the current source-defined worldline/worldtube–timesheet geometry and derive the relevant maps from the covariant equations. M002 is not an instruction to continue fitting (S), (B), (\delta), or a mass ratio.

## 8. Provenance and external target

The NIST Tc-98 value is a neutral-atom relative atomic mass: 97.9072124(36) u. Its use here is a comparison target only. The AME2020 database provides separate nuclide mass-excess and related nuclear data; use the original AME tables/papers for a proper nuclear-mass comparison. Do not use the old spreadsheet/table row as a substitute.

## FLOW Tock-Tick

`SAT-MATH-002: ⌖◉⌕⧖▣✓⇢`

M2-01 Orient to the mass-sector sources; M2-02 select the Q-resolution and law-version conflict; M2-03 investigate the old and new isotope branches; M2-04 geometrize/reconstruct the 4D worldtube and timewave mass map; M2-05 connect that map to the explicit mass operator and smoothing function; M2-06 record the derived form; M2-07 independently verify source-data and atomic/nuclear target referents; M2-08 make the deliberate handoff only after the exit condition is met.

**Disposition:** PARKED / HISTORICAL FORMULA FORENSICS. Do not continue the old smoothing derivation as current theory work. The active geometry-first continuation is SAT-MATH-003.
