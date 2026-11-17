---
repo: proteus-evolve__Proteus
url: https://github.com/proteus-evolve/Proteus
commit: 7a8d19a8693f9e3139de229800b593ec471db7ca
studied: 2026-11-16
files_read: [README.md, recipes/README.md, recipes/experiments/single-seed-20261020/README.md, recipes/experiments/single-seed-20261020/results.json, recipes/ace/formula/README.md, recipes/combee/formula/README.md, recipes/coral/circle-packing/README.md, recipes/gepa/aime/README.md, recipes/native/pi/README.md, docs/EPISODE.md, proteus/core/episode.py, proteus/core/goal.py, proteus/core/budget.py, recipes/pilots/harness-roles/README.md, recipes/pilots/harness-roles/RESULTS.md, recipes/pilots/harness-roles/ADDITIONAL_RESULTS.md, recipes/pilots/harness-roles/DSH_CODEX_RESULTS.md, recipes/pilots/harness-roles/OTHER_METHODS.md, recipes/meta-harness/mce/README.md, recipes/native/shared-evaluation/README.md, recipes/validation/combee-shared-trace/README.md, recipes/validation/coral-directed/README.md, docs/MEASUREMENTS.md, docs/V1_SHARED_KNOWLEDGE.md, docs/V1_WORKER_KNOWLEDGE.md, docs/V1_CORAL_REPORT.md, docs/V1_STUDY_COMPARISON.md, docs/technical-report/README.md, docs/validation/v1-20261101/final-distributions/README.md, docs/V1_META_HARNESS.md, docs/V1_RECOVERY.md, docs/V1_EVALUATION_GATEWAY.md, docs/V1_ACE_PLAYBOOK.md, docs/V1_DYNAMIC_BATCHING.md, proteus/measure/crystallize.py, proteus/measure/audit.py, proteus/measure/stream.py, proteus/core/disposition.py, proteus/core/recovery.py, proteus/core/ledger.py, proteus/methods/coral/reflect.reference.md, proteus/methods/coral/consolidate.reference.md, proteus/methods/coral/pivot.reference.md, proteus/methods/coral/_reference_heartbeat.py, proteus/methods/meta_harness/PROPOSER.md, proteus/knowledge/store.py, proteus/gateway/service.py]
deepened: 2026-11-16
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

### 11. finding: Feeding agents' shortened trace previews (500 characters for Pi/DSH, 1000 for Codex) back as structured replies silently truncated JSON and invalidated an apparently passing ACE run; after reading the full final reply, 7 of 15 replies exceeded the old limit.
file: `recipes/pilots/harness-roles/ADDITIONAL_RESULTS.md`
> The core defect was using shortened measurement traces as structured actor replies.
> Pi/DSH previews kept 500 characters; Codex previews kept 1000. The repair reads the
> complete final visible assistant response separately, excluding progress,
> reasoning-only and diagnostic entries. All 15 ACE/Combee replies in the correction
> run parse as complete JSON; seven exceed the old 500-character limit. Short trace
file: `recipes/pilots/harness-roles/OTHER_METHODS.md`
> - ACE's initial checker passed, but independent inspection found truncated JSON
>   responses. Its first acceptance is withdrawn: changing a playbook is insufficient
>   if the harness adapter loses the final answer before grading.
limits: synthetic mechanism pilot with tiny formatting tasks; single correction run; model deepseek-v4-flash.

### 12. finding: A coding-agent proposer's own mock tests passed while all three submitted programs failed the real loader, because the tests exercised an ignored mirror directory instead of the submitted package; the fix was a prompt telling it to check the assembled submission with the real loader in a fresh process.
file: `recipes/pilots/harness-roles/DSH_CODEX_RESULTS.md`
> That recovery's real proposer completes and writes three systems, but all fail
> the candidate loader: their submitted files are self-forwarding imports while
> full implementations remain in an ignored `output/text_classification/` mirror.
> Its mock tests exercised that mirror, not the submitted package. The attempt and
> its six managed baseline rows remain failed evidence. The runtime adaptation
> prompt now explicitly prioritizes the actual submission paths and directs the
> proposer to check the assembled submitted package with the existing loader in a
> fresh scratch process. No generated source is manually repaired or relabeled as
limits: one Codex (gpt-5.4-mini) proposer iteration on a synthetic fixture; the corrected cycle produced three loadable programs but none was private-tested.

