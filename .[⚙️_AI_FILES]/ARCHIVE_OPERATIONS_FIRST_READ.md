# Archive Operations — First Read

Purpose: establish the existing operating environment before creating tools, workflows, credentials, or publication mechanisms. This is an operations map, not theory authority.

## Repository roles

- `Satobloc/SAT_THEORY_ARCHIVE_2023-25`: historical SAT source, provenance, reconstruction, and archive machinery.
- `Satobloc/HsH`: live H(s)H work, current controls, worker coordination, formalization, and shared operational routes.
- `Satobloc/HSH_RESOURCES`: supporting resources and references; not theory authority. Respect its access and publication boundaries.

Read each repository's own front door and current operating controls. Do not assume that a route documented in one repository automatically applies to another.

## Existing write and execution routes

### SAT archive

Routine archive operations are request-driven:

1. Read `.[⚙️_AI_FILES]/ORIENTATION.txt`, `🪧_WAYFINDING.txt`, `RESOURCES.txt`, and the relevant tool/workflow documentation.
2. Inspect `.[⚙️_AI_FILES]/REQUESTS/archive_admin_task.txt` before changing it.
3. Submit a bounded supported TASK block to that request file. Its push triggers `.github/workflows/archive-admin.yml`.
4. Archive Admin runs `.[⚙️_AI_FILES]/TOOLS/archive_admin.py`, records logs, and commits generated outputs. Workflow-generated commits use the documented loop guard.
5. Inspect `.[⚙️_AI_FILES]/LOGS/archive_admin/`, `LOGS/workflows/`, and task-specific logs; verify the resulting files by independent readback.

Archive Admin supports a finite task vocabulary. Inspect its current implementation before choosing a task. It is not a general arbitrary-shell or arbitrary-path writer. Manual `workflow_dispatch` is fallback/debug, not the default.

### H(s)H

- Follow `AGENTS.md` and the current Common workflow controls before writing.
- The established owner-submission publisher is `.github/workflows/issue-publisher.yml` plus `tools/issue_publish.py`. It is triggered by an eligible owner-authored issue whose title begins `[HSH-PUBLISH-V1]`. The issue body carries the exact schema, submission ID, content, and SHA-256. The publisher validates, writes only under `WORKSPACES/COMMON/PUBLISHED_SUBMISSIONS/`, reads the file back, and comments with the result.
- That publisher is a fixed-scope artifact publisher, not a general-purpose editor for arbitrary repository paths.
- For other repository changes, first identify the applicable approved house route and its safety contract. Direct GitHub Contents API create/update calls are fallback, not the default. Use the current blob SHA for updates and independently read back the result.

### GitHub Actions and API authentication

- Existing workflows commonly use the repository-scoped Actions token, exposed as `github.token` / `GITHUB_TOKEN`, with explicit workflow permissions. Example: the H(s)H issue publisher passes `${{ github.token }}` as `GITHUB_TOKEN` and requests `contents: write` and `issues: write`.
- The publisher authenticates REST requests with `Authorization: Bearer $GITHUB_TOKEN`. The workflow supplies the token; do not create a new credential merely because an API operation is needed.
- A token is authentication/authorization, not a cryptographic commit signature. Do not infer a signing-key requirement from an API 401/403/409, a connector conflict, or a commit's author identity.
- Never print, copy into reports, or request disclosure of token/secret values. Inspect workflow references, declared permissions, run results, and secret names only when needed. Do not assume a PAT, GitHub App credential, or repository secret exists unless its use is documented and verified.
- A push made with the Actions `GITHUB_TOKEN` generally does not trigger another push-triggered workflow; documented exceptions include `workflow_dispatch` and `repository_dispatch`. Trigger behavior depends on the route and event. Do not assume that one successful write automatically ran downstream automation.
- Existing workflow commits may set `github-actions[bot]` name/email. This is commit attribution, not proof of cryptographic signing. Inspect the actual commit and repository rules if signature status matters; do not invent a new signing system.

## Publication verification standard

A successful API response, issue closure, workflow success label, or generated receipt alone is insufficient. Bind the evidence:

1. exact request/issue ID and target path;
2. workflow run ID, attempt, job, event, head SHA, and conclusion;
3. publisher log/comment and commit SHA;
4. independent readback of the canonical destination;
5. exact content comparison and SHA-256 agreement.

If a write returns 409, record the exact route and response. Re-fetch the target and current branch state before deciding what happened. A conflict does not, by itself, establish signature enforcement or a repository-wide write block. Do not retry blindly or switch infrastructure without identifying the cause.

## Mysearch / Mersearch boundary

- Mersearch's stable engine and four ordinary request lanes are existing infrastructure. Read `WORKSPACES/COMMON/MERSEARCH_WORKER_START_HERE.md` and inspect lane occupancy before submitting.
- Mysearch is a separate intended ingress, but the currently documented implementation remains a scaffold/repair candidate until an actual independent implementation is run and validated. PR #3214 is not independent: it checks out and executes Mersearch 1.0 as its search engine. Do not merge or describe it as independent Mysearch.
- Do not overwrite occupied Mersearch lanes, claim a run without a real Actions run ID and request-scoped output, or call generic GitHub code search a Mysearch/Mersearch execution.

## Safe entry rule

Recognize and reuse the existing route before building. Verify current state before acting. Preserve source files and shared state; use bounded writes, fresh blob SHAs, request IDs, concurrency controls, and independent readback. If a documented route cannot run in the present environment, name the specific unavailable step and use the documented fallback only where permitted.
