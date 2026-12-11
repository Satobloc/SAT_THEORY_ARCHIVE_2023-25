# SAT-MATH-001 — H-1 / proton Q-count and nuclear coiling order

**Date:** 2026-12-11  
**Status:** source-based bookkeeping correction; downstream geometric derivation still open.  
**Primary source:** `ORDERS.txt` (preserved unchanged).  
**Cross-reference only:** `SAT-TO-STANDARD 2.txt` contains an assistant-authored secondary synthesis that had already noticed the H-1/proton ambiguity. It is not treated as Nathan-authored source or as proof.

## 1. Source statements to reconcile

`ORDERS.txt` states:

- (Q) is the fundamental quark/filament count and an integer.
- A nucleon is a first-order three-filament braid: (Q=3).
- He-3 is (Q=9), described as three (Q=3) nucleons in a second-order supercoil.
- Li-4 is (Q=12), also assigned second-order coiling, with a separate proposed instability.
- The text says nuclear (Q) is “atomic number times 3.”
- The same note assigns H-1 (Q=3), coiling order 2, then explicitly questions whether H-1 is simply a proton or a second-order proton composite. It observes that a distinct H-1 structure would imply a substantial proton/H-1 mass or size anomaly.

These statements mix the proton count (Z), the neutron count (N), the total nucleon count (A), and the independent coiling-order label.

## 2. Repair the count variable

Define the ordinary nuclear bookkeeping quantities:

[
A=Z+N.
]

The source says each nucleon contains three quark filaments and defines (Q) as their fundamental count. Therefore the resolved constituent count is

[
oxed{Q=3A=3(Z+N).}
]

It is not (3Z): counting protons alone omits the three constituent filaments belonging to each neutron.

| Nucleus | (Z) | (N) | (A) | Resolved (Q=3A) | Reading |
|---|---:|---:|---:|---:|---|
| H-1 | 1 | 0 | 1 | 3 | one proton nucleon |
| D-2 | 1 | 1 | 2 | 6 | two nucleons |
| He-3 | 2 | 1 | 3 | 9 | three nucleons |
| Li-4 | 3 | 1 | 4 | 12 | four nucleons |

There is also an explicitly acknowledged coarse-grained description in `ORDERS.txt`: unresolved nucleons can each be treated as one effective filament. At that resolution, (Q_{mathrm{coarse}}=A). That is not the same (Q) as the resolved quark-filament count (3A). Both descriptions can be used only when the resolution level is stated.

## 3. Repair the H-1 identity/order entry

H-1 is the proton. The source itself states that, if H-1 is identical to the proton, hydrogen calculations must use the proton's first-order (Q=3) braid. It separately recognizes that a second-order H-1 distinct from the proton would require a conspicuous observable difference.

The internally consistent working assignment is therefore:

[
oxed{mathrm{H!-!1}=mathrm{proton},qquad Q=3,qquad n=1.}
]

Here (n) is the coiling/composition-order label and is not computed from (Q) alone. The second-order construction is reserved for a multi-nucleon composite where the source supplies an inter-nucleon supercoil. D-2, He-3 and Li-4 are candidates in that class; their actual nesting geometry must still be recovered and specified.

## 4. Geometric interpretation

Keep the bookkeeping hierarchy separate:

1. A quark-filament is a constituent.
2. Three constituent filaments form one nucleon's first-order braid.
3. A nucleus contains (A=Z+N) nucleons, hence (3A) resolved constituent filaments.
4. A second-order nuclear geometry, when present, is a composition of nucleon structures. It is not an extra proton hidden inside H-1.

The correction does not invent a new primitive. It repairs the count variable and prevents an H-1 particle from being assigned a second-order internal structure inconsistent with its identity as a proton.

## 5. What is and is not established here

**Established by the source's own definitions and examples:** the resolved count should be (Q=3A), not (3Z); H-1 is the proton and uses the source's first-order (Q=3) nucleon structure.

**Not established by this bookkeeping correction:** the exact inter-nucleon braid embedding, the second-order closure rules, Li-4 instability, braid-smoothing corrections, or any numerical mass-spectrum result. Those require the actual worldline/filament geometry and source equations, not an extrapolation from the count table.

## 6. Next corrective operation

Trace the corrected (A,Z,N,Q,n) variables through:

- `STANDARD ATOM (nolat).pdf`
- `KEY CALCULATIONS.txt`
- `MASS SPECTRUM CALCULATION.txt`
- `FINAL.pdf`
- `FINAL_CLOSURE.pdf` (currently empty in the archive; original source recovery required before it can be read)
- the `..MATHEMATICAL_REPOSITORY` entries that point to the relevant source equations.

For each equation, record whether it uses proton number, neutron number, mass number, resolved quark count, or coarse-grained nucleon count. Then write the explicit geometry map from the ordered nucleon worldlines to the composite nuclear worldtube. Do not calculate with invented fixtures; use actual sourced measurements or obtain Nathan's explicit prior permission for a data-free mathematical calculation.

## Provenance

The source `ORDERS.txt` remains untouched. This file is a dated correction addendum. It does not erase the original uncertainty or promote downstream physical claims.

**FLOW Tock-Tick**

`SAT-MATH-001: ⌖◉⌕⧖⤳▣@✓⇢`

M-01 to M-06 are complete: orient, select the ambiguity, inspect the original source, separate the count variables, infer the internally consistent count and H-1 identity, and record the correction. M-07 `✓` is next: verify downstream equations and geometry against the corrected variables.
