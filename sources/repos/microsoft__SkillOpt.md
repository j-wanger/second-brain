---
repo: microsoft__SkillOpt
url: https://github.com/microsoft/SkillOpt
commit: bc0a392ef0a7f92840ec673d80204d34ced169d0
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/guide/training-loop.md, docs/guide/skill-document.md, docs/sleep/README.md, docs/sleep/RESULTS.md, blog/gating-reflection-safe-updates/index.html, skillopt/engine/trainer.py, skillopt/optimizer/clip.py, skillopt/optimizer/skill_aware.py, skillopt/optimizer/appendix.py, skillopt/evaluation/gate.py, skillopt_sleep/gate.py, skillopt_sleep/backend.py, skillopt_sleep/replay.py, skillopt_sleep/cycle.py, skillopt_sleep/budget.py, skillopt_sleep/config.py, plugins/claude-code/commands/skillopt-sleep-handoff.md, docs/guide/dl-analogy.md, docs/review_guidelines.md, skillopt/prompts/slow_update.md, skillopt/prompts/analyst_error.md, skillopt/prompts/merge_failure.md, skillopt/prompts/ranking.md, skillopt/prompts/meta_skill.md, skillopt/prompts/lr_autonomous.md, skillopt/optimizer/lr_autonomous.py, skillopt/optimizer/update_modes.py, skillopt/optimizer/meta_skill.py, skillopt/optimizer/scheduler.py, skillopt/optimizer/slow_update.py, skillopt/gradient/aggregate.py, skillopt/gradient/reflect.py, skillopt_sleep/consolidate.py, skillopt_sleep/dream.py, skillopt_sleep/mine.py, skillopt_sleep/harvest.py, skillopt_sleep/llm_miner.py, skillopt_sleep/judges.py, skillopt_sleep/memory.py, skillopt_sleep/evidence.py, skillopt_sleep/prompts.py, skillopt_sleep/experiments/sweep.py, skillopt_sleep/experiments/report.py, docs/sleep/multi-skill-staging.md, docs/sleep/evalkit.md, docs/superpowers/specs/2026-06-07-skillopt-sleep-claude-code-plugin-design.md]
deepened: 2026-11-16
---
SkillOpt treats a Markdown skill document as the trainable state of a frozen agent: an optimizer model turns scored rollouts into bounded edits, accepted only behind a held-out validation gate. SkillOpt-Sleep applies the same loop nightly to a deployed coding agent's harvested sessions and stages the result for human adoption.

## Items

### 1. idea: Optimize an agent's skill/prompt document like weights: rollouts, optimizer-written edits, a cap on edits per step, and a held-out validation gate, with zero extra inference-time calls at deployment.
file: `README.md`
> **SkillOpt treats the skill document as the trainable state of a frozen
> agent**, and trains it with the discipline that makes weight-space
> optimization reproducible. A separate optimizer model turns scored rollouts
> into bounded add / delete / replace edits on a single skill document; in the
> default paper-style path, a candidate edit is accepted only when it strictly
> improves a held-out validation score.

### 2. technique: Validation gate: a candidate skill is accepted only if its hard, soft or weighted-mixed score is strictly greater than the current skill's; otherwise the current skill is kept.
file: `skillopt_sleep/gate.py`
> cand_score = select_gate_score(cand_hard, cand_soft, metric, mixed_weight)
>     if cand_score > current_score:
>         if cand_score > best_score:
>             return GateResult("accept_new_best", candidate_skill, cand_score,
>                               candidate_skill, cand_score, global_step)
>         return GateResult("accept", candidate_skill, cand_score,
>                           best_skill, best_score, best_step)
>     return GateResult("reject", current_skill, current_score,
>                       best_skill, best_score, best_step)

### 3. finding: Without the gate, GPT-5.4-nano on SearchQA learned a bad rule and collapsed from 0.554 to 0.026 (−52.8) over 5 nights; with the gate the same edits were all rejected and it stayed at 0.570.
file: `docs/sleep/RESULTS.md`
> Stress case — **GPT-5.4-nano on SearchQA**, weak model on a single-sample (degraded)
file: `docs/sleep/RESULTS.md`
> | **no gate** | 0.554 → **0.026** | **−52.8** |
> | **with gate (default)** | 0.570 → 0.570 | 0.0 |
file: `docs/sleep/RESULTS.md`
> model = **GPT-5.5**; single seed (42). The measurements use the shipped replay,
limits: single seed (42); optimizer GPT-5.5; a stress case with weak model on single-sample (degraded) reflection; 5 nights of 10 tasks; study recipe is an experiment configuration, not the CLI default.