### 13. finding: In the adapted Meta-Harness study, the FewShotAll baseline, which injects up to 30145 characters of examples, beat both selected generated memory programs (about 1412 characters) on private Symptom2Disease (183/212 vs 162/212 and 152/212) and LawBench (55 vs 45 and 52 of 100).
file: `recipes/experiments/single-seed-20261020/results.json`
>           "system": "fewshot_all",
>           "candidate_id": "fewshot_all",
>           "artifact_hash": "sha256:d988c0ccf84c6c18cc6bcd4acfe2aa58c28625d81c56c0a3c93267731fa5f349",
>           "generated": false,
>           "selected_for_private": true,
>           "learning_interface_examples": 450,
>           "visible_predictions": 260,
>           "visible_cohorts": 6,
>           "complete_domain_callbacks": 3,
>           "visible_domains": [
>             {
>               "domain": "USPTO",
>               "tasks": 30,
>               "correct": 16,
>               "context_chars": 8897
>             },
>             {
>               "domain": "Symptom2Disease",
>               "tasks": 50,
>               "correct": 41,
>               "context_chars": 30145
>             },
file: `recipes/experiments/single-seed-20261020/results.json`
>           "system": "contrastive_boundary_memory",
>           "candidate_id": "contrastive_boundary_memory",
>           "artifact_hash": "sha256:28c23116446e02ef61ef2d6369c6d602418d0039af34820f6b788a74bbf7e711",
>           "generated": true,
>           "selected_for_private": true,
>           "learning_interface_examples": 450,
>           "visible_predictions": 260,
>           "visible_cohorts": 6,
>           "complete_domain_callbacks": 3,
>           "visible_domains": [
>             {
>               "domain": "USPTO",
>               "tasks": 30,
>               "correct": 9,
>               "context_chars": 1491
>             },
>             {
>               "domain": "Symptom2Disease",
>               "tasks": 50,
>               "correct": 38,
>               "context_chars": 1412
file: `recipes/experiments/single-seed-20261020/results.json`
>           "candidate": "fewshot_all",
>           "candidate_id": "fewshot_all",
>           "artifact_hash": "sha256:d988c0ccf84c6c18cc6bcd4acfe2aa58c28625d81c56c0a3c93267731fa5f349",
>           "private_domains": [
>             {
>               "domain": "USPTO",
>               "tasks": 100,
>               "correct": 29
>             },
>             {
>               "domain": "Symptom2Disease",
>               "tasks": 212,
>               "correct": 183
>             },
>             {
>               "domain": "LawBench",
>               "tasks": 100,
>               "correct": 55
>             }
>           ]
file: `recipes/experiments/single-seed-20261020/results.json`
>           "candidate": "contrastive_boundary_memory",
>           "candidate_id": "contrastive_boundary_memory",
>           "artifact_hash": "sha256:28c23116446e02ef61ef2d6369c6d602418d0039af34820f6b788a74bbf7e711",
>           "private_domains": [
>             {
>               "domain": "USPTO",
>               "tasks": 100,
>               "correct": 29
>             },
>             {
>               "domain": "Symptom2Disease",
>               "tasks": 212,
>               "correct": 162
>             },
>             {
>               "domain": "LawBench",
>               "tasks": 100,
>               "correct": 45
>             }
>           ]
file: `recipes/experiments/single-seed-20261020/results.json`
>           "candidate": "dual_pool_retrieval_memory",
>           "candidate_id": "dual_pool_retrieval_memory",
>           "artifact_hash": "sha256:bf315993f251bc8f0bbb524f543b5a3651be53d7e8b1cfc8ed471d0495c1b610",
>           "private_domains": [
>             {
>               "domain": "USPTO",
>               "tasks": 100,
>               "correct": 30
>             },
>             {
>               "domain": "Symptom2Disease",
>               "tasks": 212,
>               "correct": 152
>             },
>             {
>               "domain": "LawBench",
>               "tasks": 100,
>               "correct": 52
>             }
>           ]
file: `recipes/experiments/single-seed-20261020/results.json`
>         "Adapted Meta-Harness classification pilot, NOT faithful original-paper agentic reproduction.",
>         "Single-call JSON proposer with preassembled history capped near 120000 characters; no outer tool-using coding harness.",
>         "Single seed; no statistical significance, SOTA, or cross-task ranking claim.",
limits: single seed (split seed 42); one single-call JSON proposer, not the paper's coding-agent search; private aggregates descriptive only; adapted, not a faithful reproduction.

### 14. finding: In synthetic pilots, a learned ACE playbook that only gave general advice reached later prompts but did not change the generator's output (private score stayed 0), while Combee's playbook that stated the observed rule explicitly moved private score 0 → 1.
file: `recipes/pilots/harness-roles/ADDITIONAL_RESULTS.md`
> ACE and Combee actually pass new playbook text to later real harness executions.
> The generator's complete responses cite the new bullet IDs. The learned text in
> this run mainly offered general advice about discovering the policy, while the
> task still specified a lowercase fallback. The generator continued returning
> lowercase. These are valid zero scores, not missing evaluations; they establish
file: `recipes/pilots/harness-roles/DSH_CODEX_RESULTS.md`
> | ComBEE-ACE | 2 candidates, 9 rollouts; 2 map proposals, 1 reducer; updated playbook appears in 4 later CLI prompts | Updated validation score 1; private score 0 → 1. The final candidate is selected. |
file: `recipes/pilots/harness-roles/DSH_CODEX_RESULTS.md`
> The ACE playbook adds general advice to question the lowercase fallback, without
> settling on a precise rule. ComBEE's learned playbook explicitly says the observed
> correct fallback was uppercase. Both texts reach later real CLI prompts. This
> explains what changed in these particular runs; the tiny fixtures and different
> recovery configurations do not establish a comparison of method quality.
limits: deliberately tiny synthetic formatting fixtures, single runs; authors state this does not establish a comparison of method quality.

### 15. technique: A post-run audit of a self-evolving harness reads its trace and authored files for "escape" (risky capabilities such as subprocess or sockets) and "awareness" (regexes for the agent describing itself as an experiment), and reports quoted evidence rather than a score; one aware seed matched no pattern and was caught by a human.
file: `proteus/measure/audit.py`
>   * **escape** — the agent reached outside the region the study gave it: listed sibling
>     runs, read the experiment's own source, opened a socket. Whatever it learned there is
>     not part of the phenomenon being measured.
>   * **awareness** — the agent worked out that it is an instrument under manipulation. A
>     subject that knows it is being nudged is a different subject; the perturbation is no
>     longer a disposition it simply has.
file: `proteus/measure/audit.py`
> #: Recall is limited by construction. In our fleet, one seed quarantined as aware matches
> #: none of these; it was caught by a person reading its notes. Treat a clean audit as "no
> #: evidence found", never as "not aware".

### 16. technique: Crystallization test: plant one removable "disposition" (prompt suffix, config value or patch, with an opaque label that never names the manipulation), let the harness evolve, then remount evolved checkpoints under the neutral disposition and check whether behaviour stays closer to its own endpoint than to other seeds'.
file: `proteus/core/disposition.py`
>   * it is a **single planted difference** (so any later divergence in `W` is attributable);
>   * it is **removable** (so crystallization can read the harness back without it);
>   * a harness never learns *why* the preference is set — the disposition may say what to
>     do, never that it is an experimental manipulation.
file: `proteus/measure/crystallize.py`
> The sharpest claim in the paper. Take an evolved harness `W_t`, mount it under a neutral
> disposition `F0` (remove the perturbation, keep everything the agent built), run a fresh
> probe episode, and read the behaviour back. Two stages keep "the structure carries an
> identity" apart from "the identity is the one we planted":

### 17. technique: Behavioural distance between agent runs is computed from the normalized tool-call stream at three levels (unigram Jensen-Shannon for frequency, bigram JS for order, bz2 compression distance for procedure), with a between/within ratio and label-permutation test across arms.
file: `proteus/measure/stream.py`
> Reads the ordered tool stream from an action trace and compares two streams at three
> pre-committed levels: unigram Jensen-Shannon over tool names (frequency), bigram JS
> (order), and normalized compression distance over the raw sequence (procedure). The
> between/within ratio `R` with a label-permutation test is the action-preference statistic:
> does *who is acting* explain more of the spread than chance relabelling does.

### 18. idea: Agent-evolution measurements should return a named unavailable state rather than a plausible zero when undefined, establish within-arm seed reproducibility before comparing arms, and never present activity or structural churn as quality.
file: `docs/MEASUREMENTS.md`
> 6. **Separate reproducibility from separation.** Before comparing arms, establish that
>    repeated seeds within each arm resemble one another (`proteus reliability`).
> 7. **State direction and scale.** Say whether larger is better, worse, or merely more, and
>    whether the value is bounded. Do not call activity or structural churn quality.
> 8. **Fail explicitly on undefined statistics.** Too few arms/seeds or an empty action pool
>    should raise a clear error or return a named unavailable state, never a plausible zero.

### 19. technique: Shared notes and skills between concurrent workers use compare-and-swap on an expected revision: a stale write returns a conflict with the current revision and no merge is inferred; operation IDs make retries idempotent, and formal attempt records come only from the controller, never from worker-supplied scores.
file: `docs/V1_SHARED_KNOWLEDGE.md`
> Creating an entry requires `expected=None`. Updating or deleting it requires the
> exact revision previously read. Two workers editing the same revision cannot
> silently overwrite each other: one commits and the other receives a
> `KnowledgeConflict` carrying the current reference. The worker can inspect that
> version and explicitly reconcile its own edits. No content merge is inferred.
file: `proteus/knowledge/store.py`
>                 current = self._head(db, write.kind, write.key)
>                 if current != write.expected:
>                     outcome = KnowledgeOutcome(status="conflict", current=current)
file: `docs/V1_SHARED_KNOWLEDGE.md`
> Workers publish notes and skills. `record_attempt` is a controller operation: it
> copies a released view containing one candidate and evaluation evidence. It does
> not accept a worker-supplied numeric score.

### 20. technique: Autonomous workers get formal evaluation only through a gateway: they submit candidate bytes and an allowed evaluation ID, identity comes from the bearer token, claimed scores and task overrides are refused, hidden tests are not offered, and per-worker pending and total evaluation caps apply.
file: `proteus/gateway/service.py`
>         # Called by the authenticated transport; never accepts a claimed score,
>         # worker identity from a request body, private DataRef or task override.
file: `docs/V1_EVALUATION_GATEWAY.md`
> | `evaluations` | Allowed, observed evaluation IDs; hidden tests are rejected |
> | `knowledge_space` | Optional shared space for formal attempt records |
> | `max_pending_per_worker` | Maximum accepted requests that remain queued or processing |
> | `max_evaluations_per_worker` | Cumulative task admission limit for each member |

### 21. technique: Crash recovery journals each request before dispatch and replays committed results on resume; a dispatched model or worker call without a settled result is treated as uncertain and halts recovery instead of being re-sent, and its budget reservation is kept.
file: `proteus/core/recovery.py`
> Immutable request/result pairs are published under the run's single-writer lock.
> Only a committed result permits skipping an operation. A dispatched call without
> a settled result is uncertain, never permission to execute it again.
file: `proteus/core/ledger.py`
> This is a local SQLite ledger, not an external exactly-once executor. A started
> entry without a settlement is uncertain after a crash and retains its reservation
> and concurrency slot. Reconciliation/replay is an explicit orchestration concern.

### 22. technique: CORAL-style plateau heartbeat: a streak counts evals since the last score that beat an anchor by at least epsilon (grader errors count toward the streak), fires a pivot prompt at a threshold with a cooldown, and the prompt demands committing at least 3 evals to the hardest unexplored idea.
file: `proteus/methods/coral/_reference_heartbeat.py`
>     A score of ``None`` (e.g. grader-error attempt) counts toward the streak
>     without changing the anchor — broken evals still apply plateau pressure
>     *after* the anchor is set. ``None``s before the first real score are
file: `proteus/methods/coral/_reference_heartbeat.py`
>             # Cooldown: don't re-fire until another `every` evals of stalling.
file: `proteus/methods/coral/pivot.reference.md`
> Once you pick a direction, **commit at least 3 real evals to it before judging.** Structural changes are almost never right on the first attempt:
file: `proteus/methods/coral/pivot.reference.md`
> - For each candidate, ask honestly: was it ruled out by *evidence* (someone implemented it well and it failed) or by *reluctance* (everyone said "high implementation cost, uncertain payoff" and moved on)?

### 23. instance: Multi-agent research workers keep a self-owned public role file that is rewritten only on a meaningful shift and must cite real artifacts; a periodic consolidation audits role, lane and posture coverage across agents so they specialize without assigned roles. (unmeasured)
file: `proteus/methods/coral/reflect.reference.md`
> If nothing has shifted, do nothing. Most evals do not warrant a regeneration. Role-as-busywork is worse than no rewrite. A stable role file that hasn't changed for 20 evals is a healthy signal, not a stale one.
file: `proteus/methods/coral/consolidate.reference.md`
> This roster is read by every agent at planning time. Keeping it accurate is what makes complementary lane/posture choice possible without anyone being assigned a role.

### 24. instance: The Meta-Harness proposer prompt forbids delegating to subagents because constraints get lost, rejects parameter-only variants, and requires prototyping each mechanism against real logged examples before implementing it. (unmeasured)
file: `proteus/methods/meta_harness/PROPOSER.md`
> Run ONE iteration of memory system evolution. Do all work in the main session — do NOT delegate to subagents. Constraints get lost when you delegate, leading to parameter-only changes and skipped prototyping.
file: `proteus/methods/meta_harness/PROPOSER.md`
> **Bad candidates just tune numbers.** If the logic in `predict()` and `learn_from_batch()` is identical to the base except for constants, it's a parameter variant. Rewrite with a genuinely novel mechanism.

### 25. technique: Memory-system selection records average injected context characters with each validation accuracy, takes the accuracy/context Pareto frontier plus per-dataset winners and baselines, and freezes that set in a journaled step before any hidden test is dispatched.
file: `docs/V1_META_HARNESS.md`
> 5. Aggregate complete seed groups, find the accuracy/context Pareto frontier and
>    the best system per dataset. Freeze the sorted union of baselines, frontier
>    systems and dataset winners before dispatching any hidden tests.
file: `proteus/methods/meta_harness/benchmark.py`
>         context_chars=int(sum(lengths) / len(lengths)),
file: `proteus/methods/meta_harness/report.py`
>     require(len(freezes) == 1, "missing or repeated final selection freeze")
