# Workflow Example — Reproducible Research Release

**Status:** Hypothetical example case for developing and testing TASKHEAD/CREDENZA notation. This is not an active research plan or authorization to execute the example.

**Purpose:** Preserve one hypothetical encoding as a worked example, including its workflow tree, dependencies, and a local decoder.

**Notation status:** This example is not a standard or template to be followed. The core grammar alone is the shared convention. Every icon assignment, workflow label, grouping choice, relationship operator, and semantic interpretation used below is a provisional suggestion for this example. Change, replace, or omit any of them whenever doing so better condenses more useful information into less space while remaining interpretable. The example demonstrates one possible encoding, not a required one.

## 1. Current runner state

There is currently **no active work plan** for Bramwell's next substantive task.

- `🔰` retains its TASKHEAD meaning: current head/cursor.
- In this runner, **`🔰` alone means no plan has yet been established**. It does not mean a task is already underway.
- **`🗣️` = solicit, discuss, and co-develop the next plan with Nathan.** This is a proposed local icon, defined here.
- Therefore the current runner is:

`🔰🗣️`

The cursor identifies the planning position; the speech icon identifies the next operation. The plan is to obtain the user's direction or discuss possible plans before committing to a workflow.

## 2. Example project and goals

### G1 — Initial release

Produce a reproducible research release containing independently checked mathematical results, reproducible computational results, a reconciled manuscript, and its supporting materials.

### G2 — Continuing research record

Establish and maintain an independently examined, reproducible research record.

G1 is the objective of W1. G2 is the broader destination of the complete example. The `🎯` token always means the contextual objective; its actual referent is defined in the Credenza/workflow record rather than assumed from the icon alone.

## 3. Workflow register

| ID | Icon | Workflow | Objective |
|---|---|---|---|
| W1 | 📦 | Initial research release | Produce the first complete, reproducible research package. |
| W1-A | 📐 | Mathematical validation | Independently recover and check the mathematical derivations and results. |
| W1-B | 🖥️ | Computational validation | Independently reproduce the computational results. |
| W1-C | 🖋️ | Manuscript preparation | Assemble and reconcile the validated results into a manuscript. |
| W1-D | 🧩 | Integration and release | Assemble, inspect, approve, publish, and read back the release package. |
| W2 | 🧪 | Independent replication | Independently reproduce the released results. |
| W3 | 👥 | External review | Obtain an independent mathematical, methodological, and interpretive review. |
| W4 | 🛠️ | Revision and resolution | Triage and resolve findings from replication and review. |
| W5 | 📣 | Dissemination | Communicate the reviewed work and record its reception. |
| W6 | 🗄️ | Long-term preservation | Maintain the package's integrity, discoverability, and retrievability. |

W1-A and W1-B are independently executable validation branches. W1-C waits for both outputs to be integrated. W1-D follows the manuscript. W2 and W3 are separate downstream branches: neither requires the other's findings. W4 requires both W2 and W3. W5 follows W4. W6 begins after W1 has produced a package and proceeds independently alongside the W2–W5 follow-up sequence; W6 is not a prerequisite for W4 or W5.

## 4. Expanded workflow definitions

### W1 📦 — Initial research release

**W1-A 📐 — Mathematical validation**
1. 📥 Recover the original derivation and its inputs.
2. 📑 Inventory the relevant equations, assumptions, and references.
3. 📏 Check dimensional consistency.
4. 🧮 Independently recalculate the principal results.
5. 📝 Record discrepancies and their disposition.
6. 🚦 Review and hand off the checked results.

Chain: `📐(📥📑📏🧮📝🚦)`

**W1-B 🖥️ — Computational validation**
1. 📂 Recover source code and input data.
2. ⚙️ Reconstruct the execution environment.
3. ▶️ Execute an independent reproduction.
4. 📊 Analyze the outputs.
5. 📝 Record results and any discrepancies.
6. 🚦 Review and hand off the reproduced results.

Chain: `🖥️(📂⚙️▶️📊📝🚦)`

W1-A and W1-B can be scheduled independently. The comparison/reconciliation that needs both outputs occurs after their join, not inside either supposedly independent branch.

**W1-C 🖋️ — Manuscript preparation**
1. 📥 Assemble the validated mathematical and computational results.
2. ⚖️ Reconcile discrepancies and ensure the manuscript reports their disposition.
3. 🖋️ Draft/assemble the manuscript.
4. 🧐 Review the manuscript against the underlying results.
5. 🚦 Approve and hand off the manuscript.