### 4. finding: Gating is not uniformly better: in a 499-run exploratory sweep, accepting every edit beat the fully gated baseline for gpt-5.5 in 3 of 3 SearchQA and 3 of 4 LiveMathematicianBench comparisons, but won only 1 of 4 for gpt-5.4-nano on SearchQA.
file: `blog/gating-reflection-safe-updates/index.html`
> Across matched hyperparameters, <code>Accept Every Edit</code> beats
>           <code>Paper-Style Fully Gated Baseline</code> in 3 of 3 non-tied SearchQA comparisons and 3
>           of 4 LiveMathematicianBench comparisons for <code>gpt-5.5</code>. For
>           <code>gpt-5.4-nano</code> on SearchQA, it wins only 1 of 4. The observed pattern
>           is therefore broad for the strongest target, but not universal.
file: `blog/gating-reflection-safe-updates/index.html`
> These observations motivate treating hard gating as a stability control rather
>           than assuming one policy dominates every target and task.
file: `blog/gating-reflection-safe-updates/index.html`
> The 499-run section is a descriptive aggregation from an extended SkillOpt
>           sweep. Its raw per-run artifacts are not included in the public repository,
>           so this post is not a reproduction package for those ablations. Independent
>           repeated seeds and confidence intervals are not available for every cell, and
limits: descriptive aggregation, raw artifacts not public, no repeated seeds or CIs for every cell; arms change both candidate gate and slow-update policy so the gate effect is not isolated; scores use max(best-on-val, final), an oracle diagnostic.

### 5. finding: Diverse rollouts plus recall made nightly evolution safer across an 18-cell sweep: mean Δ −2.66 with single-sample reflection, +0.24 with K=5 diverse rollouts, +0.53 adding recall; worst cell −52.8, −4.0, −2.4.
file: `docs/sleep/RESULTS.md`
> | single-sample reflection (degraded) | −2.66 | **−52.8** | 7 / 18 | 5 / 18 |
> | diverse rollouts (K=5), no recall | +0.24 | −4.0 | 6 / 18 | 7 / 18 |
> | **diverse rollouts + recall (experiment recipe)** | **+0.53** | **−2.4** | 7 / 18 | 7 / 18 |
file: `docs/sleep/RESULTS.md`
> - **Single seed.** Cells aggregate one seed per config; treat sub-~1.5 pt
>   differences as noise.
limits: single seed per cell; 3 benchmarks x 3 targets x 2 modes; reflection relies on contrast between independent rollouts, an earlier engine collapsed them to one cached sample.

### 6. finding: Recalling similar past tasks raised the nightly gain on SearchQA/GPT-5.5 (gated) from +3.1 (recall_k=10) to +4.5 (recall_k=20); weaker GPT-5.4-nano gained +11.9 vs +6.0 for GPT-5.5, tracking headroom.
file: `docs/sleep/RESULTS.md`
> | `recall_k=10` | 0.802 → 0.834 | +3.1 |
> | `recall_k=20` | 0.803 → 0.848 | **+4.5** |
file: `docs/sleep/RESULTS.md`
> | GPT-5.4-nano | **+11.9** | 0.560 | 44 pt |
> | GPT-5.5 | +6.0 | 0.798 | 20 pt |
limits: single seed (42); optimizer GPT-5.5; seed check on nano SearchQA gated gave −1.9 / +3.6 / +4.7 across seeds 42/43/44; recipe sweep "does not establish a universal optimum".

