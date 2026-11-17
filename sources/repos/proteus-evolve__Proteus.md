---
repo: proteus-evolve__Proteus
url: https://github.com/proteus-evolve/Proteus
commit: 7a8d19a8693f9e3139de229800b593ec471db7ca
studied: 2026-11-16
files_read: [README.md, recipes/README.md, recipes/experiments/single-seed-20261020/README.md, recipes/experiments/single-seed-20261020/results.json, recipes/ace/formula/README.md, recipes/combee/formula/README.md, recipes/coral/circle-packing/README.md, recipes/gepa/aime/README.md, recipes/native/pi/README.md, docs/EPISODE.md, proteus/core/episode.py, proteus/core/goal.py, proteus/core/budget.py]
---
A framework for studying self-improving agents: it optimizes prompts, playbooks, memory or harness source code while keeping the optimization method (GEPA, ACE, Combee, CORAL, Meta-Harness, Native self-evolution), the agent harness and the evaluation protocol separately configurable, with snapshots, rollback and visible/hidden evaluators.

## Items

### 1. finding: ACE playbook learning on Formula raised private accuracy from 141/200 to 173/200 offline and from 141/200 to 163/200 online (online scored before learning each window).
file: `recipes/ace/formula/README.md`
> Two accepted profiles use the pinned upstream 500/300/200 Formula files, one training epoch and three refinement rounds. Offline H0/selected are 141/200 and 173/200; selection occurs at 200 training examples and differs from the final playbook. Online H0/stream accuracy are 141/200 and 163/200. Online predictions are evaluated before learning each window; this is not a held-out final-playbook score.
file: `recipes/experiments/single-seed-20261020/README.md`
> All quantitative results are adapted single-seed observations. Historical
limits: single seed; adapted reproduction, not matched to the paper; online score is pre-learning stream accuracy, not an untouched final-playbook test; selection used visible tasks only.

### 2. finding: Online Combee parallel variants on Formula all improved (ACE 139 to 160, naive 137 to 157, fixed 140 to 159, dynamic 137 to 162), with no isolated speedup established.
file: `recipes/experiments/single-seed-20261020/results.json`
>       "profile": "Combee ACE online",
>       "baseline_correct": 139,
>       "optimized_correct": 160,
>       "tasks": 200,
file: `recipes/experiments/single-seed-20261020/results.json`
>       "profile": "Combee Naive online",
>       "baseline_correct": 137,
>       "optimized_correct": 157,
file: `recipes/experiments/single-seed-20261020/results.json`
>       "profile": "Combee Fixed online",
>       "baseline_correct": 140,
>       "optimized_correct": 159,
file: `recipes/experiments/single-seed-20261020/results.json`
>       "profile": "Combee Dynamic online",
>       "baseline_correct": 137,
>       "optimized_correct": 162,
file: `recipes/combee/formula/README.md`
> Parallel conditions use eight workers, a fixed batch of 50 or the recorded dynamic controller. Offline Naive uses the final fresh-H0 v7 replacement. Dynamic batch sizes depend on measured latency; the historical offline run mostly falls back to batch 1. The runs share host resources and include continuations, so no isolated speedup or original-paper efficiency result is established.
limits: single seed; eight workers on shared host with continuations; baselines differ per condition (137 to 140); online scores are pre-learning stream predictions; no isolated speedup or paper-efficiency result.

### 3. finding: In CORAL-style circle packing with 20 proposals, two proposer workers (2 × 10) did not beat one worker (1 × 20): radius sums 2.3729279721 vs 2.4480910215, with 9/20 and 8/20 proposals timing out.
file: `recipes/coral/circle-packing/README.md`
> Both final arms optimize the original 26-circle objective from the same H0, with exactly 20 proposals: one worker × 20 or two workers × 10. There is one evaluation worker. Independent geometry checks confirm selected radius sums of 2.4480910215 and 2.3729279721. Proposal outcomes include 8/20 and 9/20 timeouts, respectively; missing scores are not zero. Confirmation is the same public problem with a fresh trial seed, not held-out generalization. The runtime uses archived JSON chat workers and released feedback, not the paper's persistent native coding agents.
file: `recipes/experiments/single-seed-20261020/README.md`
> - **CORAL:** final confirmation reruns the same packing task. Neither held-out
>   generalization, an isolated speedup nor a significant two-worker advantage is
limits: single seed; same public task for confirmation (no held-out generalization); chat workers, not the paper's persistent coding agents; shared host.