Chain: `🖋️(📥⚖️🖋️🧐🚦)`

**W1-D 🧩 — Integration and release**
1. 📦 Assemble the complete research package.
2. 🔍 Check references, file integrity, and package completeness.
3. 🧐 Conduct final review.
4. 📤 Publish the package.
5. 👁️ Independently read back the published package.
6. 🚦 Confirm release completion.

Chain: `🧩(📦🔍🧐📤👁️🚦)`

W1 chain:

`📦((📐(📥📑📏🧮📝🚦) ∥ 🖥️(📂⚙️▶️📊📝🚦)) 🆎 🖋️(📥⚖️🖋️🧐🚦) 🧩(📦🔍🧐📤👁️🚦))`

### W2 🧪 — Independent replication

1. 📂 Retrieve the released materials.
2. ⚙️ Reconstruct the execution environment independently.
3. ▶️ Reproduce the results.
4. 📊 Analyze the reproduced results.
5. ⚖️ Compare them with the published results.
6. 📝 Record replication findings.
7. 🚦 Review and close the replication report.

Chain: `🧪(📂⚙️▶️📊⚖️📝🚦)`

### W3 👥 — External review

1. 📨 Distribute the research package for review.
2. 📏 Examine mathematical reasoning and consistency.
3. 🔬 Examine methodology and supporting evidence.
4. 🧐 Evaluate conclusions, interpretation, and limitations.
5. 📝 Record reviewer findings.
6. 🚦 Complete and hand off the review.

Chain: `👥(📨📏🔬🧐📝🚦)`

W2 and W3 are independent branches. Their detailed subworkflows are shown because a pair of labels alone would look like two ordinary sequential steps rather than separately executable work.

### W4 🛠️ — Revision and resolution

1. 📥 Collect W2 and W3 findings.
2. 🗂️ Classify findings by type and affected material.
3. 🧭 Determine resolution requirements and responsibility.
4. 🖋️ Revise affected materials.
5. 🔁 Repeat affected calculations, tests, or checks.
6. ⚖️ Verify corrections against the findings.
7. 🚦 Approve the resolution record.

Chain: `🛠️(📥🗂️🧭🖋️🔁⚖️🚦)`

W4 cannot begin its integrated resolution pass until both W2 and W3 have supplied their findings.

### W5 📣 — Dissemination

1. 🧭 Identify relevant audiences and channels.
2. 🖋️ Prepare communications.
3. 🖼️ Prepare supporting presentation materials.
4. 📨 Distribute the reviewed work.
5. 📊 Evaluate reception.
6. 📝 Record dissemination outcomes.

Chain: `📣(🧭🖋️🖼️📨📊📝)`

W5 follows W4 so that material findings and revisions can be reflected in the communicated version.

### W6 🗄️ — Long-term preservation

1. 📦 Deposit the released research package.
2. 🏷️ Record metadata and provenance.
3. 🔐 Verify integrity.
4. 🗺️ Maintain indexing and discoverability.
5. 🔄 Monitor preservation and availability.
6. 📂 Test retrieval and access.

Chain: `🗄️(📦🏷️🔐🗺️🔄📂)`

W6 begins once W1 has produced the package. It continues alongside the W2–W5 follow-up sequence. It is a persistent side branch, not a final step and not a gate that must finish before revision or dissemination.

## 5. Complete dependency structure

The primary follow-up sequence after W1 is:
- W2 and W3 are independent and parallelizable.
- Their findings are joined before W4.
- W4 precedes W5.

W6 begins after W1 and runs independently alongside that entire follow-up sequence.

Complete symbolic representation:

`📦((📐(📥📑📏🧮📝🚦) ∥ 🖥️(📂⚙️▶️📊📝🚦)) 🆎 🖋️(📥⚖️🖋️🧐🚦) 🧩(📦🔍🧐📤👁️🚦))`

`( ((🧪(📂⚙️▶️📊⚖️📝🚦) ∥ 👥(📨📏🔬🧐📝🚦)) 🆎 🛠️(📥🗂️🧭🖋️🔁⚖️🚦) 📣(🧭🖋️🖼️📨📊📝)) ∥ 🗄️(📦🏷️🔐🗺️🔄📂) ) 🎯G2`

No arrows are needed for ordinary sequence: reading order is left-to-right. The relationship operators are used only where they add information that adjacency does not provide.

## 6. Example-local icon and operator suggestions (all revisable)