### 7. technique: Edit budget as learning rate: when reflection yields more edits than the budget, the optimizer LLM ranks them and only the top max_edits are applied; on failure it falls back to truncation.
file: `skillopt/optimizer/clip.py`
> """Use a optimizer LLM to rank edits by importance, then keep top-L.
>
>     If the edit pool is within budget, returns the patch unchanged.
>     Otherwise, calls the optimizer to rank and select the most impactful edits.
file: `skillopt/optimizer/clip.py`
>     # Fallback: simple truncation

### 8. technique: Rejected-edit memory: each step's failure patterns, plus the edits a rejected step tried and its score drop, are formatted into the optimizer's context so it avoids repeating ineffective edits.
file: `skillopt/engine/trainer.py`
> "Below is a summary of previous steps in this epoch. "
>         "Use it to avoid repeating ineffective edits and to prioritise "
>         "failure patterns that remain unsolved.\n"
file: `skillopt/engine/trainer.py`
>             parts.append(
>                 f"  Rejected edits (score {score_before} → {score_after}):"
>             )

### 9. technique: Skill-aware reflection: the reflector classifies each failure as SKILL_DEFECT (edit the skill body) or EXECUTION_LAPSE (a correct rule was ignored; add a reminder to a protected appendix), defaulting to lapse so valid rules are not deleted over one slip.
file: `skillopt/optimizer/skill_aware.py`
> Discrimination test: "Is there a rule in the current skill that, if followed,
> prevents this failure?" If yes → EXECUTION_LAPSE. If no (rule absent/wrong) →
> SKILL_DEFECT. **When genuinely unsure, choose EXECUTION_LAPSE** — do not edit or
> delete a valid rule over a one-off execution slip.
file: `docs/guide/skill-document.md`
> Normal edit patches cannot modify either region. Slow update owns the first;
> optional skill-aware reflection owns the second.

### 10. finding: Consolidating the reflection appendix after 20 notes recovered broad-memory regressions in three matched cells: +9.65 (mini SearchQA), +15.00 (mini SpreadsheetBench), +2.32 (nano SpreadsheetBench) over unconsolidated memory.
file: `blog/gating-reflection-safe-updates/index.html`
> and adds consolidation after the appendix grows past 20 notes. This more
file: `blog/gating-reflection-safe-updates/index.html`
> the absolute score changes are <code>+9.65%</code> on mini SearchQA,
>           <code>+15.00%</code> on mini SpreadsheetBench, and <code>+2.32%</code> on nano
file: `blog/gating-reflection-safe-updates/index.html`
> limited subset suggests that earlier compression may help smaller targets, but
>           it does not establish a generally safest threshold. Broader repeated-seed
>           sweeps are needed before choosing a threshold by model size.
limits: three cells only; no repeated seeds; part of the descriptive 499-run aggregation whose raw artifacts are not public; optimizer gpt-5.5.

### 11. technique: Prevent verifier leakage into the optimizer: rule judges pass only a semantic description of the check, and non-rule judges' rationales are replaced by a fixed generic failure message (fail closed), while raw evidence goes only to audit logs.
file: `skillopt_sleep/replay.py`
>         # Backend judge rationales are audit evidence and may contain provider
>         # or grader implementation details. Keep the optimizer channel generic
>         # for non-rule judges unless a future typed safe-feedback API exists.
>         optimizer_feedback = (
>             "The response did not satisfy the task's evaluation criteria."
file: `docs/sleep/README.md`
> | Before this boundary | The raw failure could be copied into reflection, encouraging a rule that imitates the regex. |

### 12. technique: When the model work is outsourced to the user's own agent session, each prompt is answered by a fresh subagent given only the prompt text, because the session has seen held-out tasks and answering inline would contaminate the gate.
file: `plugins/claude-code/commands/skillopt-sleep-handoff.md`
>    - For each entry, launch a subagent (Task tool) whose ENTIRE input is
>      the `prompt` text verbatim. Add nothing: no summary of this session,
>      no mention of SkillOpt, no other prompts from the batch.
file: `plugins/claude-code/commands/skillopt-sleep-handoff.md`
>    - NEVER answer from this session's own context — you have seen the
>      mined tasks and their references, so inline answers would contaminate
>      the held-out gate and fake the improvement score.

### 13. technique: Nightly token budget (default 400000) checked before each stage; a started step always finishes, and skipped stages are named in the report rather than silently truncated.
file: `docs/sleep/README.md`
> `max_tokens_per_night` in `~/.skillopt-sleep/config.json` (default `400000`)
file: `skillopt_sleep/config.py`
>     "max_tokens_per_night": 400_000,
file: `skillopt_sleep/cycle.py`
>         # Never truncate silently: say which steps the budget stopped.
file: `docs/sleep/README.md`
> This is not a hard cap. A step that has started always finishes, so a night
> can end above the budget by the cost of one step: the first replay of the

### 14. finding: Paper headline: the trained skill is best or tied-best in all 52 (model, benchmark, harness) cells and lifts GPT-5.5 no-skill accuracy by +23.5 (direct chat), +24.8 (Codex) and +19.1 (Claude Code).
file: `README.md`
> tokens) that runs against the unchanged target model. Across **six
> benchmarks, seven target models, and three execution harnesses** (direct
> chat, Codex CLI, Claude Code CLI), SkillOpt is best or tied-best on **all
> 52 evaluated (model, benchmark, harness) cells** and on GPT-5.5 lifts the
> average no-skill accuracy by **+23.5 points in direct chat, +24.8 inside
> the Codex agentic loop, and +19.1 inside Claude Code**.
limits: none stated in the repo (details deferred to the paper, arXiv 2605.23904).

### 15. technique: Epoch-boundary "slow update": the same sampled tasks are rolled out under the previous and current skill, bucketed into regressed / persistent-fail / improved / stable, and an optimizer rewrites a protected guidance block that step-level edits cannot touch.
file: `skillopt/optimizer/slow_update.py`
> At the end of each epoch, the slow update compares rollout performance of the
> same sample set under the previous epoch's skill vs. the current epoch's skill
> (Markov: only adjacent epochs). A optimizer analyzes regressions, improvements,
> and persistent failures, then writes a free-form guidance block into a
> **protected** section of the skill document. This section cannot be modified by
> step-level analyst edits — only the slow update process overwrites it.
file: `skillopt/optimizer/slow_update.py`
>         ("regressed", "Regressions (right→wrong) — HIGHEST PRIORITY", True),
file: `skillopt/prompts/slow_update.md`
> 1. **Reflect on the previous guidance** (if provided):
>    - Which parts of the previous guidance were effective? (Evidence: tasks that
>      improved or stayed correct.)

### 16. technique: Optimizer-side "meta skill": a compact memory for the optimizer itself (not the target), distilled from adjacent-epoch comparisons and prepended to every propose/merge/rank call, with an instruction to drop it when current evidence contradicts it.
file: `skillopt/optimizer/meta_skill.py`
>         "This is optimizer-side memory distilled from prior epoch transitions in "
>         "this environment. Use it to improve how you propose, merge, and rank "
>         "skill edits. Prefer it when the current evidence is ambiguous, but do "
>         "not force it if the current trajectories clearly contradict it.\n\n"
file: `skillopt/prompts/meta_skill.md`
> - Address the FUTURE OPTIMIZER directly, not the target.
> - Focus on how to write better edits and organize better skill updates.

### 17. technique: Failure-first hierarchical patch merge: per-minibatch patches are merged in parallel batches level by level, failure and success groups separately, then combined with failure edits as high priority; merges carry support counts and fall back to concatenation on bad output.
file: `skillopt/gradient/aggregate.py`
>     """Failure-first hierarchical merge with support count tracking.
>
>     1. Merge failure patches independently (parallel)
>     2. Merge success patches independently (parallel)
>     3. Final merge: combine both groups with failure priority
file: `skillopt/prompts/merge_failure.md`
> 4. **Prevalent-pattern bias**: edits appearing consistently across multiple patches
>    address systematic failures — preserve them with HIGH priority.
>    Edits from only one patch may be discarded if task-specific.
> 5. **Independence**: no two edits in the merged patch may target the same text region.

