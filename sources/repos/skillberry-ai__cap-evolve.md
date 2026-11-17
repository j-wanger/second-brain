---
repo: skillberry-ai__cap-evolve
url: https://github.com/skillberry-ai/cap-evolve
commit: 2e823be3d5ba2eb4e0495e60074115ac9b68cee1
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, docs/ARCHITECTURE.md, docs/HONEST_EVAL.md, docs/HOLDOUT_PROTOCOL.md, docs/MEASUREMENT_FINDINGS.md, docs/RESULTS.md, core/cap_evolve/gate.py, core/cap_evolve/splits.py, core/cap_evolve/harness.py, core/cap_evolve/tool_surface.py, plugins/cap-evolve/hooks/hooks.json, plugins/cap-evolve/hooks/deny_sealed_edits.py, docs/COMPARISON.md, docs/TAU2_SUMMARY.md, docs/AGENT_ORCHESTRATION.md, docs/OPTIMIZATION_EXAMPLES.md, docs/BLACKBOX.md, docs/specs/2026-06-24-multi-agent-support-design.md, plugins/cap-evolve/docs/SUBAGENT_PATTERNS.md, plugins/cap-evolve/agents/cap-evolve-diagnoser.md, plugins/cap-evolve/agents/cap-evolve-proposer.md, plugins/cap-evolve/hooks/goal_reminder.py, plugins/cap-evolve/hooks/require_green_check.py, plugins/cap-evolve/hooks/inject_router.py, skills/capabilities/tools/references/field-notes.md, skills/capabilities/tools/references/optimizer-playbook.md, skills/capabilities/tools/references/doc-contract.md, skills/capabilities/tools/references/pitfalls.md, skills/capabilities/skill-package/references/description-optimization.md, skills/capabilities/skill-package/references/anti-patterns.md, skills/capabilities/skill-package/scripts/trigger_eval.py, skills/capabilities/skill-package/scripts/token_report.py, skills/memory/wiki/SKILL.md, skills/algorithms/agent-optimize/SKILL.md, core/cap_evolve/memory.py, core/cap_evolve/racing.py, core/cap_evolve/subsample.py, core/cap_evolve/posterior.py, core/cap_evolve/footprint.py, core/cap_evolve/task_ownership.py, core/cap_evolve/hypotheses.py, core/cap_evolve/convergence.py, core/cap_evolve/trials.py, examples/skillsbench/run_full/JOURNAL.md, .review/postmerge-algos.md, ci/benchmarks/RESULTS.md]
---
An optimizer for what an agent reads (system prompts, tool code, MCP tool surfaces, skill packages): a coding agent reads failing eval trajectories, proposes an edit, and a val-only paired significance gate decides whether to keep it, with a sealed test split scored once. Its docs carry an unusually detailed record of measurement noise and failed optimization runs on tau2-bench airline.

## Items

### 1. technique: Candidate edits are accepted only on the val split and only when mean paired per-task delta exceeds k standard errors; gating on any other split raises an error.
file: `core/cap_evolve/gate.py`
> if split.lower() != "val":
>         raise TrainGateError(
>             f"Acceptance must be gated on VAL, got split={split!r}. Gating on "
>             "train overfits the optimizer to the data it edits against."
>         )
file: `docs/HONEST_EVAL.md`
> | `paired` | mean(per-task Δ) > `k`·SE(Δ) over the **same** val tasks | **the default** — every run takes it when per-task data exists; cross-task difficulty cancels, so it is strictly more powerful |

### 2. idea: When a search loop screens many candidates, a "delta > 0" acceptance rule banks noise; the bar must be the measurement's own standard error.
file: `docs/HONEST_EVAL.md`
> The bar is `Δ > k·SE` and not `Δ > 0` because
>    search is a noise amplifier: screen enough candidates and the best-looking one
>    is best by *luck*, so a `Δ > 0` rule banks noise and the val curve climbs while
>    nothing actually improved.

