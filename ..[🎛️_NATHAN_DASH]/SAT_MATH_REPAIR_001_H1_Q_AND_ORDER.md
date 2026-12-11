# SAT-MATH-001 — H-1 / proton Q-count and nuclear coiling order

**Date:** 2026-12-11  
**Status:** CLOSED AT BOOKKEEPING SCOPE ONLY; mass-law reconciliation continues in SAT-MATH-002.  
**Primary source:** `ORDERS.txt` (preserved unchanged).  
**Cross-reference:** `SAT-TO-STANDARD 2.txt` is an assistant-authored secondary synthesis, not Nathan-authored authority or proof.

## Source statements reconciled

`ORDERS.txt` defines Q as the integer fundamental quark/filament count and describes each nucleon as a first-order three-filament braid, (Q=3). Its He-3 example assigns (Q=9), with three Q=3 nucleons in a second-order supercoil; Li-4 is assigned Q=12. The same document says nuclear Q is “atomic number times 3” and assigns H-1 Q=3, coiling order 2, before explicitly questioning whether H-1 is simply the proton or a distinct second-order composite.

These entries conflate proton count, neutron count, total nucleon count, resolution level, and coiling order.

## Bookkeeping repair

Define

[
A=Z+N.
]

At resolved quark-filament level, the source's three-filaments-per-nucleon rule gives

[
oxed{Q_{m strand}=3A=3(Z+N),}
]

not (3Z). Counting only protons would omit the three quark-filaments of every neutron.

| Nucleus | (Z) | (N) | (A) | (Q_{m strand}=3A) |
|---|---:|---:|---:|---:|
| H-1 | 1 | 0 | 1 | 3 |
| D-2 | 1 | 1 | 2 | 6 |
| He-3 | 2 | 1 | 3 | 9 |
| Li-4 | 3 | 1 | 4 | 12 |

`ORDERS.txt` also explicitly permits a coarse-grained view in which each unresolved nucleon is treated as one effective strand. At that resolution,

[
Q_{m coarse}=A.
]

That is a different bookkeeping resolution, not the same count as (Q_{m strand}=3A). It cannot be substituted silently inside an equation. Nor does the count alone establish whether a separate integrated topological charge (Q_{m top}) is identical to either one; that mapping is part of M002.

## H-1 assignment

H-1 is the proton. The source says that when H-1 and the proton are identical, hydrogen calculations must use the proton's first-order Q=3 braid. The internally consistent assignment is therefore

[
oxed{mathrm{H!-!1}=mathrm{proton},qquad Q_{m strand}=3,qquad n=1.}
]

Here (n) is the coiling/composition-order label. It is not computed from Q alone. A second-order inter-nucleon construction belongs to a multi-nucleon composite if and when the source geometry supplies that construction; it is not an additional proton hidden inside H-1.

## Closure and boundary

**Closed:** the local count-variable repair and H-1 identity/order assignment, relative to the definitions and examples in `ORDERS.txt`.

**Not closed:** the map between resolved strand count, coarse-grained nucleon count and integrated topological/intersection charge used in later mass laws; the multi-nucleon worldtube embedding; second-order closure rules; the neutron-proton mass gap; braid smoothing; and the nuclear mass spectrum.

The later archive contains both a historical Q=A, (m_0/Q) isotope-table branch and a newer Q=3A proportional/smoothing branch. M001 does not resolve that wider conflict. See [SAT-MATH-002 — Mass Law, Q-resolution and Tc-98](SAT_MATH_REPAIR_002_MASS_LAW_Q_B_SMOOTHING_TC98.md).

The original `ORDERS.txt` remains untouched. This addendum records a source-based bookkeeping resolution and does not promote downstream physical claims.

## FLOW Tock-Tick

`SAT-MATH-001: ⌖◉⌕⧖⤳▣✓⇢`

M-01 through M-07 are complete at bookkeeping scope: orient, select the ambiguity, inspect the source, separate count variables, establish resolved and coarse-grained labels, repair H-1, record and verify against the source examples. The mass-law derivation is a separate Tock, M002.

