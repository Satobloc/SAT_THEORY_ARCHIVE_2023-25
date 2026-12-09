# SAT-MATH-001 — H-1 Q-count and nuclear coiling order

**Date:** 2026-12-09  
**Status:** SOURCE-BASED BOOKKEEPING CORRECTION / READY FOR TECHNICAL REVIEW  
**Parent:** Nathan's December 9 directive to repair mathematical and geometric defects from the SAT archive.  
**Primary source:** `ORDERS.txt` (preserved unchanged).  
**Cross-reference:** `SAT-TO-STANDARD 2.txt` contains an earlier secondary summary of the H-1/proton ambiguity and a compatible proposed resolution. It is not used as the controlling source.

## Problem recovered from the source

`ORDERS.txt` gives the following model rules and examples:

- (Q) counts fundamental quark/filament constituents and is an integer.
- A quark-filament contributes one unit; a nucleon is a three-quark braid, (Q=3), first-order.
- He-3 is assigned (Q=9), second-order.
- Li-4 is assigned (Q=12), second-order, with a separate proposed geometric-instability note.
- The prose says that nuclear (Q) is “atomic number times 3.”
- The same note writes H-1 as (Q=3), second-order, then explicitly questions whether H-1 is simply a proton or a second-order coil distinct from one.

Two bookkeeping variables have been conflated: proton number (Z) and total nucleon number (mass number) (A). The H-1 entry also assigns a composite coiling order to a one-nucleon system.

## Correction

Let

[
A=Z+N
]

be the total number of nucleons, with (Z) protons and (N) neutrons. Under the source's own rule that each nucleon contributes three quark-filaments,

[
oxed{Q=3A=3(Z+N),quad	ext{not}quad Q=3Z.}
]

This is the integer constituent count implied by the stated model definition. It counts proton and neutron constituents alike.

| Nucleus | (Z) | (N) | (A) | (Q=3A) | Structural bookkeeping |
|---|---:|---:|---:|---:|---|
| H-1 | 1 | 0 | 1 | 3 | one proton / first-order nucleon braid |
| D-2 | 1 | 1 | 2 | 6 | two-nucleon composite / second-order candidate |
| He-3 | 2 | 1 | 3 | 9 | three-nucleon composite / second-order |
| Li-4 | 3 | 1 | 4 | 12 | four-nucleon composite / second-order; preserve the source's separate instability claim as a hypothesis |

The H-1 nucleus is the proton. It therefore has the same (Q=3), first-order nucleon structure as a proton; it is not a second-order coil of a proton. The second-order construction belongs to multi-nucleon composites. A hypothetical second-order H-1 distinct from a proton would require a separately defined geometric object and a distinct observable; the archived note itself recognizes the large proton/H-1 anomaly such a distinction would imply.

## Why this is the geometrically faithful repair

The hierarchy must track the object actually being composed:

1. A quark-filament is the constituent.
2. Three quark-filaments form one nucleon braid ((Q=3), first-order).
3. A nucleus with (A>1) contains multiple nucleons and can carry the next-order inter-nucleon construction.
4. Counting protons alone ((3Z)) would omit the three quark-filaments belonging to every neutron. It therefore fails the source's own constituent-count definition.

This separates two independent descriptors:
- (Q): total fundamental quark-filament count.
- (n): coiling/composition order.

Do not infer (n) from (Q) alone; use the explicit nesting/composition in the source geometry. The present correction sets H-1 to (n=1) and retains the existing multi-nucleon (n=2) assignments as the working rule.

## Scope and remaining work

**Corrected now:** the (A) versus (Z) count; H-1's identity with the proton; H-1's first-order bookkeeping.

**Not established by this note:** the full geometric derivation of second-order inter-nucleon meshing, the stability criterion for Li-4, any braid-smoothing mass correction, or the quantitative nuclear mass spectrum. Those require their own equations and geometric construction in the relevant source documents.

**Next source-led work:**
1. Trace the (Q=3A) rule through `STANDARD ATOM (nolat).pdf`, `MASS SPECTRUM CALCULATION.txt`, `KEY CALCULATIONS.txt`, `FINAL_CLOSURE.pdf`, and the relevant mathematical-repository records.
2. Write the explicit map from the ordered constituent worldlines/filaments to the composite nucleus and its coiling-order label.
3. Check every mass-spectrum equation for whether it uses (A), (Z), nucleon count, quark count, or a coarse-grained nucleon count.
4. Recompute only from actual cited physical data or with specific prior permission for a data-free mathematical calculation. Keep fitted inputs separate from derived values.

## Provenance and correction rule

`ORDERS.txt` is retained unchanged as the historical source. This addendum records a dated correction; it does not rewrite the original author's uncertainty out of the archive. Update downstream equations and tables only after their actual source dependencies have been inspected.

## Tock-Tick

`SAT-MATH-001: ⌖◉⌕⧖⤳▣@✓⇢`

Ticks M-01 through M-06: orient to the source; select the bounded ambiguity; inspect the source and crosswalk; separate the count variables; derive the corrected bookkeeping; record this addendum.  
Next: M-07 `✓` — inspect downstream equations against the exact source geometry and verify their use of (A), (Z), (Q), and (n).
