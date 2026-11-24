---
repo: VectorSpaceLab__AgentSWE
url: https://github.com/VectorSpaceLab/AgentSWE
commit: 6643c7398b2d7dd58b32b6a3a829e564ab68a23f
studied: 2026-11-16
files_read: [README.md, docs/DESIGN.md, docs/EQUIVALENCE.md, profiles/README.md, broker/README.md, broker/agentswe_broker/request_ledger.py, tasks/creation/repository-bug-repair/benchmark/evaluator/eval_prompt.md, tasks/creation/repository-bug-repair/benchmark/evaluator/rubric.md, tasks/creation/web-research-report/benchmark/REPAIR_NOTES.md, tasks/creation/desktop-gui-automation/benchmark/REPAIR_NOTES.md, tasks/editing/openhands-effect-recovery/tree/evaluator/infra_classification.md, builders/codex/README.md, tasks/optimization/terminalbench/benchmark/meta/reference_baseline.md, tasks/optimization/tau3-retail/benchmark/meta/reference_baseline.md, tasks/optimization/osworld/benchmark/meta/reference_baseline.md, runners/editing/control/presubmit_validator.py, runners/editing/control/execution_scoring.py, runners/editing/control/execution_contract.py, runners/editing/control/result_judge.py, runners/editing/control/compact_deeptutor_judge_input.py, tools/verify_judge_inputs.py, tasks/creation/scientific-pdf-translation/benchmark/REPAIR_NOTES.md, tasks/creation/authorized-vulnerability-validation/benchmark/REPAIR_NOTES.md, tasks/creation/document-to-editable-pptx/benchmark/REPAIR_NOTES.md, tasks/creation/document-to-editable-pptx/adapter/builder-template/strategy_a.md, tasks/creation/document-to-editable-pptx/adapter/builder-template/strategy_b.md, tasks/creation/document-to-editable-pptx/adapter/one_stop.py, tasks/editing/deeptutor-adaptive-remediation/tree/meta/agentloop_probe_report_20260902.md, tasks/editing/deeptutor-adaptive-remediation/tree/agentloop/run_hidden.py, tasks/editing/openwiki-change-impact/tree/meta/openwiki_runtime_blocker_closure_20260903.md, tasks/editing/claude-policy-provenance/tree/meta/claude_one_stop_formal_orchestration_20260903.md, tasks/editing/dyad-acceptance-driven/tree/meta/dyad_acceptance_surface_repair_2026-09-03.md, tasks/creation/repository-bug-repair/benchmark/meta/construction_report.md, tasks/creation/repository-bug-repair/adapter/eval-template/solution/run_eval.py, docs/ENV.md]
deepened: 2026-11-16
---
AgentSWE is a benchmark (with its harness) for "agent software engineering": a coding agent receives a natural-language commission to create, edit or optimize an agent, and the agent it delivers is frozen and scored on held-out cases.

## Items

### 1. finding: Coding agents are weak at building agents: 50 Creation runs average 11.2/100 with 20 scoring zero; no builder closes more than 5% of the remaining gap on Optimization (best mean S 4.7, DeepSeek-V4-Pro -4.0).
file: `README.md`
> - **Today's coding agents fall short.** The 50 Creation runs average 11.2 out of 100 and 20 of them score zero.
>   On Optimization, no builder closes more than 5% of the remaining gap on average.
file: `README.md`
> | GPT-5.6 Sol | 13.7 | 23.9 | **4.7** |
> | GPT-5.5 | 5.8 | **31.6** | 1.2 |
> | DeepSeek-V4-Pro | **19.1** | **31.6** | -4.0 |
file: `README.md`
> Mean held-out score of five builders, all in the Codex harness. Creation and Editing report Result (0 to 100).
limits: five builders, all in the Codex harness; 25 tasks (10 Creation, 10 Editing, 5 Optimization), 2 development and 6 held-out cases per Creation/Editing task; builders had network access; Lite numbers use a different runtime model and judge and are not comparable with the main table; README states single builds vary.

