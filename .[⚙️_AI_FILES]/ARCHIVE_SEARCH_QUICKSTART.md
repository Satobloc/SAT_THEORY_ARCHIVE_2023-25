# Archive Search Quickstart — Mysearch and Mersearch

**Default: use Mysearch for archive searches.** Do not begin with GitHub code search, ordinary file search, the Conversation Viewer, or a manual one-repository scan when the task is an archive search. Mysearch and Mersearch are repository-resident search systems operated through the connected GitHub repository/Actions interface; they are not standalone search tools that must appear by name in a tool list.

## Mysearch — default route

- Workflow: `.github/workflows/mysearch-nathan-direct.yml` in `Satobloc/HsH`.
- Trigger: GitHub Actions `workflow_dispatch`, invoked through the connected GitHub workflow-trigger capability.
- Inputs: fresh immutable request ID beginning `my-`, Mysearch Boolean query, requester `nathan_direct`.
- Corpus: `Satobloc/HsH`, `Satobloc/SAT_THEORY_ARCHIVE_2023-25`, and `Satobloc/HSH_RESOURCES`.
- Durable output: HsH `indexes/mysearch_requests/<request_id>/` with `RUN_MANIFEST.json`, `SEARCH_RECEIPT.json`, and `SEARCH_RECEIPT.md`.
- Raw search-result files remain in temporary Actions storage; compact receipts are not exhaustive hit inventories.

Verify the exact workflow run and attempt, successful job conclusion, all three checkouts/source commits, request-scoped manifest and receipts, and independent readback. A workflow definition, accepted trigger, queued run, or successful checkout alone is not a completed search.

**Do not conclude Mysearch is unavailable because no standalone Mysearch tool appears in the tool list.** Use the GitHub connector's documented workflow-trigger path. Report the runtime state actually verified; CI validation and live runtime validation are separate.

## Mersearch — alternate / complementary route

Use Mersearch when explicitly requested, when its stable-1.0 behavior is required, or when Mysearch is unavailable or unsuitable.

The connector-only route is a push-triggered request bridge in HsH. Inspect all four request files and their blob SHAs, prior request-scoped outputs, and matching runs before choosing a free lane. A commit to the selected request JSON path on HsH `main` triggers its path-filtered workflow:

- Lane 1: `WORKSPACES/COMMON/MERSEARCH_REQUEST.json`
- Lane 2: `WORKSPACES/COMMON/MERSEARCH_REQUEST_LANE_2.json`
- Lane 3: `WORKSPACES/COMMON/MERSEARCH_REQUEST_LANE_3.json`
- Lane 4: `WORKSPACES/COMMON/MERSEARCH_REQUEST_LANE_4.json`

Never overwrite an occupied or unresolved lane. Verify the run against the request commit/head SHA and matching workflow, then independently read back the manifest and both compact receipts. Mersearch also searches the three repositories listed above. Its durable receipts are bounded navigation summaries, not exhaustive raw hit inventories.

## Search scope and source handling

Search all three repositories together by default:
1. `Satobloc/SAT_THEORY_ARCHIVE_2023-25` — original SAT / GLASS history.
2. `Satobloc/HsH` — current H(s)H work and conversation archive.
3. `Satobloc/HSH_RESOURCES` — supporting literature, datasets, references and tools; not theory authority.

Respect repository access and source classification. If one repository is unavailable, name it and label coverage partial. Search conceptually and historically: current term, older synonyms, descriptive phrases, alternate framing, neighboring concepts and likely dates. Inspect original passages after locating them; record repository, path, commit/ref, author/speaker, date and source status. An index hit or compact receipt is a pointer, not a substitute for the source.

## Fallback

Generic GitHub search or manual retrieval is a disclosed fallback only when the documented Mysearch/Mersearch connector-trigger route genuinely cannot be operated after checking the connector action specifications and workflow instructions. State the exact blocker, actual scope and limitations. Never label fallback results as Mysearch or Mersearch.

## HsH operating instructions

- `WORKSPACES/COMMON/MYSEARCH_STATUS.md`
- `WORKSPACES/COMMON/MYSEARCH_IMPLEMENTATION_PLAN.md`
- `WORKSPACES/COMMON/MERSEARCH_WORKER_START_HERE.md`
