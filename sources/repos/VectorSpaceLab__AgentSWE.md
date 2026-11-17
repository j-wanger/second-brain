---
repo: VectorSpaceLab__AgentSWE
url: https://github.com/VectorSpaceLab/AgentSWE
commit: 6643c7398b2d7dd58b32b6a3a829e564ab68a23f
studied: 2026-11-16
files_read: [README.md, docs/DESIGN.md, docs/EQUIVALENCE.md, profiles/README.md, broker/README.md, broker/agentswe_broker/request_ledger.py, tasks/creation/repository-bug-repair/benchmark/evaluator/eval_prompt.md, tasks/creation/repository-bug-repair/benchmark/evaluator/rubric.md, tasks/creation/web-research-report/benchmark/REPAIR_NOTES.md, tasks/creation/desktop-gui-automation/benchmark/REPAIR_NOTES.md]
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