### 4. finding: GEPA reflective prompt evolution on AIME moved private accuracy from 23/30 to 24/30 (45/45/30 split, 500 metric calls, minibatches of 3).
file: `recipes/gepa/aime/README.md`
> The accepted seed-0 run uses 45 train / 45 validation / 30 private tasks, a metric-call budget of 500 and minibatches of 3. Solver/reflection use temperature 0, disabled thinking and max_tokens 8192. Baseline is 23/30; the selected candidate is 24/30.
limits: single seed (seed 0); 30 private tasks; adapted, not a matched paper reproduction.

### 5. technique: For harness self-evolution, all phases of an episode run the last accepted snapshot mounted read-only, while edits go to a separate writable candidate that can only activate in the next episode.
file: `docs/EPISODE.md`
> For an adapter declaring `staged_activation=True`, Proteus materializes the last accepted
> commit into a framework-private `active_root` outside the run root. `root/harness` remains
> the writable candidate. This is an episode-level boundary: **observe, propose, act, and
> reflect all execute the same active snapshot**. A phase never boots edits made earlier in
> that episode.
file: `proteus/core/episode.py`
>             "prior candidate failed viability, this writable tree is that exact failed "
>             "candidate restored for repair; the active runtime still remains last-valid."

### 6. technique: A model-free viability gate (rebuild and boot the candidate) runs before any evaluator; a failing candidate is committed as rejected, the last valid state is restored, and the exact failed tree is handed back next episode for repair with a durable notice.
file: `proteus/core/episode.py`
>                 reason = "viability failed" if viability_error else "rejected"
>                 candidate_commit = snapshot.commit(
>                     harness, f"candidate {ep}: {cfg.name} [{reason}]"
>                 )
>                 snapshot.restore(harness, last_accepted)
file: `docs/EPISODE.md`
> The gate runs before arbitrary evaluators, so invalid candidate code is not accidentally
> executed by benchmark or custom evaluation either.

### 7. technique: Evaluators declare visibility; HIDDEN scores drive outer-loop accept/reject selection but never enter the agent's prompts, so the optimizer cannot fit the held-out signal.
file: `proteus/core/goal.py`
>     HIDDEN = "hidden"        # agent never sees the score (offline / outer-loop only)
file: `proteus/core/episode.py`
>         # outer-loop selection on the scores (visibility-independent: an outer loop may
>         # act on scores the agent itself never sees)

### 8. technique: Phase-aware tool-call budget: observe and propose get fixed allowances, act borrows their unused calls plus the burst between normal and hard limits, and reflect keeps a protected reserve.
file: `proteus/core/budget.py`
>     ``normal_limit`` is the planned budget. ``hard_limit`` is a burst ceiling. With an
>     explicit phase allocation, observe and propose receive only their planned allowance;
>     anything they leave unused, plus the burst allowance, is made available to act. The
>     later phases retain their planned reserve. This makes act the only phase that can
>     deliberately borrow from the pool while preserving a bounded reflect phase.

### 9. technique: Because phases start with fresh context, the goal text is injected into every phase prompt; otherwise early phases plan against the wrong objective and act starts without context or budget.
file: `proteus/core/episode.py`
>     # Phases are context-fresh.  Every phase therefore needs the objective: if only act
>     # sees it, observe and propose spend most of a bounded episode investigating and
>     # planning unrelated work, then act wakes up with neither that context nor enough
>     # budget to pursue the actual goal.  Empty text preserves the no-goal condition.

### 10. instance: Agent behaviour is measured only from the harness's own logs, never from the agent's self-report; an agent's self-assessment is kept separate from the external score. (unmeasured)
file: `docs/EPISODE.md`
> `adapter.read_trace(root, ep)` parses the harness's **own logs** into normalized
> `ActionEvent`s (turn / phase / tool / surface / params / text). This is the only channel
> Proteus reads behaviour through — never the agent's self-report, and never by
> instrumenting the harness.
file: `README.md`
> An agent's self-assessment does not become the external benchmark score.