### 3. technique: The held-out test split is sealed in code: a second scoring raises TestSealError, so the headline number is produced exactly once at finalize.
file: `core/cap_evolve/splits.py`
> def mark_test_used(self) -> None:
>         if self.test_used:
>             raise TestSealError(
>                 "TEST split already scored once this run. The held-out test set "
>                 "is sealed — re-scoring it would invalidate the headline number. "

### 4. technique: A coverage guard makes the gate INDECISIVE (not a reject) when too few val tasks produced a valid score, so infrastructure failures are not read as the edit's effect.
file: `core/cap_evolve/gate.py`
> f"INDECISIVE: only {pct:.0f}% of val tasks produced a valid score "
>             f"(< {bar:.0f}% required). The evaluation measured the infrastructure, "
>             "not the edit — not counted as a rejection."

### 5. finding: At concurrency 300, 292 of 300 rollouts timed out with median six-message traces and val "measured" 0.0067 with no error raised; this motivated routing TIMEOUT to the infrastructure-error path.
file: `docs/RESULTS.md`
> **2. A starved evaluation reported a confident zero.** At `TAU2_MAX_CONCURRENCY=300` the proxy
> queues rather than serves: per-call latency went ~20 s → ~200 s and **292 of 300 rollouts ended
> `TerminationReason.TIMEOUT` with a median trace of six messages**, so val "measured" **0.0067**
> and nothing objected.
limits: single run on tau2 airline with `aws/gpt-oss-120b` via one litellm proxy.

### 6. technique: The optimizer cannot tamper with its own evaluation: a Claude Code PreToolUse hook blocks edits to splits.json, test rollouts and gold files, and protected eval files are content-hashed and re-verified before any rollout is paid for.
file: `plugins/cap-evolve/hooks/deny_sealed_edits.py`
> The held-out test split is the headline number; an optimizer that can edit the
> test rollouts, the test ids in ``splits.json``, or a ``*test*gold*`` answer key
> could silently inflate it. This hook is CORE-OWNED (not skill markdown), so a
> model that rewrites its own instructions still cannot get past it
file: `core/cap_evolve/harness.py`
> ``protected_patterns`` (None = off, today's behavior) seals the evaluation
>     surface: the protected files are content-hashed before the optimizer runs and
>     re-verified BEFORE any rollout is paid for.

### 7. technique: Each optimizer iteration gets only the current best's full trajectories plus per-task causal feedback (which tasks each prior edit broke and fixed, and the passing set to protect), not the seed and every rejected attempt.
file: `docs/ARCHITECTURE.md`
> - **Only the current best step's full trajectories** (`./trajectories/`) — the runner's
>   verbatim traces of the candidate it builds on, never the seed + every rejected attempt.
file: `docs/ARCHITECTURE.md`
> - **Per-task IMPACT of prior candidates** — which task ids each prior edit BROKE (were
>   passing) and FIXED, plus the **currently-passing set to protect** — causal feedback so a
>   known regression is never re-introduced.
file: `core/cap_evolve/harness.py`
> """Which val tasks a candidate BROKE and FIXED versus its parent, at gate time.

### 8. finding: Re-measuring a byte-identical candidate five times on the same tasks x 3 trials gave mean 0.669, SD 0.021, spread 5.6 points; the one accepted edit (+8.9 pp, 4.3 SD) was judged believable against that floor.
file: `docs/RESULTS.md`
> **Mean 0.669, SD 0.021, spread 5.6 points — from re-measurement alone.** In round 5 the control
> scored the highest val number of the entire run. Any single-round delta below ~5 pp on this
> benchmark is indistinguishable from noise
file: `docs/RESULTS.md`
> The accepted edit below is +8.9 pp — **4.3 SD** —
> which is why it is believable.
limits: tau2 airline official 30/20 split, `aws/gpt-oss-120b` as agent and user simulator, 3 trials per task, one run.

### 9. finding: Identical code at temperature 0 with identical seeds does not reproduce: per-task movement between identical arms fell from 0.250 at concurrency 25 to 0.100 at concurrency 8; the remaining spread matched binomial SE (observed/predicted ratio 1.27).
file: `docs/MEASUREMENT_FINDINGS.md`
> **Step one: the excess.** At concurrency 25, mean per-task movement between two identical arms was
> **0.250**. Dropping to concurrency 8 cut it to **0.100**, and arm-level movement from 0.1167 to
> 0.0333.
file: `docs/MEASUREMENT_FINDINGS.md`
> | observed difference between two identical arms | 0.0778 |
> | predicted binomial SE | 0.0615 |
> | ratio | **1.27** |
limits: 10 tasks at n=10 with p≈0.35 for the binomial check; physical cause unidentified (MoE batching nondeterminism, seed non-honoring, seed race and set-ordering each tested and disproved); `aws/gpt-oss-120b` at temperature 0.

### 10. finding: A candidate first reported as a +0.0867 win decayed to zero over four seed blocks against a byte-identical control (combined +0.0283 ± 0.0199, t = 1.42) and was withdrawn.
file: `docs/MEASUREMENT_FINDINGS.md`
> | 0–4 | 0.7333 | 0.6467 | +0.0867 |
> | 100–104 | 0.6867 | 0.6667 | +0.0200 |
> | 200–204 | 0.7133 | 0.7067 | +0.0067 |
> | 300–304 | 0.7067 | 0.7067 | 0.0000 |
> | combined | | | **+0.0283 ± 0.0199, t = 1.42** |
limits: one candidate, tau2 airline, `aws/gpt-oss-120b`.

### 11. finding: For judging an artifact, full val (30 tasks, n=10) gave paired-difference SE 0.0262 versus 0.0496 on the 12 hard tasks, so narrowing to hard tasks is the wrong fix for noise; mechanisms should instead be judged only on tasks where they fire.
file: `docs/MEASUREMENT_FINDINGS.md`
> | 12 hard tasks, n=10 | 120 | **0.0496** |
> | full val 30 tasks, n=10 | 300 | **0.0262** |
file: `docs/MEASUREMENT_FINDINGS.md`
> judge a
> *mechanism* only on the tasks where it fires, at high `n`, with a per-task test — a mechanism firing
> on two tasks is diluted to nothing in a thirty-task mean; judge an *artifact* on full val with both
> arms in one batch.
limits: none stated

### 12. finding: Verified per-task gains do not compose: a merge of ten independently verified branches measured −0.0617; in a 6-mechanism merge, argrepair (+0.220 alone at n=40) inverted while the preview tool survived.
file: `docs/MEASUREMENT_FINDINGS.md`
> Ten optimizer branches each independently verified a gain on its own task. Merged per-function with
> all branches retained cleanly, the combined artifact measured **−0.0617** against seed-matched arms —
file: `docs/MEASUREMENT_FINDINGS.md`
> | preview tool, task 10 | +0.516 (z +4.68) | **+0.80 / +0.40** — survives |
> | argrepair, task 20 | +0.220 (z +2.35) | **−0.14 / −0.40** — inverts |
file: `docs/MEASUREMENT_FINDINGS.md`
> Per-task attribution needs n≈40; per-task tables at n=10 are for generating hypotheses, never
> for concluding.
limits: tau2 airline only; at n=10 per task six of the moving tasks flipped sign between two blocks.

### 13. finding: A no-regression veto (reject any gain that drops a parent-passed task) rejected noise: a byte-identical seed copy reported 4 regressions, and the old rule would have vetoed the only accepted edit; at num_trials 1 a null edit gave paired delta −0.0833.
file: `docs/RESULTS.md`
> This run measured the mechanism directly: **`ctl_null`,
> a byte-identical copy of the seed, reported 4 regressions (tasks 10, 20, 4, 5)**.
file: `docs/RESULTS.md`
> **The old
> rule would have vetoed the only accepted edit this benchmark has produced in agent mode.**
file: `docs/RESULTS.md`
>   paired Δ̄=-0.0833 <= 0.2·SE=0.0167 (SE=0.0833, n=12)
limits: tau2 airline with `gpt-oss-120b`; the −0.0833 null edit was on 12 val tasks at `num_trials: 1`.

### 14. finding: Tool descriptions were silently truncated on delivery: 42% of docstring text never reached the model (94% for one tool) and `Returns:` sections were stripped entirely.
file: `docs/MEASUREMENT_FINDINGS.md`
> - **Tool descriptions are silently truncated on delivery.** 42% of docstring text never reached
>   the model (94% for one tool); a `Returns:` section is stripped entirely.
limits: tau2-bench airline tool surface only.

### 15. idea: For agents graded on end state, audit the fidelity of the tool surface offline (self-describing outputs, unambiguous arguments, delivered text equals authored text); defect incidence does not predict impact.
file: `docs/MEASUREMENT_FINDINGS.md`
> That suggests a concrete claim: for agents whose actions are graded on end state, the highest-yield
> audit is not of the model's reasoning but of the *fidelity of its tool surface* — whether every
> tool's output is self-describing, whether every argument's meaning is unambiguous, and whether the
> text the author wrote is the text the model receives.
file: `docs/MEASUREMENT_FINDINGS.md`
> **First, incidence does not predict impact.** The extra-keys defect fires on 99.7% of flight
> objects and is very likely worth nothing, because the extra keys are silently ignored.

### 16. finding: 95% of failures (162/170) were wrong database writes; failing episodes ran longer (median 24 vs 16 messages) with only 1 of 170 hitting the step cap; rollouts with a tool-guard refusal passed 0.767 vs 0.702.
file: `docs/MEASUREMENT_FINDINGS.md`
> - **95% of failures are wrong database writes** (162/170); 65% name a wrong argument value, 42% a
>   required write never made.
file: `docs/MEASUREMENT_FINDINGS.md`
> - **Failing episodes run longer** (median 24 messages vs 16) while only 1 of 170 failures hit the
>   step cap.
file: `docs/MEASUREMENT_FINDINGS.md`
> - **Tool guards are net positive**: rollouts with a guard refusal pass at 0.767 vs 0.702 without.
>   But a refusal that names no valid alternative can push the agent into an unauthorized
>   workaround
limits: tau2 airline, `aws/gpt-oss-120b` at temperature 0; guard comparison is observational, not an ablation.

### 17. finding: The simulated user ends episodes it planned to continue: ~25/600 (4.2%) rollouts are lost, capping the achievable score near 0.958; task 7 scored 0.00 in 40/40 rollouts.
file: `docs/MEASUREMENT_FINDINGS.md`
> **Consequence.** ~25/600 = 4.2% of rollouts are lost this way, capping the achievable score at
> about **0.958**.
file: `docs/MEASUREMENT_FINDINGS.md`
> Task 7 scores **0.00 in 40/40 rollouts**
limits: user simulator `aws/gpt-oss-120b`; tau2 airline only.

### 18. finding: Held-out results: tau2 airline sealed test 30.0 → 47.5 (+17.5 pp) on 20 tasks; SkillsBench skill-package sealed test 0.556 → 0.667 on 3 tasks.
file: `docs/RESULTS.md`
> | **sealed test** (20 tasks, scored once) | **30.0** | **47.5** | **+17.5 pp / +58.3% relative** |
file: `docs/RESULTS.md`
> > The held-out `run_full` artifact for this run is committed separately. Until it lands,
> > treat these figures as the reported held-out result
file: `docs/RESULTS.md`
> - **Tasks / trials:** **7** val tasks (`train == val`) · **3** trials; **3** sealed test tasks.
file: `docs/RESULTS.md`
> | Baseline seed skills — sealed test | **0.556** | — |
> | Optimized skills — sealed test (held-out) | **0.667** | **+0.111 / +20.0% relative** |
limits: tau2 artifact not yet committed; SkillsBench test is 3 tasks with `claude-sonnet-4-6` agent and `claude-opus-4-8` optimizer; HOLDOUT_PROTOCOL.md says tau2 tasks 30-49 are development-exposed.

### 19. finding: RH-SWE-bench (fit metric, no holdout): 0.580 → 0.765 on 119 tasks with skill-package + system-prompt edits; the repo itself flags this as unconfirmed and conflicting with its published chart.
file: `docs/RESULTS.md`
> | Best candidate (`cand_0002`), val | **0.765** (76.5%) | +0.185 / +31.9% relative |
file: `docs/RESULTS.md`
> Until someone with the run says which, **treat both pairs as unconfirmed.**
file: `docs/RESULTS.md`
> | Baseline (seed prompt + skill) | **0.580** (58.0%) | — |
file: `docs/RESULTS.md`
> - **Tasks:** 119 val tasks from SWE-bench Verified.
limits: fit metric (train == val == test == 119), no committed artifact, no trial count or cost; agent `claude-sonnet-4-6`, optimizer `claude-opus-4-6`.

### 20. idea: Calibrate the evaluation instrument before trusting any verdict: run two byte-identical arms at the intended load and treat their difference as the acceptance bar; quantify harness losses to know the ceiling.
file: `docs/MEASUREMENT_FINDINGS.md`
> 1. **Calibrate the instrument before trusting any verdict.** Two byte-identical arms, same seeds,
>    at the load you intend to gate at. That number is the bar. Cheap, and it invalidates most
>    small accepts.

### 21. finding: Four tau2 runs at n=1 on 12-task splits accepted zero candidates; one task was 8.3 points and the binomial SE about 0.13, so the gate's bar sat below the noise floor. Five of ten runs accepted nothing.
file: `docs/TAU2_SUMMARY.md`
> **They were measured at n=1 on 12-task splits**, where a single
> task is 8.3 points and the binomial SE on the mean is ≈0.13. Every one of those differences is
> inside noise.
file: `docs/TAU2_SUMMARY.md`
> That is also why runs 5–8 accepted zero candidates. It was read at the time as "the edits were bad."
> It was the gate being unable to resolve anything: the significance bar sat *below* the noise floor,
> so accept/reject was a coin flip in both directions.
file: `docs/TAU2_SUMMARY.md`
> Five of ten runs accepted nothing at all.
limits: tau2 airline, agent and user simulator `gpt-oss-120b` (run 5 used `haiku-4-5`); runs 5–8 at 1 to 5 trials on 26/12/12 splits.

### 22. finding: Certifying a +0.02 val effect on tau2 airline needs about n=178 per task (~5,300 rollouts and ~26 h per arm), the size tool-surface edits produce; a sign test over pre-registered predictions (9/10 positive) gave p = 0.0107 where no single z reached 2.
file: `docs/TAU2_SUMMARY.md`
> - **What the benchmark can certify.** A **+0.02** val effect needs about **n=178 per task**, i.e.
>   ~5,300 rollouts per arm, ~26 h per arm at the observed throughput. Tool-surface engineering
>   produces effects of roughly that size. **The instrument cannot certify what the method produces.**
file: `docs/TAU2_SUMMARY.md`
>    so and report sign tests over pre-registered predictions instead of point estimates — 9/10
>    positive gave **p = 0.0107** where no single z reached 2.
limits: tau2 airline, `gpt-oss-120b`, throughput as observed in their runs; power estimate is derived, not run.

### 23. finding: Constraining edits beat informing ones on a multi-turn tool benchmark: in-code preconditions raised val 0.5889 → 0.6778, while four edits that added information (richer docs, composite tools, argument derivation, policy rewrite) all landed at or below the parent (0.6444, 0.6556, 0.6666, 0.5777).
file: `skills/capabilities/tools/references/field-notes.md`
> Measured on a multi-turn tool-use benchmark with a mid-tier runner: one round accepted
> an edit that CONSTRAINED behaviour (in-code preconditions, val 0.5889 → 0.6778,
> +8.9pp) while **four separate edits that ADDED information all landed at or below the
> same parent**: richer docs + derived facts merged onto the winner **0.6444**, composite
> tools **0.6556**, argument derivation **0.6666** (identical to that round's null
> control), and a structural policy rewrite **0.5777** (also identical to the control).
file: `skills/capabilities/tools/references/field-notes.md`
> Multi-turn rollouts have a step budget and the whole conversation is re-read each turn,
> so verbose returns crowd out the signal they were meant to supply.
limits: one round of one run; the doc calls these "observations, not rules"; mid-tier runner, benchmark not named in this file.

### 24. finding: Adding an `Example:` header to a tool docstring broke tool registration in the harness's schema builder, and all 90 rollouts of that candidate died as INFRASTRUCTURE_ERROR; an import check does not prove registration.
file: `skills/capabilities/tools/references/field-notes.md`
> required `examples: list[str]`, so building the environment raised and **all 90
> rollouts of that candidate died as `INFRASTRUCTURE_ERROR`** — an entire evaluation
> spent on a parse error, not on the edit.
file: `skills/capabilities/tools/references/field-notes.md`
> **An import check is NOT a registration check** — the file imported fine; it was
> registration that failed. Prove the toolset still builds the way the runtime builds it
> before you spend rollouts.
limits: one candidate on one harness (`docstring_parser` plus that harness's `Tool` model).

### 25. idea: Optimizer-side code that parses tool returns to build feedback breaks when a candidate changes the return shape, producing phantom defects; audit the measurement before believing a defect, and make feedback parsing tolerant of new shapes.
file: `skills/capabilities/tools/references/field-notes.md`
> Optimizer-side code that parses tool returns to build feedback is written against the
> PRISTINE shape, and a candidate is entitled to change it.
file: `skills/capabilities/tools/references/field-notes.md`
> Two lessons, in order: **audit the measurement before you believe a defect**, and make
> return-parsing tolerant of shapes a candidate may legitimately introduce (extract ids
> from `str` *or* `dict` entries) rather than forbidding the enrichment. The signal
> degrades exactly when the candidate is most interesting.

### 26. instance: When the agent analyzes and confirms but never calls the write tool, prose does not fix it; move the action into a composite write tool and remove the raw primitives, since a wrapper left beside its primitive leaves the unsafe path open (unmeasured)
file: `skills/capabilities/tools/references/pitfalls.md`
> - **Fix:** move the whole action into a composite WRITE tool whose body performs
>   every step (examples §3e), then `remove` the raw write primitives so completing
>   the action is the only path.
file: `skills/capabilities/tools/references/pitfalls.md`
> A validation wrapper or composite achieves nothing if the raw primitive it wraps
> is still in the toolset — the model can call the primitive directly and reproduce
> the exact failure the wrapper was meant to prevent.

### 27. technique: A PostToolUse hook counts Bash calls in an agent-driven run and every 12th call injects the parsed stop-condition predicates plus measured spend, wallclock and regressed tasks as additionalContext, so constraint checks do not depend on the agent remembering.
file: `plugins/cap-evolve/hooks/goal_reminder.py`
> it counts Bash calls made while inside an agent-mode run dir and, every
> ``CAPEVOLVE_GOAL_CADENCE`` calls (default 12), re-surfaces the predicates +
> measured spend/wallclock/protected-tasks state as ``additionalContext`` — visible to
> the model on its next turn without it having to ask.
file: `plugins/cap-evolve/hooks/goal_reminder.py`
>     """Build the reminder text from MEASURED state — never from anything remembered."""

### 28. technique: A Stop/SubagentStop hook refuses to let the agent finish while the deterministic contract check is red or a regression marker exists, and in agent mode nudges it to keep looping until sealed; `stop_hook_active` makes it relent after one block.
file: `plugins/cap-evolve/hooks/require_green_check.py`
> ``cap-evolve check`` (the adapter contract holds: real splits, deterministic
> scorer, pure materialize, no stubs) AND no regression marker has been left by the
> gate. This CORE-OWNED hook blocks the agent from declaring completion until then:
file: `plugins/cap-evolve/hooks/require_green_check.py`
>     # Avoid infinite Stop loops: if we've already blocked once this chain, relent.
>     if payload.get("stop_hook_active"):
>         return 0

### 29. technique: Skill descriptions are selected by measured trigger rate: should/should-not queries (near-misses as negatives) split 60/40 by seed, each judged 3 times, keeping the candidate with the best held-out score, never the train score.
file: `skills/capabilities/skill-package/references/description-optimization.md`
> 2. The script splits 60/40 by seed and runs each query `--trials 3` times, so the
>    score is a rate rather than a coin flip.
file: `skills/capabilities/skill-package/references/description-optimization.md`
> 4. **Keep the candidate with the best `heldout_score`** — never the train score. Same
>    discipline as cap-evolve's val/test seal, for the same reason.
file: `skills/capabilities/skill-package/scripts/trigger_eval.py`
> seed, asks a judge the same question N times per query (a trigger decision is
> stochastic — one sample is noise), scores both halves, and prints JSON. Select
> the description by the HELD-OUT score, never the train score.

### 30. technique: A skill token report budgets only the recurring cost: the SKILL.md body (loaded on every trigger) is capped at 5000 tokens at 4 chars per token, while references and scripts are reported as zero context cost until read or run.
file: `skills/capabilities/skill-package/scripts/token_report.py`
> Level 2 (the SKILL.md body) is loaded on every trigger and stays in context for
> the whole session — a *recurring* token cost — so it has a budget (<=500 lines;
> ~5k tokens is this repo's own heuristic). Level 3 costs **zero** context until
> used: a reference until it is read, a script until it is run (and a script's
> source is never loaded at all — only its output).
file: `skills/capabilities/skill-package/scripts/token_report.py`
> CHARS_PER_TOKEN = 4
> MAX_BODY_TOKENS = 5000

### 31. finding: When the agent-driven mode bypassed the shared optimizer-context assembler, 4 of 4 candidates in two CI runs edited only the prompt file of a prompt-plus-tools capability, because guidance existed for prose and none for the tool code.
file: `docs/AGENT_ORCHESTRATION.md`
> two measured CI runs, 4 of 4 candidates edited only the prompt file of a `[system-prompt, tools]`
> capability, because the agent had guidance for prose and none at all for the tool code beside it.
file: `docs/AGENT_ORCHESTRATION.md`
> That class exists so "an algorithm cannot silently run on
> a thinner prompt than its siblings", and agent mode used to bypass it — which is not cosmetic.
limits: two CI runs, 4 candidates; model not stated here.

### 32. instance: A headless host for an agent-driven optimization loop bounds the whole loop by turns and USD, raises the Bash tool timeout so long evals are not killed, and seals the test itself if the agent ran out of turns, labelling it `seal: host` (unmeasured)
file: `docs/AGENT_ORCHESTRATION.md`
> - **A guaranteed seal.** An agent that exhausts its turns leaves no `final.json`, and there is
>   then no honest number and no way to tell "stopped early" from "crashed". If the agent did not
>   seal, the host does — through the same `measure.py` — and reports `seal: host` so it is never
>   mistaken for the agent's own judgement that it was finished.
file: `docs/AGENT_ORCHESTRATION.md`
>   `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` — the effective ceiling is the larger of
>   the two. Left at the default, every eval is killed mid-flight and a healthy run reads as a
>   broken runner.

### 33. technique: Diagnosis and proposal are split into two subagents: a read-only diagnoser on a cheaper model fanned out in parallel per failure cluster, and a writing proposer on a stronger model that makes one edit per iteration so the diff stays attributable.
file: `plugins/cap-evolve/agents/cap-evolve-diagnoser.md`
> tools: Read, Grep, Glob, Bash
> model: sonnet
file: `plugins/cap-evolve/agents/cap-evolve-proposer.md`
> tools: Read, Write, Edit, Grep, Glob, Bash
> model: opus
file: `plugins/cap-evolve/docs/SUBAGENT_PATTERNS.md`
> Diagnosis is read-only by construction, so it is **safe to run many at once** and
> cheap to fork. Proposal writes, so it runs **one at a time per candidate** and on a
> stronger model.
file: `plugins/cap-evolve/docs/SUBAGENT_PATTERNS.md`
> Proposal is **not** fanned out per candidate: one edit per iteration keeps the
> diff attributable and the lineage a tree.

### 34. finding: A subset screen that killed only on statistical significance never fired (0 kills across 7 candidates, 0/8 in an earlier run) and cost 51 more rollouts than it saved, because subset SEs of 0.11-0.17 exceeded real deltas of 0.02-0.09; it now kills only on a gross negative (mean delta <= -0.15) and may never accept.
file: `core/cap_evolve/subsample.py`
> ``mean(Δ) + k_se·SE < 0`` — i.e. it required the subset to be *statistically
> significant*. Measured on a real run: tier-1 subsets were 5-11 tasks, giving SEs of
> 0.11-0.17, while the round deltas that actually mattered were 0.02-0.09. A screen's own
> SE was ALWAYS larger than the effect it needed to resolve, so the significance bar
> could structurally never clear itself — 0 screen-kills across 7 candidates in that run
> (and 0/8 in an earlier one), while the screen's own rollouts cost 51 more than they
> saved.
file: `core/cap_evolve/subsample.py`
>     A subset screen may KILL a candidate. It may never ACCEPT one.
file: `core/cap_evolve/subsample.py`
> GROSS_KILL_DELTA = -0.15
limits: one run of 7 candidates plus one earlier run of 8; benchmark not named in this file.

### 35. finding: Restricting the paired test to tasks an edit's diff can reach (footprint) only applied to 2 of 7 real edits; an earlier, looser version narrowed one edit to 4 tasks at SE 0.0046 and accepted a docstring-only change on two flipped rollouts, so footprinting must abstain on broad edits.
file: `core/cap_evolve/footprint.py`
> Measured on run_finalrun6 (7 candidates, 30 val tasks): SE(paired Δ) ran 0.022-0.035
> while the real per-edit effects were 0.011-0.05, and the 7-way null-control replicate
> spread (0.567-0.603) was statistically indistinguishable from the 7-way across-candidate
> spread (0.570-0.607) — the measurement could not tell an edit from a re-measurement.
file: `core/cap_evolve/footprint.py`
> Be honest about what that shows: on THIS run, five of seven edits reach the split broadly
> enough that no restriction is available, and neither restricted verdict changes. The
> mechanism earns its keep on genuinely narrow edits, and its real value here is that it
> ABSTAINS instead of manufacturing confidence — an earlier revision of this module, which
> took the enclosing definition only when a hunk named nothing else and dropped ubiquitous
> symbols instead of abandoning, narrowed cand_7 to those 4 tasks at SE 0.0046 and ACCEPTED a
> docstring-only edit on two flipped rollouts.
limits: one run (run_finalrun6), 7 candidates, 30 val tasks; measured on existing rollouts.

### 36. technique: A rollout exception whose traceback passes through the candidate's own directory is attributed to the candidate and scored 0 rather than dropped as infrastructure error; dropping would hide about 0.056 of regression.
file: `core/cap_evolve/trials.py`
> # when the traceback passes through a file that lives under a LIVE candidate directory, the candidate's
> # own code raised it (an edited tool, a broken helper): that is a measured failure of the candidate, and
> # dropping it would hide a regression (a candidate that crashes on 10% of tasks the incumbent passes
> # hides ~0.056 of regression under ``drop``).

### 37. technique: Each candidate must declare which failure clusters it targets and cover at least 2 tasks or 0.06 headroom, because a single-task edit's ceiling is below run-to-run noise; a written justification can override only the size rule.
file: `core/cap_evolve/hypotheses.py`
> Forensics (issue #716): after the first big candidate, every edit aimed at ONE task, whose
> ceiling is 1/n_tasks of the mean — below the run-to-run sd, so unreadable. ``validate`` is the
> minimum-edit-size rule; records live append-only in ``$R/hypotheses.jsonl``:
file: `core/cap_evolve/hypotheses.py`
> MIN_TASKS = 2
> MIN_HEADROOM = 0.06

### 38. technique: Plateau detection escalates instead of halting (ok, warn, paradigm_shift, stop) with advice injected verbatim into the optimizer prompt, and counts a gain only when it clears a stderr-based noise bar, recomputed purely from the observation list.
file: `core/cap_evolve/convergence.py`
> module produces a graded signal — ``ok`` → ``warn`` → ``paradigm_shift`` → ``stop``
> — whose ``advice`` text is written to be injected verbatim into the optimizer
> prompt, keeping budget productive for several more iterations before the run dies.
file: `core/cap_evolve/convergence.py`
> so here "non-improving" is **variance-aware**: a gain counts only when it clears a
> noise bar built from the observations' own stderr (via ``stats.combined_stderr``),
> in addition to the relative ``improvement_threshold``.

### 39. technique: Candidate-vs-incumbent SE must include the incumbent's error shared across repeated passes over a task (a naive per-rollout SD understates SE by about 20% at n=147), and uses the larger of model-based and per-task-heterogeneity SE.
file: `core/cap_evolve/racing.py`
>     task_counts[t]`` = candidate rollouts on task ``t``. SE^2 = v * (1/n + sum_t j_t^2 / (m n^2)): the
>     incumbent's error is shared by every candidate rollout on the same task, so repeated passes over a
>     task do not average it away (a naive per-rollout SD understates SE by about 20% at n=147).
file: `core/cap_evolve/racing.py`
>     contains both, so the SE used is the larger of the two."""

### 40. technique: A sequential Bayesian accept rule gives parent-stable tasks a stronger prior as regression canaries and blocks accept until each has at least 3 candidate trials; accept iff P(D > 0.02) >= 0.95.
file: `core/cap_evolve/posterior.py`
> DMIN, P_ACC, P_REJ, P_REJ_LATE, MIN_USED = 0.02, 0.95, 0.10, 0.25, 40
> K_IMPACT, K_CANARY = 3.0, 6.0
> STABLE, CANARY_MIN, CANARY_DROP, CANARY_P = .85, 3, 0.3, 0.9  # parent-stable task: >= CANARY_MIN cand trials before any accept
file: `core/cap_evolve/posterior.py`
>     """Prior strength per task from the parent's rate: flaky/failing tasks are what an edit can
>     move (K_IMPACT), stable passes are regression canaries (K_CANARY).

### 41. technique: The optimizer journal is split by authorship: the optimizer appends only its intent, and the framework stamps an objective RESULT line (outcome, delta, exact tasks broke/fixed) under each entry, which later iterations read instead of self-reported success.
file: `examples/skillsbench/run_full/JOURNAL.md`
> You CANNOT know your own gate result while you write — the harness scores you AFTER you stop and stamps a **RESULT** line (outcome + Δ + the EXACT tasks you broke/fixed) right below your entry. So do NOT write 'what worked' as a guess.
file: `examples/skillsbench/run_full/JOURNAL.md`
> > **RESULT (framework, objective):** ACCEPTED (new champion) · val=0.714 Δ=+0.095 · fixed={invoice-fraud-detection, sales-pivot-analysis} · broke={—}.

### 42. finding: Reading traces found the agent stalling after loading skills ("Both skills are running. Waiting for them to return results"); a directive at the top of each skill body saying the skill does not run on its own was accepted at Δ=+0.095. The next candidate, with no changes, measured Δ=-0.095.
file: `examples/skillsbench/run_full/JOURNAL.md`
>   - REAL: sales-pivot-analysis t1 (`__cand_0003__t1`) stalled verbatim — "Both skills are running. Waiting for them to return results before building the report" — 0 bash calls, no output file → 0/10. This single stall is why sales-pivot is 0.67 not 1.0 (t0/t2 fully pass). The directive is injected at the exact moment the agent reads the skill and negates the "skill runs async / returns results" misconception, so it should convert the stall into a start → sales-pivot ~1.0 (~+0.047 val).
file: `examples/skillsbench/run_full/JOURNAL.md`
> > **RESULT (framework, objective):** ACCEPTED (new champion) · val=0.714 Δ=+0.095 · fixed={invoice-fraud-detection, sales-pivot-analysis} · broke={—}.
file: `examples/skillsbench/run_full/JOURNAL.md`
> - Changes I made: NONE. No file under docx/pptx/xlsx/pdf modified, added, or deleted. All prior
file: `examples/skillsbench/run_full/JOURNAL.md`
> > **RESULT (framework, objective):** REJECTED (champion unchanged) · val=0.619 Δ=-0.095 · fixed={—} · broke={invoice-fraud-detection}. — its WHOLE batch was reverted; re-introduce only the edits that did NOT break a task above, dropping/redesigning the ones that did.
limits: SkillsBench, 7 val tasks at 3 trials (per item 18's setup); the equal-and-opposite delta of a no-op candidate shows the +0.095 is within this run's noise.

### 43. instance: Cross-iteration optimizer memory as a weakness graph: one node per weakness with a frozen affected-task set, linked solution cards, and an append-only store of rejected attempts so later iterations do not retry them (unmeasured)
file: `skills/memory/wiki/SKILL.md`
> **Freeze rule**: `affected_tasks` may only grow in the weakness's discovery iteration —
> after that it is frozen, because solutions are scored against that exact task set and
> changing it invalidates the comparison. Only `status` may change afterward.
file: `skills/memory/wiki/SKILL.md`
> (Empty at discovery; append dead-end attempts here so a later iteration does not retry them.)

### 44. instance: Skill-description rules: front-load trigger keywords before the ~1,536-char listing cut, fix over-triggering with specificity and named near-misses rather than ALL-CAPS, and keep reference files one level deep because agents may read only the head of a file (unmeasured)
file: `skills/capabilities/skill-package/references/description-optimization.md`
> - **Over-trigger** (fired when it shouldn't have) → make the description **more
>   specific** and name the **near-miss cases it does NOT cover**. Do **not** reach
>   for ALL-CAPS — `CRITICAL`/`ALWAYS`/`MUST` *increase* over-triggering on current
>   models.
file: `skills/capabilities/skill-package/references/description-optimization.md`
> 4. **Front-load the key use case.** The listing truncates `description +
>    when_to_use` at ~1,536 chars; the most important trigger words must come first.
file: `skills/capabilities/skill-package/references/anti-patterns.md`
> - **Nested references** (a reference file pointing to another). → The agent may
>   only partially read a file (e.g. `head -100`) and miss the pointer, yielding
>   incomplete information. Keep every reference **one level deep**, linked directly
>   from SKILL.md.

### 45. finding: Trajectory evidence for tool guards with actionable errors on tau2 airline: a one-certificate guard took a task from 1/10 to 6/10, a max_charge guard took another from 3/10 to 9/10, and an output-contract rule took a third from 2/10 to 10/10.
file: `docs/OPTIMIZATION_EXAMPLES.md`
> card (reward 1). Task went 1/10 → 6/10 the iteration the guard landed.
file: `docs/OPTIMIZATION_EXAMPLES.md`
> declined — task went 3/10 → 9/10. The cap is enforced **in code**, not left to the
> model's arithmetic.
file: `docs/OPTIMIZATION_EXAMPLES.md`
> the user accepts (reward 1). Task went
> 2/10 → 10/10.
file: `docs/OPTIMIZATION_EXAMPLES.md`
> The throughline: **argument-level feedback from failing rollouts is converted into
> executable guards inside the existing tools** — code where the agent already "knew"
> the rule but skipped it, prose only for genuine knowledge gaps.
limits: the `run_full` run, a fit metric with no holdout (50=50=50 per TAU2_SUMMARY.md), 10 trials per task, `gpt-oss-120b`; per-task numbers at n=10 (the repo elsewhere says per-task tables at n=10 are for hypotheses only).

### 46. instance: An optional engine moves loop control into code: a tick loop handles promote, merge and stop, and the LLM runs only bounded one-shot jobs (propose, merge-resolve) with a per-job token cap, never polling; prose in the stop condition is not parsed into a cap (unmeasured)
file: `skills/algorithms/agent-optimize/SKILL.md`
> loop (reap, promote, merge or rebase, rungs, propose, stop); the LLM only runs bounded one-shot jobs
> (propose, merge-resolve) with a per-job token cap, and never polls or waits.
file: `skills/algorithms/agent-optimize/SKILL.md`
> P2 evaluator. State is `graph.jsonl` plus `conductor.json`; a killed run resumes and `finalize` is
> idempotent. Stopping is structured only (rollouts, tokens, wall `deadline_utc`, `stop_at_reward`, plateau
> with a floor); prose in `stop_condition` is never parsed into a cap.

### 47. finding: A post-merge review found agent-facing skill docs had drifted from code: a body reported at ~5,444 tokens measured 5,580 (11.6% over a 5,000 bar), and line citations rotted as files grew, arguing for citing symbols over lines and for tests that assert properties, not sentences.
file: `.review/postmerge-algos.md`
> #368 reported ~5,444; the real number was **5,580** — 11.6% over the ≤5,000 bar, and the PR flagged
> the overage instead of fixing it.
file: `.review/postmerge-algos.md`
> >   citations now resolve.** All 19 `skillopt.py` citations held — only the cross-file ones
> >   moved, which is the predictable failure mode and an argument for citing symbols over
> >   lines.
file: `.review/postmerge-algos.md`
> >   test now asserts the **property** (`0 solid / 0 flaky / 0 failing`, and no val feedback
> >   leaking into a train-focused prompt) instead of a sentence, and skillopt's SKILL.md no
> >   longer quotes the pre-#391 string. A tripwire that fires on rewording is a false alarm,
> >   which is worse than none — my own mistake, caught by my own test.
limits: one review of four merged PRs; token counts with `tiktoken` `cl100k_base`.