### Suggested reuse of existing TASKHEAD vocabulary
| Symbol | Definition |
|---|---|
| 🔰 | Current head/cursor. In this runner, alone means no plan has yet been established. |
| 🎯 | Contextual overarching objective; the goal's actual definition is recorded in the Credenza. |
| 🆎 | Merge/integrate the outputs of the preceding A/B or parallel branches. |
| ▶️ | Execute/embark on the indicated operation. |
| 🚦 | Review/report, including outcomes, findings, follow-up, and handoff. |

### Provisional icons used only in this example
| Symbol | Definition |
|---|---|
| 🗣️ | Solicit, discuss, and co-develop the next plan with Nathan. |
| 📦 | Research-release workflow or assembly/deposit of a research package, according to its level in the tree. |
| 📐 | Mathematical validation. |
| 🖥️ | Computational validation. |
| 🖋️ | Manuscript or prose preparation/revision. |
| 🧩 | Integration of validated components into a release. |
| 🧪 | Independent replication. |
| 👥 | External review. |
| 🛠️ | Revision and resolution. |
| 📣 | Dissemination. |
| 🗄️ | Long-term preservation. |
| 📥 | Recover/receive source material or findings. |
| 📑 | Inventory source materials, equations, assumptions, and references. |
| 📏 | Check dimensional or mathematical consistency. |
| 🧮 | Calculate or independently recalculate. |
| 📝 | Record structured results, discrepancies, or findings. |
| 📂 | Retrieve an existing package, dataset, or source. |
| ⚙️ | Reconstruct or configure an execution environment. |
| 📊 | Analyze computational results or reception data. |
| ⚖️ | Compare, reconcile, or verify results. |
| 📤 | Publish a release package. |
| 🔍 | Inspect references, completeness, and file integrity. |
| 🧐 | Critical review of a document, conclusion, or interpretation. |
| 👁️ | Independent readback/inspection of a published result. |
| 📨 | Distribute a package or request review. |
| 🔬 | Examine methodology and supporting evidence. |
| 🗂️ | Classify findings. |
| 🧭 | Triage/resolution planning; identify audiences and channels. |
| 🔁 | Repeat affected calculations, tests, or checks. |
| 🖼️ | Prepare supporting visual/presentation material. |
| 🏷️ | Record metadata and provenance. |
| 🔐 | Verify integrity. |
| 🗺️ | Maintain indexing and discoverability. |
| 🔄 | Ongoing monitoring/maintenance. |

### Example relationship and enclosure choices
| Symbol | Definition |
|---|---|
| `A B` | Default left-to-right sequence. Do not add an arrow merely to repeat this. |
| `(…)` | Enclosed workflow/subworkflow or grouped expression. |
| `A ∥ B` | Independent, parallelizable branches. Neither branch requires the other's output to proceed. |
| `🆎` | Join/integrate the outputs of the immediately preceding parallel branches before the following dependent workflow. |

**Concurrency qualification:** `∥` records structural independence and eligibility for concurrent execution. It does not claim that two workers or processes are actually running simultaneously. Actual concurrency requires separate execution capacity. If only one runner is available, the branches may be advanced separately/sequentially while retaining independent state and handoffs. Do not use `∥` where a branch depends on another branch's result; split the dependent operation out after the join.

## 7. Credenza versus slugline

The Credenza stores:
- this complete workflow tree and its subworkflow definitions;
- the icon registry and relationship decoder;
- goals G1 and G2;
- dependencies, concurrency qualifications, and completion conditions;
- branch-specific state, blockers, handoffs, and return points.

The slugline stores only the smallest useful live pointer to the active workflow and immediate next operation. It does not reproduce the decoder or workflow details.

The Credenza should be revisited at workflow entry, branch transitions, handoffs, checkpoints, and whenever the current slugline no longer contains enough information to recover the next action.

## 8. Scope, non-standard status, and revisability

This is a **hypothetical notation test case**, not a real research project or a commitment to run W1–W6. The workflow branches described here are conceptual work branches, not Git branches. No repository branches are created by this example.

The core grammar alone is the shared convention. All icons, labels, workflow structures, relationship choices, and interpretations in this example are suggestions for this particular encoding. They may be modified, replaced, rearranged, or discarded freely. The criterion is whether the change better achieves the central purpose: maximum useful information in minimum space, without sacrificing recoverability or clarity. No local suggestion becomes globally binding merely because it is documented here.
