---
repo: microsoft__SkillOpt
url: https://github.com/microsoft/SkillOpt
commit: bc0a392ef0a7f92840ec673d80204d34ced169d0
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/guide/training-loop.md, docs/guide/skill-document.md, docs/sleep/README.md, docs/sleep/RESULTS.md, blog/gating-reflection-safe-updates/index.html, skillopt/engine/trainer.py, skillopt/optimizer/clip.py, skillopt/optimizer/skill_aware.py, skillopt/optimizer/appendix.py, skillopt/evaluation/gate.py, skillopt_sleep/gate.py, skillopt_sleep/backend.py, skillopt_sleep/replay.py, skillopt_sleep/cycle.py, skillopt_sleep/budget.py, skillopt_sleep/config.py, plugins/claude-code/commands/skillopt-sleep-handoff.md]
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
