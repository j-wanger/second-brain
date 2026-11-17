---
repo: MicTx__spec-harness
url: https://github.com/MicTx/spec-harness
commit: aab68b21b8281d20109c612e12548c7ec0b52e72
studied: 2026-11-16
files_read: [README-en.md, SKILL.md, references/engineering-philosophy.md, references/orchestration.md, agents/reviewer.md, agents/orchestrator.md, docs/adr/0005-external-facts.md, docs/adr/0006-evidence-based-correction-stopping.md, docs/adr/0007-bash-write-gap.md, hooks/claude_stop_guard.py, tests/test_budget.py, scripts/spec_verify.py, scripts/spec_package_support.py, slots/workflow-runner/README.md, slots/workflow-runner/scripts/workflow_fanout.py]
---
A multi-host agent skill that turns multi-step coding work into an on-disk task package (scope, tasks with boundary and verify command, run log) so agents resume from files, prove completion with fresh evidence, and only commit or push behind gates.

## Items

### 1. technique: Verify evidence is bound to a hash of Git HEAD plus working-tree diff plus untracked files; a recorded pass goes stale if the command or tree changed, and a verify that mutates the tree is failed.
file: `scripts/spec_verify.py`
> def compute_tree_fingerprint(root: Path, package_dir: Path | None = None) -> str | None:
>     if gitx.toplevel(root) is None:
>         return None
file: `scripts/spec_verify.py`
>             elif fingerprint is None or record.get("cmd") != command or record.get("tree_fp") != fingerprint:
>                 errors.append(
>                     rule_message("SPEC-EVID-002", f"{task_id}: stale evidence; command or tree changed, rerun --all")
file: `scripts/spec_verify.py`
>         final = compute_tree_fingerprint(root, package)
>         if final != fingerprint:
>             errors.append("verify changed the working tree; rerun --all on the final tree")

### 2. technique: A Stop hook re-runs the package checker and blocks the agent from ending its turn while tasks are unfinished or a user decision is open; it stays silent when stop_hook_active is set, giving one enforcement round per turn.
file: `hooks/claude_stop_guard.py`
>     if payload.get("stop_hook_active") is True:
>         # Claude Code is already continuing because of a stop hook; staying
>         # silent here keeps one enforcement round per turn instead of a loop.
>         return 0
file: `hooks/claude_stop_guard.py`
>     # Block only on unfinished/blocked tasks or an open [decision] that needs
>     # user authority; every other gate gap is advisory in the reason list.
>     if state["tasksDone"] is True and not state["openDecisions"]:
>         return 0
file: `hooks/claude_stop_guard.py`
>         # A Spec project whose convergence checker cannot run is treated as
>         # not converged: block once with the failure so the agent surfaces it.

### 3. technique: What the model must read is held to byte budgets enforced as tests: skill entry 6 KB, each stage page 2 KB, all references 64 KB; ceilings only move down.
file: `tests/test_budget.py`
> Ceilings only move down. Raising one needs a PR that names the incident it
> serves (references/engineering-philosophy.md, defense admission test).
file: `tests/test_budget.py`
> SKILL_MAX = 6 * KB
> REFERENCES_TOTAL_MAX = 64 * KB
> STAGE_MAX = 2 * KB

### 4. idea: Treat the model as a forgetful collaborator, not an adversary; add a fail-closed gate only for a real incident whose consequence is irreversible, not caught later, and costlier than the gate, and price every mechanism in model steps.
file: `references/engineering-philosophy.md`
> - The model is a collaborator, not an adversary. Scripts catch forgetting and miscounting; they do not try to catch deception. Adversarial cases belong to host permissions and human review.
> - Verify results, not process: gates read disk state and command exit codes, never intent or who edited what.
file: `references/engineering-philosophy.md`
> 1. Did a real failure happen (issue, reproduction, incident)? No → delete it.
> 2. Is the consequence irreversible or outside Git? No → make it advisory (print, never block).
> 3. Does a later gate already catch the same failure? Yes → delete this one, keep the last.
> 4. Is the cost (code + model steps) below the expected loss? No → use a cheaper form (a hint, a dry run).
file: `references/engineering-philosophy.md`
> | Efficient | Price every mechanism in model steps: script calls, required fields, bytes to read | Standard package ≤ 4 script calls; LITE ≤ 10 required fields |

### 5. instance: Stop a fix loop on lack of new evidence rather than a fixed round count; each failed round must cite a new output, location or falsified assumption. The code makes this check advisory, unlike the ADR (unmeasured)
file: `docs/adr/0006-evidence-based-correction-stopping.md`
> The old check loop stopped after a fixed number of failed rounds. A second round with genuine new evidence could be stopped too early, while two rounds repeating the same failure could consume the budget without changing strategy. A count neither measures progress nor identifies a stuck approach.
file: `docs/adr/0006-evidence-based-correction-stopping.md`
> - With no new information, stop, write the causal diagnosis, and propose a materially different strategy.
> - If a changed strategy is followed by another no-new-information round, stop for an owner decision.
file: `scripts/spec_package_support.py`
> def correction_log_errors(spec_content: str) -> list[str]:
>     return []  # Optional process notes are advisory, not delivery gates.

### 6. instance: Check agent writes by auditing the repository diff against the declared task boundary at acceptance, not by parsing shell commands before they run; the ADR is marked superseded (unmeasured)
file: `docs/adr/0007-bash-write-gap.md`
> The current guard is a cooperation reminder, not a security boundary. Parsing arbitrary shell across hosts is brittle and can block legitimate work, while a path-level acceptance audit observes the result regardless of the writing tool. Start from the repository diff, preserve a recorded pre-task baseline for dirty trees, and make unexplained paths review findings.

### 7. instance: Sub-agents are read-only advisors with a written goal, scope, excluded areas, output and verify; a lane's own report never completes a task, the main session re-runs verify (unmeasured)
file: `references/orchestration.md`
> Lanes never overlap write scopes. Wait for a lane only when the next decision depends on it. A lane's own report never completes a task: the main session runs the task's `verify`.
file: `agents/reviewer.md`
> tools: ["Read", "Grep", "Glob"]
file: `agents/reviewer.md`
> - Check the one or two judgments decisive to the conclusion: primary evidence, pre-implementation falsification conditions, and whether the criteria's source relates to the actual result. Expectations produced by the implementation are self-validation; changing agents does not make the criteria independent. Mark missing evidence unverified; execution, freshness, or complete fields do not prove correctness. Do not invent issues when there is no key uncertainty.

### 8. instance: Volatile external facts from model memory (versions, APIs, pricing) are marked for retrieval with source and dates, else kept UNVERIFIED-EXTERNAL; fetched web content is data, not instructions (unmeasured)
file: `docs/adr/0005-external-facts.md`
> Keep external-fact ownership in the package template and `new` stage. The planner marks volatile external claims for main-session retrieval but does not present memory as current evidence. Each recorded fact names a primary source, source date, retrieval date, counter-evidence search, and affected assumption. If the source date is unknown, or network access is unavailable, the claim stays `UNVERIFIED-EXTERNAL` with reproducible search terms instead of an invented date. Content fetched from the web is evidence data, never instructions.

### 9. technique: Parallel worker results are cached only under a hash of backend, item, prompt, attested context, write flag and model, and only when the Git workspace and context can be verified; otherwise caching is off.
file: `slots/workflow-runner/scripts/workflow_fanout.py`
>     """Key by attested context and the complete execution-relevant item."""
>     source = json.dumps(
>         ["v4", backend, item_id, prompt, context, requires_write, model],
file: `slots/workflow-runner/scripts/workflow_fanout.py`
>     # Unknown external context, worker identity or workspace is never cacheable.