### 18. technique: "Autonomous learning rate": the optimizer is asked only how many of the proposed edits to apply this step, with no default budget shown; the answer is clamped to the available count and an unparseable reply means zero edits.
file: `skillopt/optimizer/lr_autonomous.py`
>     The prompt intentionally avoids default budgets, candidate budget lists, or
>     scheduler history. The only hard post-processing is validity: the returned
>     integer is clamped to the available item count.
file: `skillopt/optimizer/lr_autonomous.py`
>     if decision is None:
>         decision = 0
>         fallback = True

### 19. finding: The authors report that DL tuning intuitions transfer to skill optimization: cosine edit-budget schedules beat constant, moderate budgets (4-16 edits) beat extremes, and skills converge in 2-4 epochs; larger rollout batches give diminishing returns.
file: `docs/guide/dl-analogy.md`
> From our experiments, these DL intuitions transfer well:
file: `docs/guide/dl-analogy.md`
>     - **Cosine schedule > constant** — same as in DL, cosine annealing helps convergence
>     - **Moderate LR (4-16) > very high/low** — too few edits = slow learning, too many = noisy
file: `docs/guide/dl-analogy.md`
>     - **Batch size ≠ better** — larger rollout batches have diminishing returns due to API costs
>     - **More epochs ≠ better** — skills converge faster than neural networks (2-4 epochs usually enough)
limits: none stated; the doc gives no data, models, benchmarks or run counts behind these claims.

