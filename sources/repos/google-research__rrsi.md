---
repo: google-research__rrsi
url: https://github.com/google-research/rrsi
commit: be50316e1db05914068a973f322770ef08ed7ba1
studied: 2026-11-16
files_read: [README.md, rrsi/selection.py, rrsi/schedule.py, rrsi/evaluate.py, rrsi/calibrate.py, rrsi/critic.py, rrsi/history.py, rrsi/components.py, rrsi/propose.py, rrsi/analyst.py, rrsi/digester.py, rrsi/loop.py, domains/coding/README.md, domains/coding/rrsi.json, domains/coding/PATTERNS.md, domains/workspace/README.md, domains/eng/README.md]
---
RRSI is a loop in which an LLM proposer edits an agent's harness (prompts, control flow, tools, memory, sub-agents) around a frozen policy model, and a set of regularizers on proposal and selection keep the search from overfitting the tasks it evolves on. It ships three instances: terminal coding, document work and engineering design.

## Items

### 1. idea: Searching harness edits against a fixed evolve set overfits; constrain how the search moves (edit budget, history, critic, noise floor, cost rule, pruning) rather than what the harness may contain
file: `README.md`
> flow, tools, memory and context management around a frozen model. Evolving the
> harness against a fixed evolve set is effective but overfits: the harness
> memorizes the training tasks, and large in-distribution gains shrink or vanish
> out of distribution. RRSI keeps the harness edit space open and regularizes the
> search trajectory through it instead.

### 2. finding: Regularized harness evolution with Claude Opus 4.8 frozen raised Terminal-Bench 2.1 74.2 to 80.2 (evolve), SWE-bench Verified 82.0 to 83.8, JobBench 36.0 to 40.7, GDPval 48.8 to 52.3, APEX-Agents 34.2 to 37.9, Frontier-Eng 17.7 to 22.0 (OOD)
file: `README.md`
> | Coding | Terminal-Bench 2.1 | evolve | 74.2 | **80.2** | +6.0 |
> | Coding | SWE-bench Verified | OOD | 82.0 | **83.8** | +1.8 |
> | Agentic workspace | Harvey LAB | evolve | 89.4 | **90.5** | +1.1 |
> | Agentic workspace | Harvey LAB | ID held-out | 86.9 | **89.2** | +2.3 |
> | Agentic workspace | JobBench | OOD | 36.0 | **40.7** | +4.7 |
> | Agentic workspace | GDPval | OOD | 48.8 | **52.3** | +3.5 |
> | Agentic workspace | APEX-Agents | OOD | 34.2 | **37.9** | +3.7 |
> | Engineering design | EngDesign | evolve | 50.0 | **54.9** | +4.9 |
> | Engineering design | Frontier-Eng | OOD | 17.7 | **22.0** | +4.3 |
file: `README.md`
> Numbers from the paper, with Claude Opus 4.8 as the frozen policy in every instance and every number measured against the unevolved harness H_0 in the same window. "Evolve" is the split the harness was searched on; the other rows never entered selection.
limits: numbers are from the paper, one evolved harness per instance; evolve sets are 89 tasks with k = 2 (coding), 120 tasks with k = 2 (workspace), 61 tasks with k = 4 (eng); no seeds, repeated runs or confidence intervals stated in the repo; no comparison against unregularized evolution is given in the repo; Harvey LAB is scored by a Gemini 3.5 Flash judge.

### 3. finding: The same coding search with Gemini 3.5 Flash as frozen policy went from 64.6 to 78.7 on Terminal-Bench 2.1 and 76.8 to 79.0 on SWE-bench Verified
file: `README.md`
> The search is not tied to one policy family: with Gemini 3.5 Flash as the frozen policy, the same coding instance goes from 64.6 to 78.7 on Terminal-Bench 2.1 and from 76.8 to 79.0 on SWE-bench Verified.
limits: none stated (single reported run; proposer, analyst and critic model for this run not stated in the repo).

### 4. technique: Annealed edit budget: candidate bundle size b_t follows a cosine schedule from b_max to b_min, so early rounds bundle coordinated edits and late rounds ship single attributable edits; over-budget submissions are bounced by done()
file: `rrsi/schedule.py`
> Early rounds may bundle several coordinated edits in one candidate; late rounds
> become sparse and attributable.
file: `rrsi/schedule.py`
>     v = b_min + (b_max - b_min) * 0.5 * (1.0 + math.cos(math.pi * t / T))
file: `rrsi/propose.py`
>             if len(edits) > budget:
>                 problems.append(f"{len(edits)} edits exceed the budget b_t = {budget}")

### 5. technique: Acceptance needs score at least best-ever minus a noise band; gains above the band must pay for added tokens (cost change <= beta0 + beta1 * gain), and within-band candidates pass only on a shaped token-saving or novelty score
file: `rrsi/selection.py`
>     floor = S_star - delta
>     if ev.S < floor:
file: `rrsi/selection.py`
>     if delta_S > delta:
>         budget = cfg.beta0 + cfg.beta1 * delta_S
>         ok = delta_C <= budget
file: `rrsi/selection.py`
>     shaped = cfg.w_s * delta_S - cfg.w_c * delta_C + cfg.w_n * nov
>     ok = shaped > 0
file: `domains/coding/rrsi.json`
>  "_doc": "Coding instance: Terminal-Bench 2.1 (89 tasks, evolve set = whole suite), Claude Opus 4.8 policy, Terminus-2 base harness. S = fraction of trials whose hidden tests pass over 89 x k = 178 trials. Paper values: delta = 0.017 (3 passes of 178), beta0 = 0.10, beta1 = 44.5 (25% tokens per additional pass), w_s = 0 (inside the band a candidate is admitted only for a token saving or a new structural component, never for a within-band score gain), w_c = 15 per unit relative cost. Set delta to null to re-estimate it with `calibrate` as delta_z standard deviations of the null score difference of the base evaluation.",

