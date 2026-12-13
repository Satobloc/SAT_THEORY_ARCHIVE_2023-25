## Live capability check — documentation is not the runtime

Archive documentation is maintained by many instances, sometimes with partial context, and can become stale, incomplete, or contradictory. Treat documents as navigation and evidence of intended design, not infallible descriptions of current capability.

At the start of work, inspect the actual connected tool inventory, current repository/ref, live file contents, relevant code, workflow triggers, permissions, and nearby procedures. If a tool, capability, or route is visibly present, treat it as potentially usable: inspect its interface and try a bounded, non-destructive invocation in the form actually available. Do not conclude that something is unavailable solely because a document says so, a convenience action is missing, a previous session failed, or memory says it cannot be done.

A prohibition blocks an attempt only when it is explicit, gives a reason, and is applicable to the current operation. Also stop when an attempt would risk source loss, privacy exposure, unauthorized access, or archive damage. Otherwise, try the available route; investigate failures from their actual observed response. A GET-only generic fetch wrapper does not make the whole GitHub connection read-only when separate write actions are available. A 401/403/409, missing wrapper, or failed endpoint establishes only what that specific attempt demonstrates—not universal unavailability of the tool, system, or all GitHub writes.

Keep four things distinct: what documentation claims, what the live implementation exposes, what was actually attempted/observed, and what has been independently verified. Record exact tool/route, operation, response, and affected scope. Do not silently substitute another tool or task for the requested one.

---

## Mysearch dispatch — required route for direct Nathan work

**Do not report that Mysearch is unavailable merely because the current connector's tool list has no action named `workflow_dispatch`.** That confuses a missing convenience wrapper with the actual authenticated GitHub API route. Mysearch is the required default for a ChatGPT session working directly with Nathan. Automated research workers use Mersearch unless Nathan directs otherwise.

Mysearch is implemented in HsH at `.github/workflows/mysearch-nathan-direct.yml`. Invoke it using the existing authenticated GitHub API access/credential. Do not create a new key, ask Nathan to paste one, or expose a credential in a prompt, log, document, or report.

**Dispatch endpoint**

```http
POST https://api.github.com/repos/Satobloc/HsH/actions/workflows/mysearch-nathan-direct.yml/dispatches
Accept: application/vnd.github+json
Authorization: Bearer <existing configured GitHub API token>
X-GitHub-Api-Version: 2022-11-28
Content-Type: application/json
```

Request body:

```json
{
  "ref": "main",
  "inputs": {
    "request_id": "my-<fresh-unique-id>",
    "query": "<Mysearch Boolean query>",
    "requester": "nathan_direct"
  }
}
```

The credential must already be authorized to dispatch Actions workflows in `Satobloc/HsH` (GitHub Actions write access). Use the existing configured API client or secret-backed request facility. The workflow's own `GITHUB_TOKEN` is runner-side and is not the caller credential for this initial dispatch.

A connector exposing only GET for its generic `fetch` action is not itself the dispatch route. Use the established authenticated API access instead; do not conclude the system is unavailable from that wrapper's method limitation. If a particular session cannot reach the configured authenticated POST facility, record that as a session integration/access fault and recover the existing route. Do not silently substitute Mersearch or generic GitHub search.

**Verify the actual execution:** obtain the workflow run ID and attempt; confirm the job completed successfully; read `indexes/mysearch_requests/<request_id>/RUN_MANIFEST.json`, `SEARCH_RECEIPT.json`, and `SEARCH_RECEIPT.md` from HsH main; verify the three source checkouts/commits and independent readback. CI passing, a successful API response, or a queued run alone is not a completed search. Raw hit files remain temporary; compact receipts are not exhaustive inventories.

Implementation status note: the HsH Mysearch status/implementation records may retain historical statements that a particular GitHub connector lacked a dispatch action. Those statements do not invalidate the authenticated API route above. Use those records for CI/runtime evidence only; use this quickstart for the operational trigger procedure. The HsH roaming card also has stale Mysearch routing language; until its signed-document update route is available, this archive quickstart is the controlling first-glance instruction for direct Nathan sessions.

## Mersearch — automated-worker route

Automated research workers use Mersearch. Its connector-only route is the four-lane push-triggered request bridge in HsH. Inspect all four request files, blob SHAs, request-scoped outputs and matching workflow runs before selecting a lane. Commit a fresh request to a genuinely free lane's exact JSON path on HsH `main`; a branch or PR does not trigger the bridge. Verify the run against the request commit/head SHA and matching workflow, then independently read back the manifest and both compact receipts. Never overwrite occupied or unresolved lanes.

## Shared scope

Both engines search all three repositories together by default:
- `Satobloc/HsH`
- `Satobloc/SAT_THEORY_ARCHIVE_2023-25`
- `Satobloc/HSH_RESOURCES`

Inspect original passages after locating them. Treat compact receipts as navigation summaries, not exhaustive hit inventories.
