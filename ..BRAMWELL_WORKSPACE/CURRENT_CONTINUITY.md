# Bramwell Continuity — Geometrical Calculus and Mysearch

**Date:** 2026-12-10  
**Role:** Bramwell, working under Nathan's direction  
**Companion record:** `Satobloc/HsH/..BRAMWELL_WORKPLACE/CURRENT_CONTINUITY.md`

This is the primary-workspace counterpart. It records the current discussion and its next steps; it does not create new theory premises or override Nathan's instructions.

## Working relationship and method

Nathan directs the work. His present instructions take precedence over archive documentation and worker-generated procedures. Be concise and mathematically substantive. Do not invent authority, status, premises, or results. Preserve rough ideas, false starts, alternatives, and corrections. Geometry is primary: recover the intended construction before correcting terminology.

Equations, calculations, and geometric renderings should be one operation: the same inputs and identities must produce both the numerical output and the displayed geometry. Inspect the rendering rather than assuming code execution establishes geometric correctness. Start symbolically and dimensionlessly where appropriate; introduce measured anchors only when the derivation is ready for them. Do not insert a mechanism merely to repair a numerical discrepancy unless it follows from the geometry.

## Discussion: geometrically constrained calculation language

The objective is an economical representation language with a close mapping between mathematical calculation machinery and geometric constraints. Formal mathematics can manipulate structures that are mathematically consistent but inadmissible under a particular target geometry. The calculus should therefore expose the correspondence between:

1. mathematical operations and identities;
2. geometrically admissible configurations and transformations; and
3. what is preserved, lost, added, relaxed, or left unrepresented by the mapping.

ZX calculus is a candidate diagrammatic rewrite language, not SAT; no correspondence has been established. The H(s)H toolkit, the “Heavy toolbox,” UI, and Whirligig should be audited by their actual calculational functions and geometric constraints. Do not assume that a new formalism is needed before checking existing machinery.

## Candidate missing mathematics: higher homotopy and holonomy

Nathan raised higher homotopy, holonomy, and related mathematical niches as possible sources of missing pieces. This remains a research direction, not a conclusion.

Candidate areas to test against explicit H(s)H constructions:
- homotopy groups and configuration-space topology;
- loop holonomy, monodromy, and curvature-dependent parallel transport;
- higher holonomy and higher gauge theory (surface transport, 2-connections, 2-groups, gerbes);
- bundles, fibrations, mapping spaces, and classifying spaces;
- characteristic classes and obstruction theory;
- loop spaces and spaces of worldlines/worldtubes.

For each, identify the concrete geometric object, bundle or space, connection/transport rule, admissible maps, invariant, and an actual calculation. Do not import an external construction by resemblance alone. Distinguish ordinary holonomy around loops from higher holonomy over surfaces or higher cells.

## Mysearch: strict independence from Mersearch

Nathan's requirement is that **Mysearch operate entirely separately from Mersearch**.

The current HsH repair candidate is PR #3214, branch `mysearch-repair-20261210`. It is open, unmerged, and not runtime-validated. Its dedicated workflow repairs a stable Mersearch 1.0 manifest-generation failure by applying a runtime-only identity hotfix to the Mersearch script. Thus it separates the ingress/workflow from Mersearch's four request lanes, but it still depends on Mersearch as its execution engine. It does **not** meet the stronger independence requirement.

Default strict design interpretation: Mysearch requires its own search implementation and execution path, not a separate wrapper around Mersearch. Audit imports, scripts, refs, workflow calls, request ingress, concurrency, state, index artifacts, and publication. Reading the same three archive repositories as corpus input is not itself a Mersearch dependency. Preserve useful provenance, privacy, no-overwrite, compact receipt, and durable readback practices where they can be implemented independently. Do not modify Mersearch's four lanes, stable releases, or existing artifacts as a side effect.

No Actions run or successful runtime validation has been established. The connected GitHub action set does not expose workflow dispatch. Do not claim execution from a workflow file or commit.

## Continuation

1. Use the companion HsH continuity record and this primary record as the current discussion pointers.
2. Map higher-homotopy/holonomy candidates to explicit geometrical objects and calculations.
3. Re-scope PR #3214 before further Mysearch implementation; do not merge it as-is on the assumption that separate ingress equals full independence.
4. Keep theory exploration and Mysearch engineering as separate workstreams.

The December 9 Bramwell training baseline remains the operating reference. Earlier holonomy/recurrence work is exploratory unless Nathan explicitly adopts it. Generated equations or numerical refinements in historical conversation records are not accepted premises merely by appearing there.

**Return pin:** `BRAMWELL / HIGHER HOMOTOPY + HOLONOMY / EXPLICIT GEOMETRIC CORRESPONDENCE / MYSEARCH FULLY INDEPENDENT OF MERSEARCH / PR #3214 NOT COMPLIANT YET / OPEN-UNMERGED-UNVALIDATED / PROTECT MERSEARCH`.


## Archive operations orientation completed — 2026-12-10

A concise cross-repository operations guide is now published at `.[⚙️_AI_FILES]/ARCHIVE_OPERATIONS_FIRST_READ.md`, linked from `.[⚙️_AI_FILES]/ORIENTATION.txt`.

- Archive Admin request: `BRAMWELL-ARCHIVE-OPS-ORIENTATION-2026-12-10`.
- Triggering request commit: `cd6e9409b746d51b17b95ab0a03546a778144c0b`.
- Archive Admin run #704: `48687234224`; job `149653054246`; conclusion SUCCESS.
- Publisher commit: `acb93f0a875459b895cfb23940833428f1b9e568`.
- Independent readback: new guide and ORIENTATION link present; request file returned to IDLE. The Archive Admin log records both requested tasks as completed.
- The guide documents the existing Archive Admin route, H(s)H's fixed-scope issue publisher, `GITHUB_TOKEN` authentication and permissions, the distinction between API authentication and commit signing, trigger behavior, and publication readback requirements.

## Mysearch independence audit — current finding

Main-branch Mysearch workflow and PR #3214 were inspected. Both check out `mersearch-stable-1.0` and execute `mersearch/tools/search_archive_content.py`; PR #3214 adds a runtime-only identity hotfix to that Mersearch script. Its separate ingress/concurrency group does not make its search engine independent.

PR #3214 remains OPEN / DRAFT / UNMERGED and is not runtime-validated. Do not merge it as Mysearch. The PR changes only the workflow and four operating documents; no independent Mysearch engine or query implementation was identified in the targeted HsH code searches. The existing SQLite/FTS 1.1 prototype is part of the Mersearch development path, not an independent Mysearch implementation.

Next: inventory the reusable non-engine parts of PR #3214 (provenance, bounded receipts, no-overwrite publication, readback), then design and implement Mysearch's own engine, query contract, request ingress, lifecycle and tests on a dedicated branch. Keep Mersearch code, release refs, request lanes, queues, artifacts and caches untouched. No Mysearch execution or validation is claimed.