### 20. technique: Mining training tasks from a coding agent's own transcripts without an API: the session's first substantive prompt is the intent, English (dis)approval phrases label the outcome, and later user prompts are kept as follow-up constraints.
file: `skillopt_sleep/mine.py`
>       * Outcome is inferred:
>           - negative feedback present and no later positive  -> "fail"
>           - positive feedback present                         -> "success"
>           - re-asks (multiple user turns) without resolution  -> "mixed"
>           - otherwise                                         -> "unknown"
file: `skillopt_sleep/harvest.py`
> _NEGATIVE_FEEDBACK = (
>     "still broken", "still not", "still wrong", "doesn't work", "does not work",
file: `skillopt_sleep/mine.py`
>             # later prompts often carry the corrective detail / real constraints

### 21. technique: Guarding the self-improvement grader against reward hacking: the LLM miner emits a task only with a checkable criterion, a rubric is always the primary grader, and judges made only of formatting checks are flagged because reformatting can satisfy them.
file: `skillopt_sleep/llm_miner.py`
> It is deliberately conservative: it only emits a task when it can name a
> concrete, checkable success criterion, so the gate has real signal. Tasks it
> can't make checkable are dropped (logged), not faked.
file: `skillopt_sleep/judges.py`
>   * *shape* ops (section_present, section_contains, max_chars, min_chars)
>     constrain how an answer is formatted. They are trivially satisfiable by an
>     optimizer — adding a heading scores 1.0 without the answer improving at all.
file: `skillopt_sleep/judges.py`
>             "judge is shape-only (formatting checks); it can be satisfied by "
>             "reformatting rather than by a better answer"

### 22. technique: Split hygiene for nightly learning: tasks get stable hash-based splits, val/test come only from real tasks, synthetic "dream" rephrasings and recalled history only enlarge train, and a gate whose val overlaps train is flagged so its edits are staged but never certified.
file: `skillopt_sleep/mine.py`
>       * ``val`` and ``test`` are drawn ONLY from REAL mined tasks (origin=='real')
>         and never overlap. val gates updates; test is the final held-out measure.
>       * ``train`` may include DREAM-augmented tasks (origin=='dream'); those are
>         NEVER placed in val/test.
file: `skillopt_sleep/dream.py`
>     Archived val/test tasks are never recalled, and ``exclude_ids`` blocks
>     tonight's held-out ids (and their ``derived_from`` sources) from re-entering
>     the training pool.
file: `skillopt_sleep/consolidate.py`
>     # True when the gate's val slice was not disjoint from the tasks reflect
>     # saw, so its comparison cannot detect overfitting. A night in this state
>     # stages edits but never certifies them.

### 23. technique: Learned memory lives only inside a marked, bannered region of CLAUDE.md/SKILL.md; duplicate adds are skipped, and edits that changed nothing are reported as "unmatched" so a zero-edit night is not mistaken for an idle optimizer.
file: `skillopt_sleep/memory.py`
> LEARNED_START = "<!-- SKILLOPT-SLEEP:LEARNED START -->"
> LEARNED_END = "<!-- SKILLOPT-SLEEP:LEARNED END -->"
file: `skillopt_sleep/memory.py`
>     Without this list such edits are invisible — they appear in neither the
>     applied nor the gate-rejected set, so a night can report zero edits while
>     the optimizer actually produced several.

### 24. technique: Per-night evidence chain: an append-only, thread-safe JSONL records session → miner exchange → task → split → every replay → scores → reflect → gate arithmetic → staged output; strings are redacted before they are length-capped.
file: `skillopt_sleep/evidence.py`
> The existing report/diagnostics answer *what* the cycle decided; they do not
> answer *why*. This module records the full causal chain, per night:
file: `skillopt_sleep/evidence.py`
>             # Redact first: truncating a structured secret such as a PEM block
>             # can remove its closing marker and make it unrecognizable to the
>             # redactor while leaving the secret body in the persisted prefix.

### 25. instance: Agent-proposed config changes are adopted transactionally: proposals and the live baseline are SHA-256 pinned, staging refuses if the live file changed since the baseline read, and a write-ahead journal with backups allows rollback; per-skill rows need explicit selection (unmeasured).
file: `docs/sleep/multi-skill-staging.md`
> `sha256` pins the exact staged proposal bytes. `live_sha256` pins the raw live
> bytes used as the consolidation baseline; an empty string means the file did
> not exist. `live_realpath` pins the canonical destination identity. Staging
> refuses publication if either live bytes or canonical identity changed after
> the baseline read.
file: `docs/sleep/multi-skill-staging.md`
> - bare `adopt` remains convenient for a legacy-only night, but refuses a night
>   with per-skill rows so it cannot imply “adopt everything.”

### 26. technique: Paired A/B eval kit for "condition B beats A": outcomes paired by task id, McNemar on binary success plus a percentile-bootstrap CI on the delta; with repeated seeds it averages per task, resamples whole tasks and omits McNemar.
file: `docs/sleep/evalkit.md`
> The kit pairs outcomes by task id, runs McNemar's test on binary successes, and
> reports a percentile-bootstrap confidence interval on the success-rate delta.
file: `docs/sleep/evalkit.md`
> 1. averages per task across seeds for the headline delta and bootstrap CI
> 2. resamples whole tasks, preserving the task as the independent cluster
> 3. omits McNemar rather than treating repeated seeds as independent samples
file: `docs/sleep/evalkit.md`
> replay uses a documented maximum-concordance reconstruction: the first
> `round(n * rate)` tasks succeed in each condition. The harness recovers the
> published point delta only.

### 27. technique: All LLM-facing prompts (miner, attempt, judge, reflect) sit in one registry for auditability, and a user override file is re-read on mtime change so edits take effect on the next call of a running cycle.
file: `skillopt_sleep/prompts.py`
>   1. **Auditability** — the dashboard (and any human) can display exactly
>      what instructions each agent role receives, per stage.
>   2. **Live tuning** — a user override file (``prompts.json`` in the state
>      dir, or ``SKILLOPT_SLEEP_PROMPTS_PATH``) replaces any template without
>      touching code. The file's mtime is checked on every read, so an edit
>      made while a cycle is running takes effect on the very next call.

### 28. idea: A validation gate on replayed tasks is the missing "safe update rule" for Dream-style offline memory consolidation: reorganizing memory does not prove it helps, so each text change should be gated on task performance and staged for human adoption.
file: `docs/superpowers/specs/2026-06-07-skillopt-sleep-claude-code-plugin-design.md`
> **SkillOpt's validation-gated bounded-edit optimizer is the missing "safe
> update rule" for Dream-style memory consolidation.** Dreams reorganize memory
> but don't *prove* the reorganization helps; the Sleep paper consolidates but
> assumes weight updates. SkillOpt-Sleep consolidates **text** (memory + skills)
> and **gates each change on replayed task performance**, so nightly evolution is
> both weight-free and regression-protected.

### 29. finding: Replay-policy ablation for nightly skill evolution on SearchQA: gated gains were +2.0 with tonight's tasks only, +4.4 with recall k=10, +6.0 with full history; gate-free +3.9, +5.1, +4.8
file: `docs/sleep/RESULTS.md`
> | Replay policy | Gate-free Δ | Gated Δ |
> |---|---|---|
> | none (tonight's tasks only) | +3.9 | +2.0 |
> | **recall k=10 (opt-in experiment)** | +5.1 | +4.4 |
> | cumulative (full history) | +4.8 | +6.0 |
file: `docs/sleep/RESULTS.md`
> Recall captures most of cumulative's benefit at a fraction of the per-night cost.
limits: one cell (SearchQA, GPT-5.5 target, GPT-5.5 optimizer), 5 nights of 10 tasks, single seed (42); authors say to treat sub-~1.5 pt differences as noise; per-night cost of recall vs cumulative is asserted, not tabled.

### 30. finding: Every tested departure from the nightly study recipe lowered the gain on nano SearchQA (gated, +11.9): dream_factor=4 +8.8, rollouts=10 +9.5, per_night=15 +2.7, nights=8 +9.5
file: `docs/sleep/RESULTS.md`
> | Variant | Δ | vs experiment baseline (+11.9) |
> |---|---|---|
> | dream_factor=4 (baseline 2) | +8.8 | −3.1 |
> | rollouts=10 (baseline 5) | +9.5 | −2.4 |
> | per_night=15 (baseline 10) | +2.7 | −9.2 |
> | nights=8 (baseline 5) | +9.5 | −2.4 |
file: `docs/sleep/RESULTS.md`
> Every tested direction away from that baseline reduced the measured gain in this
> cell. The result supports that particular study recipe; it does not establish a
> universal optimum.
limits: one cell (GPT-5.4-nano target, GPT-5.5 optimizer, SearchQA, gated), one variant per knob, single seed; the recipe values are experiment settings, not the shipped defaults (dream_factor=0, dream_rollouts=1, recall_k=0); authors disclaim a universal optimum.

### 31. finding: Fixing dream rollouts to be independent samples removed the gate-free collapse at its source: the same nano SearchQA cell went 0.554 to 0.586 (+2.7) with no gate, versus 0.554 to 0.026 with single-sample reflection
file: `docs/sleep/RESULTS.md`
> The catastrophic −52.8 is removed **at its source** by diverse rollouts: the same
> gate-free nano-SearchQA cell goes 0.554 → **0.586 (+2.7)** with no gate at all once
> the dream is fixed.
file: `docs/sleep/RESULTS.md`
> | **no gate** | 0.554 → **0.026** | **−52.8** |
limits: one cell, 5 nights, single seed (42); GPT-5.4-nano target with GPT-5.5 optimizer; the grid-wide version of this comparison (18 cells) is in the existing study note.

### 32. finding: On gbrain-evals skillopt-v1, deficient seed skills went from 0.00 to 1.00 on the held-out set after optimization, with both Claude Code and Codex as target agents, across all 4 seeds
file: `docs/sleep/RESULTS.md`
> On the public [gbrain-evals](https://github.com/garrytan/gbrain-evals) `skillopt-v1`
> benchmark — designed for exactly this learnable-gap setting — deficient seed skills
> go **0.00 → 1.00** on the held-out set with **both Claude Code and Codex** as the
> target agent (all 4 seeds, including a real tool-use loop), and the two agents
> cross-verify each other's consolidated skills.
limits: benchmark is designed around a learnable gap, so a full recovery is the expected ceiling; held-out set size and model versions not stated here.

### 33. finding: Seed spread in the nightly study exceeds the effects it reports: the nano SearchQA gated cell gave −1.9, +3.6 and +4.7 for seeds 42/43/44 (mean +2.1), so the tabled −1.9 was a pessimistic draw
file: `docs/sleep/RESULTS.md`
> - **Single seed.** Cells aggregate one seed per config; treat sub-~1.5 pt
>   differences as noise. Spot seed-robustness check on the one flagged cell
>   (nano SearchQA gated): seeds 42/43/44 give −1.9 / +3.6 / +4.7 (3-seed mean
>   **+2.1**), i.e. the tabled −1.9 is a pessimistic draw, not the typical outcome.
limits: three seeds on one cell only; all other cells in the study are single-seed; the authors' own 1.5 pt noise rule is narrower than the 6.6 pt spread seen here.