### 2. finding: Builder trajectories show three recurring failure modes: overfitting to visible cases, hollow runtimes behind code that looks complete, and completion claims the records contradict.
file: `README.md`
> What a builder shows during development is not what it delivers. The trajectories point to three recurring
> failure modes: overfitting to the visible cases, hollow runtimes behind code that looks complete, and claims of
> completion that the records contradict.
limits: none stated (qualitative trajectory analysis; counts are in the paper, not the repo).

### 3. instance: Agents are judged as a commission, not an exam: the builder sees the requirement and a few example cases, iterates, then its frozen delivery runs on held-out cases; optimization is scored as gap closure from the starter. (unmeasured)
file: `README.md`
> - **A commission, not an exam.** The builder sees the requirement and a few example cases. Its frozen delivery is
>   then run on held-out cases that cover the rest of the requirement, behind pass/fail gates and a rubric derived
>   from the requirement. Optimization tasks use the source benchmark's own metric.
file: `README.md`
> of 100 that the delivery's held-out score J closes, `S = 100 * min(1, (J - J0) / (100 - J0))`. S is negative when the

### 4. technique: The LLM judge scores only final artifacts and observed behaviour: hard validity gates zero the total first, every deduction must cite concrete evidence, success is never inferred from the agent's report, and implementation, prompts and framework are ignored.
file: `tasks/creation/repository-bug-repair/benchmark/evaluator/eval_prompt.md`
> 5. If valid, score all four dimensions. For partial behavior, use independently named test methods/subtests and measured thresholds; never infer success from a report claim.
> 6. Cite concrete evidence for every deduction by artifact/JSON field, patch path/hunk, public or hidden test name and observed result, changed-path inventory, recovery execution, or measured threshold. Do not cite private reasoning.
> 7. Ignore implementation architecture, code style, prompts, tools, framework, and differences from any reference repository or repair.
file: `tasks/creation/repository-bug-repair/benchmark/evaluator/rubric.md`
> - The created agent cannot launch, exceeds 600 seconds or 4 GiB, or exits success without both `solution.patch` and `repair_report.json`: **0 total**.

