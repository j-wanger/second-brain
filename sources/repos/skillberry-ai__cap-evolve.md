---
repo: skillberry-ai__cap-evolve
url: https://github.com/skillberry-ai/cap-evolve
commit: 2e823be3d5ba2eb4e0495e60074115ac9b68cee1
studied: 2026-11-16
files_read: [README.md, docs/ARCHITECTURE.md, docs/HONEST_EVAL.md, docs/HOLDOUT_PROTOCOL.md, docs/MEASUREMENT_FINDINGS.md, docs/RESULTS.md, core/cap_evolve/gate.py, core/cap_evolve/splits.py, core/cap_evolve/harness.py, core/cap_evolve/tool_surface.py, plugins/cap-evolve/hooks/hooks.json, plugins/cap-evolve/hooks/deny_sealed_edits.py]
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
