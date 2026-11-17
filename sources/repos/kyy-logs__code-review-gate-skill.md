---
repo: kyy-logs__code-review-gate-skill
url: https://github.com/kyy-logs/code-review-gate-skill
commit: a2da819bb48efc0803625bfda48c7850f4c80543
studied: 2026-11-16
files_read: [README.md, NEWS.md, skills/code-review-gate/SKILL.md, skills/code-review-gate/references/output-schema.md, skills/code-review-gate/references/probes/common.md, shared/scripts/sync-results.py, eval/regression-suite/2026-11-08/README.md, eval/regression-suite/2026-11-08/PROTOCOL.md, eval/regression-suite/2026-11-08/experiments/20261108-contract-severity/RESULT.json]
---
An agent skill (Claude Code / Codex) for static, evidence-backed code review: four narrow probes run in fresh contexts, each writes JSON, and a script derives the report and merge gate from those records.

## Items

### 1. technique: Review is split into four narrow probes run as separate fresh-context agents; each writes its own JSON, and scripts derive counts, blockers and the report's fact sections from the JSON rather than from model prose.
file: `README.md`
> The implementation context does not sign off on its own work. Four probes run in fresh contexts, each files its own evidence, and the gate is derived from those records.
>
> *This is separation of duties, not independent human adjudication; all probes still use the same model.*
file: `skills/code-review-gate/SKILL.md`
> **Aggregation**: after all agents finish, the main executor runs the synchronization command. The script reads `required` from the registry and computes counts at each level from the probe JSON; do not rewrite raw results or hand-fill counts.

### 2. technique: Review init pins a hash snapshot of the reviewed source; the gate recomputes it and refuses with stale-review if the source changed after review, so stale evidence cannot pass.
file: `skills/code-review-gate/SKILL.md`
> `gate-pass {slug} code-review` first re-computes `review-snapshot.json`. If the reviewed source changed, it returns
> `stale-review` (exit 3) without writing a gate event.
file: `shared/scripts/sync-results.py`
> class StaleReview(ValueError):
>     """The reviewed source no longer matches the recorded snapshot."""

### 3. instance: Severity is capped by evidence: a high finding must cite the actual signature and contract text; without a verified basis the maximum is medium (unmeasured).
file: `skills/code-review-gate/references/output-schema.md`
> To report `high` on the grounds of violating a method contract, `evidence` must include the full signature of the actual method, the file and line number of the corresponding interface declaration (or the method declaration if there is no interface), and a short excerpt of the contract text. Same-name overloads or similar interfaces cannot substitute.
> When there is confirmed to be no textual contract, you may cite specific code invariants or tests and their locations; not having read something cannot be treated as it not existing.
> When the basis has not been verified or listed, the maximum is `medium`, noting "contract not verified".

### 4. instance: Probe sub-agents return only a pointer (JSON path, scope, gaps) and must stop searching once the JSON is saved, keeping findings out of the orchestrator's prose (unmeasured).
file: `skills/code-review-gate/references/probes/common.md`
> State only the JSON path, the actual checked scope, and necessary limitations, including specific evidence gaps. The main executor incorporates them into the final report; do not repeat the findings in prose. The return message does not replace the JSON records.

### 5. instance: Skill regression protocol: freeze the skill tree hash per run, judge hits against target definitions not text similarity, require 2/3 hits on key cases, and forbid case-specific prompt additions (unmeasured).
file: `eval/regression-suite/2026-11-08/README.md`
> - 每次运行必须冻结自己的 skill tree hash；
> - 不把历史运行的输出当成当前版本结论；
> - 模型输出不按文字相似度断言，按目标检查判定；
> - 目标外 finding 单独记录，用来观察误报；
> - 关键案例发布前建议至少 2/3 命中；
file: `eval/regression-suite/2026-11-08/PROTOCOL.md`
> - 为单个案例追加提示词；

### 6. finding: Adding a generic rule that a proven wrong state from a public state-machine query is a contract-boundary error got the target high finding at high severity in 2/3 runs and the medium target in 3/3.
file: `eval/regression-suite/2026-11-08/experiments/20261108-contract-severity/RESULT.json`
>   "conclusion": "A high 2/3 and B medium 3/3; meets the suite 2/3 stability recommendation. Port the generic rule to both language packages and regression-test the other cases."
file: `skills/code-review-gate/references/output-schema.md`
> When a public state query or state-machine contract is proven to return a wrong state, the wrong state is itself a contract-boundary error; do not downgrade it to `medium` because there are no callers, no data corruption was observed, or the impact is limited to concurrency resources.
limits: one case (x04), 3 runs, one frozen skill tree; model not stated in the result; other suite cases not yet re-run.

### 7. finding: On an 11-case historical Java regression the review found 5/7 required targets, passed 4/4 clean/fixed controls without false blocking, and reported 33 raw findings with 0 confirmed false positives.
file: `README.md`
> - 11/11 cases completed; static review.
> - Original behavior targets: 5/5 hit; including two independently confirmed edge cases, 5/7 required targets were found.
> - Clean and fixed controls: 4/4 passed without false blocking.
> - Two confirmed edge-case misses remain: legal input formatting in a parser, and a JSON representation round-trip in command rendering.
> - 33 raw findings: 8 high, 20 medium, 5 low; 0 confirmed false positives, with unverified items still open.
> - The full merge gate was not run.
limits: baseline commit `494a39bb` predates the four-probe split; harness and raw reports not published; "a regression result, not a claim of general recall"; a separate 9-case run (4/6 targets) must not be combined; no controlled comparison against a single-agent review; concurrency-defect detection not validated.