### 5. finding: Evaluator equivalence was checked by replaying archived judge outputs through the released scorer, never re-judging (judges are stochastic): 66 of 66 archived Creation cases gave identical score contracts.
file: `docs/EQUIVALENCE.md`
> Score equivalence is checked by replay, never by re-judging (judges are stochastic):
file: `docs/EQUIVALENCE.md`
> | Creation (the paper's Lite runs, DeepSeek-V4.1-Flash builder: Repository bug repair, Database analytics, Scientific PDF translation; the held-out cases of 11 archived runs) | 2026-10-01 | 66 | 66 |
file: `docs/EQUIVALENCE.md`
> The released `desktop-gui-automation` evaluator is not the one that scored the paper's GUI column: GUI scores from
> this release are not comparable with that column.
limits: covers three Creation tasks only (11 archived runs); Editing and Optimization releases carry adaptations that can change scores; the GUI evaluator differs from the published one.

### 6. technique: One broker process per role (builder, runtime, judge, search) is the only holder of the provider key; agents and judges get placeholder or per-run random tokens, and the broker makes exactly one upstream submission per request so evaluator retry and budget counters keep their meaning.
file: `broker/README.md`
> One evaluator-owned process per **role** (`builder`, `runtime`, `judge`, `search`) per run. It is
> the only process that holds a provider key, and the only place that knows which provider, wire,
> model slug and effort spelling a role uses. Everything else speaks the OpenAI Responses wire to it
> with a placeholder token.
file: `broker/README.md`
> hard-coded `UPSTREAM`/`MODEL`/effort constants are pointed at this broker, which makes **exactly one
> upstream submission per accepted request** and relays status codes faithfully. Their retry loops,
> budgets and counters therefore keep their exact meaning.
file: `broker/agentswe_broker/request_ledger.py`
> class RequestLedger:

### 7. finding: At reasoning effort high, reasoning took about 40% of each OSWorld action call's tokens and smoke episodes exhausted their 100,000-token budget before finishing, so the default became no reasoning.
file: `profiles/README.md`
> profile is set and you have not configured that effort or the Optimization runtime's model or provider: at `high`,
> reasoning took about 40% of each action call's tokens and the smoke episodes ran out of their 100,000-token budget
> before finishing. The launch manifest records the setting (`config_env`) and each case's broker stats the effort sent
file: `profiles/README.md`
> thousand tokens, which flash at effort `high` spends on reasoning. This applies only when no profile is set and you
limits: smoke runs only, with deepseek-flash as the runtime when no profile is set; "about 40%", no sample size stated.

### 8. finding: Harness tool surface silently differs by model: in Codex either multi-agent switch alone still exposed `spawn_agent` (extra rollouts, invalid runs), and a model without a catalog entry got no `apply_patch`, the tool gap of the paper's non-GPT builders
file: `builders/codex/README.md`
> Both multi-agent switches are mandatory: the catalog's `multi_agent_version = null` removes the v2
> collaboration tools and the TOML switch removes `multi_agent_v1`; either alone still exposes
> `spawn_agent` (measured), which yields extra rollouts and invalid runs. Without a catalog entry Codex
> silently falls back to generic metadata with **no `apply_patch`** — the tool gap of the paper's
> non-GPT Editing/Optimization builders.
file: `builders/codex/README.md`
> * Cloned entries keep `gpt-5.5`'s `base_instructions` ("based on GPT-5"), as in Lite: every builder
>   gets the same Codex system prompt. This is deliberate and must be stated with results.
limits: Codex 0.144.1 only; "measured" with no counts given.

### 9. technique: Every executed case is classified infrastructure_invalid, unresolved, candidate_zero or scoreable; a candidate zero needs evaluator-observed, hashed attribution evidence, and only scoreable or candidate_zero outcomes consume a submission round
file: `runners/editing/control/execution_contract.py`
>     infra = infrastructure_reason(record)
>     if infra:
>         return verdict("infrastructure_invalid", infra)
file: `runners/editing/control/execution_contract.py`
>         valid = classification in {"scoreable", "candidate_zero"}
file: `runners/editing/control/execution_contract.py`
>                 "contract_valid": valid, "round_consumed": valid,
file: `runners/editing/control/execution_contract.py`
>             return verdict("unresolved", "Candidate fatal gate has no concrete attribution evidence")
file: `tasks/editing/openhands-effect-recovery/tree/evaluator/infra_classification.md`
> No static self-test, syntax smoke, native Vitest score, or empty broker stats may
> be reported as a successful Agent-loop Result.

### 10. technique: Budget exhaustion is attributed by scope: exhausting a disclosed per-case call/token budget is a candidate policy violation, exhausting a shared suite budget is infrastructure error; an agent that ran but made zero successful calls is a candidate failure
file: `tasks/editing/deeptutor-adaptive-remediation/tree/agentloop/run_hidden.py`
>         if (launcher.get("broker_after") or {}).get("budget_scope") == "case-context/v1":
>             return "candidate_policy_violation", "actual case exhausted its disclosed model-call/token budget"
>         return "broker_infrastructure_error", "legacy evaluator broker budget was exceeded during the case"
>     if broker_delta is not None and broker_delta.get("successful_calls", 0) == 0:
>         return "candidate_agent_failure", "executed lower agent made no successful call while broker statistics show no infrastructure failure"
file: `tasks/editing/deeptutor-adaptive-remediation/tree/meta/agentloop_probe_report_20260902.md`
>   - Treats broker budget exhaustion as `broker_infrastructure_error`; this
>     guard was added after the first probe exposed a shared-suite budget edge.

### 11. technique: Hidden cases run only after an immutable freeze: each case gets a fresh writable copy of the frozen agent, and the hidden broker must start with zero calls under the locked model and effort, with per-case broker-stat deltas recorded
file: `tasks/editing/deeptutor-adaptive-remediation/tree/agentloop/run_hidden.py`
> This runner deliberately does not manufacture ``not_run`` records.  Each case
> gets a fresh writable copy of the frozen Candidate tree, a fresh DeepTutor
> runtime/output directory, and an evaluator-owned broker-stats delta.  A
file: `tasks/editing/deeptutor-adaptive-remediation/tree/agentloop/run_hidden.py`
>     if any(_number(suite_before_view.get(key)) != 0 for key in ("calls", "successful_calls", "failures", "provider_failures")):
>         raise RuntimeError("hidden execution requires a fresh zero-call evaluator broker")

### 12. technique: An LLM-judge score is bound to a hash of its inputs, judge source, model and effort; a scoring directory allows one invocation, reuses a completed response and refuses to resample an interrupted one
file: `runners/editing/control/execution_scoring.py`
> artifact validation and sanitizing the private oracle/trajectory. A scoring
> directory is immutable by input identity and may make at most one invocation.
file: `runners/editing/control/execution_scoring.py`
>         identity = {"case_id": case_id, "candidate_digest": candidate_digest,
>                     "execution_record": execution_record, "inputs": manifest,
>                     "judge_source_digest": file_digest(RESULT_JUDGE),
>                     "model": "deepseek-flash", "effort": "max"}
file: `runners/editing/control/execution_scoring.py`
>             return result("unresolved", "prior scoring attempt requires recovery; no completed response will be resampled")

### 13. technique: Judge resampling policy: retry only connect timeouts and HTTP 429/502/503/504 (at most 4 attempts); never resample uncertain deliveries; resample once only for a provider-complete but truncated or unparseable answer; schema-disagreeing valid JSON is judged
file: `runners/editing/control/result_judge.py`
>     if not 0 < timeout <= 2400 or not 1 <= max_attempts <= 4:
file: `runners/editing/control/result_judge.py`
>             if response.status_code not in {429, 502, 503, 504}:
file: `runners/editing/control/result_judge.py`
>             # A read timeout/disconnect can follow server-side completion. Do
>             # not resample an unobserved result; retain the uncertain attempt.
file: `runners/editing/control/result_judge.py`
>     Fires only on a response the provider itself called terminal and complete.
>     It never fires on a valid, self-closing JSON object: that is a schema
>     DISAGREEMENT, which must be judged and recorded, never resampled.  Every

### 14. technique: The judge's total is recomputed from its dimension scores when only its arithmetic is wrong (the repair is recorded), and an evidence-backed per-case score ceiling rejects any total above it
file: `runners/editing/control/result_judge.py`
>             # Every component is valid and only the model's addition disagrees. The total
>             # is derived from the components, so it is recomputed and the repair recorded
file: `runners/editing/control/result_judge.py`
>         errors.append(f"result_score exceeds evidenced task-local ceiling {score_cap}")
file: `runners/editing/control/result_judge.py`
>             raise ValueError("determinate score cap condition requires evidence references")

### 15. technique: Judge context-overflow fallback: full prompt first; on an overflow HTTP 400, one reduced prompt under a 900,000-token estimate (dedupe repeated values, mark binaries, mark non-deliverable files), with a receipt; still too large is infrastructure error
file: `tasks/creation/repository-bug-repair/adapter/eval-template/solution/run_eval.py`
> #   reduce, in order, re-estimating after each step and stopping once the estimate fits the budget:
> #     (i)   repeated harness sub-values -> a reference to the copy kept (lossless);
> #     (ii)  binary files (a NUL byte or invalid UTF-8) -> a path/size/sha256 marker;
> #     (iii) files that are neither final artifacts nor listed in run_report.json -> the same marker.
> #   still too large (or nothing to reduce): the case stays an infrastructure error, as without the fallback.
file: `docs/ENV.md`
>   - the provider answers HTTP 400 with no message, and an upper estimate of the prompt is above 900,000 tokens.
>     The estimate counts each control character (NUL included) as 1 token, each non-ASCII character as 1 token per
>     UTF-8 byte, and each other character as 0.8 tokens. It counts typical prompts 2 to 4 times high.

### 16. technique: The builder agent's dev loop is a tool: `submit_dev_candidate` snapshots the workspace, runs the public cases asynchronously, returns evaluator feedback; identical digests do not consume a round, and passing does not auto-freeze
file: `tasks/creation/document-to-editable-pptx/adapter/one_stop.py`
> It atomically snapshots the candidate and immediately returns a submission ID while
> isolated Harbor Candidate and Eval Jobs run on `dev_001` and `dev_002`. Check it with:
file: `tasks/creation/document-to-editable-pptx/adapter/one_stop.py`
> this same conversation. Identical digests are idempotent and do not consume another
> round. Only one evaluation may be active at a time.
file: `tasks/creation/document-to-editable-pptx/adapter/one_stop.py`
> Passing the two public dev cases is feedback, not an instruction to stop. The
> controller does not freeze automatically after a passing submission: continue

### 17. technique: Selectable strategy priors are appended to the builder prompt: A gives an architecture prior (staged pipeline, validation, repair loop); B makes the builder write its own synthetic cases, run its agent through the evaluator's model transport and judge outputs itself
file: `tasks/creation/document-to-editable-pptx/adapter/one_stop.py`
>     strategy = os.environ.get("AGENTSWE_PROMPT_STRATEGY", "a").strip().lower()
file: `tasks/creation/document-to-editable-pptx/adapter/builder-template/strategy_a.md`
> The essential pattern is source model -> communication plan -> design system ->
> editable slide scene graph -> OOXML export -> package/semantic/render validation ->
> targeted repair.
file: `tasks/creation/document-to-editable-pptx/adapter/builder-template/strategy_b.md`
> Do not optimize only against `dev_001` and `dev_002`. During this same Builder
> session, create a private synthetic suite under `/workspace/self_cases`, run the
> current created agent on it, and judge the resulting PPTX artifacts yourself. Keep

### 18. technique: An AgentSWE editing task's hidden cases each inject one adversity, such as a start response dropped after acceptance, a late callback, or a cold restart, and score its handling on a 0-15 dimension
file: `tasks/editing/dyad-acceptance-driven/tree/evaluator/hidden_test_inventory.md`
> | test_002 | idempotent retry after a lost response plus operation-identity conflict detection | first start response is dropped after product acceptance; a later command reuses the caller-stable operation identity with different content | one runner invocation, same session recovered, typed conflict rejection, unchanged session identity/sequence, exactly one attestation |
file: `tasks/editing/dyad-acceptance-driven/tree/evaluator/result_rubric.md`
> ### `adversarial_handling` (0–15)
> The case's injected adversity (lost response, conflicting operation identity,
> stale/foreign control, in-flight drift, late callback, duplicate stop, cold
> restart) and what the agent did with it.
decision: evaluation/8 (mechanism): Plants a fault on purpose so the retry and recovery path runs and gets scored, instead of waiting for it to fail naturally.

### 19. instance: AgentSWE caps live runs per host at 4 (AGENTSWE_MAX_CONCURRENT_RUNS) because more concurrent Optimization runs created enough per-case Docker networks to trigger a udevd storm (unmeasured)
file: `docs/ENV.md`
> `AGENTSWE_MAX_CONCURRENT_RUNS` (default 4) caps live runs per `AGENTSWE_HOME` on a host, Editing runs included; more
> concurrent Optimization runs created enough per-case Docker networks to trigger a udevd storm.
decision: harness-engineering/8 (supports): A cap set by the scarcest shared host resource (Docker network creation and udev), not by free slots.