### 6. technique: The noise band is calibrated as 2 standard deviations of the score difference between two evaluations of the unchanged base harness, from repeated runs or a within-task trial bootstrap
file: `rrsi/calibrate.py`
>     delta = z * sd(null Delta S),   z = cfg.delta_z (2.0 by default),
> 
> so an unchanged harness clears the floor S* - delta about 97.5% of the time
> and a gain must exceed the band before the L1 cost rule treats it as real.

### 7. technique: A missing or crashed trial scores 0 with the full denominator, so a candidate cannot raise its score by breaking hard tasks; an evaluation missing more than a 0.2 fraction of trials is invalid
file: `rrsi/evaluate.py`
> with r in [0,1] and c the policy tokens of a trajectory. A missing trial (crash,
> timeout, infrastructure) contributes r = 0 with the full denominator, never an
> absent slot, so a candidate cannot look better by destroying the trials it
> finds hard.
file: `domains/coding/rrsi.json`
>  "invalid_missing_frac": 0.2,

### 8. technique: Before any evaluation spend, a critic screens each harness diff with a regex denylist then an LLM review rejecting task leakage, no-ops, grader gaming, undeclared bundling, task-specific memory persistence and unbounded loops; unparseable verdicts after 3 attempts reject
file: `rrsi/critic.py`
> 5. RUNTIME MEMORY / SKILL LEAKAGE: if an edit adds a memory/state or skill
>    mechanism, inspect what it PERSISTS or INJECTS at runtime. Entity-free
>    general procedures are fine. REJECT if the code path can persist or inject
>    task-specific runtime data across trials (captured file contents, tool
>    outputs, computed answers, task/entity/file names, per-task solutions keyed
>    by task identity): the harness is evaluated on the tasks it evolves on, so
>    that is memorization, not a general improvement.
file: `rrsi/critic.py`
>     hard = precheck(diff, domain.critic_patterns)
>     if hard:
file: `rrsi/critic.py`
>     return {"verdict": "reject",
>             "reasons": [f"critic output unparseable after 3 attempts: {last[:200]}"],

### 9. technique: Proposer is conditioned on a per-edit history (component, hypothesis, score and cost change, verdict); a stall flag reserves a candidate slot for never-tried components, and components with no positive recent gain are offered for pruning
file: `rrsi/history.py`
>     T_t = {l_i : i <= n_t}                                                 (tried components)
>     g_t(l) = max{Delta S_i : l_i = l, t - t_i <= n_prune},  max(empty) = -inf   Eq. (yield)
>     U_t = K \\ T_t,  sigma_t = 1[S_t - S_{t-w} <= delta]                    Eq. (explore)
>     B_t = {l in T_t : g_t(l) <= 0}                                          Eq. (prune)
file: `rrsi/history.py`
>         Measured outcomes dominate: gate failures without a measurement are
>         kept only for their most recent few, because a wall of aborts is a
>         feedback loop, not evidence."""

### 10. technique: A self-declared component tag is kept only if the diff carries code evidence for it (regex signals); text-only diffs are reclassified as prompt edits, so relabeling cannot fake exploration or novelty
file: `rrsi/components.py`
>     only when the diff carries evidence for it: a proposer can name a
>     skill/memory/tool/subagent edit without shipping one, or relabel a
>     control-flow change as an untried component to satisfy a reserved
>     exploration slot, and an unverified tag corrupts T_t, U_t and the novelty
>     term."""

### 11. technique: Each proposed edit must name the tasks it should move; after evaluation, a scoreboard of predicted hits and unpredicted regressions per edit is fed back to the proposer
file: `rrsi/propose.py`
> - predicted_affected lists CONCRETE task ids from this round's traces.
>   Predictions are checked against the evaluation and your hit/miss record
>   (scoreboard) is shown back to you; over-claiming counts against you.
file: `rrsi/loop.py`
>                          "n_predicted": len(pred), "predicted_hit": hits,
>                          "hit_rate": round(len(hits) / len(pred), 2) if pred else None,
>                          "unpredicted_regressions": [d for d in drops if d not in pred][:12]})

### 12. technique: The analyst never reads raw traces: read-only digester sub-agents inspect one trajectory each and return structured conclusions, aggregated into failure modes, capability gaps and success habits
file: `rrsi/analyst.py`
> The batch analyst never reads raw traces. It dispatches read-only digesters
> over the incumbent's own evaluation and aggregates their digests into a
> three-lens report:
file: `rrsi/digester.py`
> on behalf of the analyst, so the analyst's context carries structured
> conclusions, never whole traces.

### 13. instance: The harness-pattern library warns that summary-of-summary loses the task and says to regenerate a pinned state block from originals, and to prefer selective preservation over bigger truncation caps (unmeasured)
file: `domains/coding/PATTERNS.md`
> Generic trap: "context collapse" — a summary of a summary loses the task;
> always regenerate the state block from pinned originals, not from the
> previous summary.
file: `domains/coding/PATTERNS.md`
> Generic trap: expanding caps wholesale blows the context budget on every
> long task — prefer selective preservation over bigger limits.
