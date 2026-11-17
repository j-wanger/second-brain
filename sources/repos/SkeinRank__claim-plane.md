---
repo: SkeinRank__claim-plane
url: https://github.com/SkeinRank/claim-plane
commit: 82676e587d77731aa784b447a8ce4392a5b84304
studied: 2026-11-16
files_read: [README.md, docs/DESIGN_RATIONALE.md, docs/BENCHMARK.md, docs/GUARANTEES.md, papers/README.md, papers/claim-plane-2026/README.md, papers/claim-plane-confirmatory-2026/README.md, experiments/cooperbench/README.md, experiments/cooperbench/paper_6pair/reference_summary.json, experiments/cooperbench/planner_v1/engine.py, src/claim_plane/coordination/context.py, src/claim_plane/connectors/codex_guard.py, src/claim_plane/swarm/scheduler.py, src/claim_plane/swarm/budget.py, src/claim_plane/swarm/verification.py, src/claim_plane/core/impact.py]
---
A coordination layer for parallel coding agents: each worker declares a ChangeIntent (files, symbols, regions) before writing, a deterministic model-free admission step runs work in parallel, ordered, serialized or denied, and the actual diff is checked against the granted authority afterwards. It ships two preprints' reproduction harnesses on CooperBench.

## Items

### 1. idea: Keep the LLM out of coordination: agents plan probabilistically, but write authority between parallel agents is decided by a local deterministic, model-free check, not agent-to-agent negotiation or a supervisor model
file: `README.md`
> Parallel coding agents are easy to launch and hard to coordinate. Two agents can produce changes
> that are locally valid but incompatible when combined. A common answer is to let agents communicate
> or place another model in the loop as a supervisor. That adds model calls, latency, and another
> probabilistic decision-maker to the critical path.
>
> Claim Plane separates **probabilistic planning** from **deterministic authority**.
file: `README.md`
> The coordination decision itself is local and model-free: it does not consume LLM tokens, and
> identical authority inputs produce the same decision. Agents do not need an agent-to-agent
> communication layer for admission.

### 2. finding: On 30 CooperBench pairs x 3 seeds x 4 arms (360 runs), static pre-write admission raised pair pass from 23.3% to 50.0% (+26.7 pp, CI 9.6 to 60.0) and integration success 65.6% to 96.7%, mostly by serializing 96.7% of executions
file: `README.md`
> **30 frozen CooperBench feature pairs × 3 coder seeds × 4 arms = 360 completed executions**.
> Planner declarations were generated once and frozen across arms and seeds.
>
> | Arm | Pair pass | Integration success | Executions serialized |
> |---|---:|---:|---:|
> | Unconstrained parallel | 23.3% | 65.6% | 0% |
> | **Static admission** | **50.0%** | **96.7%** | 96.7% |
> | Dynamic admission | 22.2% | — | 66.7% conflict / 13.3% clean |
>
> Static admission improved pair pass by **+26.7 percentage points** with a paired task-cluster
> bootstrap 95% CI of **9.6 to 60.0**. On conflict-labeled pairs, pair pass increased from
> **6.7% to 60.0%**.
file: `README.md`
> The important limitation is equally explicit: static admission recovered reliability largely by
> serializing work. Dynamic admission was more selective but exposed scope-undercoverage failures.
> The published study therefore establishes a reliability result, **not a wall-clock speedup claim**.
file: `experiments/cooperbench/README.md`
> The planner follows the oracle-localized context condition disclosed in the paper:
> gold feature data identifies relevant current-source regions, while the model receives
> the current repository contents rather than the gold implementation.
limits: 30 pairs (15 conflict, 15 clean), 3 coder seeds, frozen planner declarations; oracle-localized planner context; the gain comes largely from serialization, no wall-clock speedup claimed; the always-serial arm's numbers are not given in the README; preprint (arXiv:2608.00947).

### 3. finding: Preliminary six-pair check: pair pass was 2/6 unconstrained parallel, 6/6 static admission, 3/6 dynamic admission (7 promotions, 2 undeclared blocks), 4/6 always-serial
file: `experiments/cooperbench/paper_6pair/reference_summary.json`
>   "claim-plane-dynamic": {
>     "initial_serialized": 3,
>     "integration_success": 4,
>     "n": 6,
>     "pair_pass": 3,
>     "promotions": 7,
>     "undeclared_blocks": 2
>   },
file: `experiments/cooperbench/paper_6pair/reference_summary.json`
>   "parallel": {
>     "initial_serialized": 0,
>     "integration_success": 3,
>     "n": 6,
>     "pair_pass": 2,
file: `experiments/cooperbench/paper_6pair/reference_summary.json`
>   "claim-plane-static": {
>     "initial_serialized": 6,
>     "integration_success": 6,
>     "n": 6,
>     "pair_pass": 6,
file: `experiments/cooperbench/paper_6pair/reference_summary.json`
>   "always-serial": {
>     "initial_serialized": 6,
>     "integration_success": 6,
>     "n": 6,
>     "pair_pass": 4,
file: `papers/README.md`
> The paper reports a preliminary six-pair CooperBench mechanism check.
limits: preliminary; n=6 pairs, single coder seed 101; oracle-localized context; API calls physically sequential, so the parallel arm is a logical topology; live model APIs may drift, counts are a regression reference.

### 4. technique: A PreToolUse hook classifies each agent tool call (read-only, patch, shell mutation, test feedback) and denies writes outside the admitted intent; opaque shell and unknown or MCP tools fail closed, with a model-visible denial reason
file: `src/claim_plane/connectors/codex_guard.py`
> This module is intentionally conservative.  It understands the built-in apply-patch
> mutation format, a small set of direct file-mutating shell commands, and a bounded set
> of read-only shell commands.  Opaque shell execution and unknown hook-emitting tools
> fail closed because their repository effects cannot be proven from the hook input.
file: `src/claim_plane/connectors/codex_guard.py`
>     # MCP and new tool handlers are intentionally not assumed read-only.  Tool hook
>     # coverage changes over time, so unknown surfaces must be explicitly classified
>     # before they receive repository mutation authority.
>     return "unknown_tool", ()
file: `src/claim_plane/connectors/codex_guard.py`
>             "permissionDecision": "deny",
>             "permissionDecisionReason": _human_denial_reason(

### 5. technique: Verify what the agent actually changed, not what it declared: parse the integrated commit's zero-context diff and flag every changed path outside the admitted scope as an undeclared change
file: `src/claim_plane/swarm/verification.py`
>     patch = _git(root, "show", "--format=", "--no-color", "--unified=0", commit, "--")
file: `src/claim_plane/swarm/verification.py`
>                 VerificationFinding(
>                     "undeclared_change",
>                     (
>                         f"Integrated path {path!r} is outside the admitted "
>                         "work-item scope."
>                     ),
file: `docs/DESIGN_RATIONALE.md`
> Declared line regions are only plans. The verifier must compare the plan with observed edits. Claim Plane parses zero-context Git hunks and checks that every changed region remains inside the admitted bounds.

### 6. technique: Each worker gets a machine-built context pack: its permissions, concept-bound contracts, canonical terminology, dependency status (active, stale, missing) and fixed worker rules such as requesting an amendment before widening scope
file: `src/claim_plane/coordination/context.py`
> """Bounded, machine-generated context packs for worker agents."""
file: `src/claim_plane/coordination/context.py`
>         "worker_rules": [
>             "Do not mutate undeclared resources.",
>             "Do not leave declared bounded regions.",
>             "Use canonical terminology and concept-bound contracts.",
>             "Request an intent amendment before expanding the write surface or changing a contract.",
>             "Stop when the intent becomes stale; refresh premises and re-admit before continuing.",
>         ],

### 7. technique: When worker slots free up, dispatch runnable work by descending downstream dependency-chain height, ties broken by topological rank, capped by the budget policy's max active workers
file: `src/claim_plane/swarm/scheduler.py`
>     Shared admission may add serialization dependencies beyond the declared work graph.
>     Scheduling those effective dependencies by descending downstream height prioritizes
>     work that can release the longest remaining dependency chain while preserving the
>     original topological rank as the deterministic tie-breaker.
file: `src/claim_plane/swarm/scheduler.py`
>     available = max(0, session.budget_policy.workers.max_active - active_workers)
>     dispatchable = tuple(
>         sorted(
>             candidates,
>             key=lambda work_id: (-critical_path_height[work_id], rank[work_id]),
>         )[:available]

### 8. technique: The planner cannot raise its own limits: worker, retry, token, cost and wall-time budgets are normalized into a fingerprinted policy object that the scheduler enforces without asking the model
file: `src/claim_plane/swarm/budget.py`
> The planner may propose decomposition, but it cannot grant itself unbounded worker,
> retry, token, cost, or wall-time capacity.  This module normalizes a conservative
> policy into a deterministic protocol object that later schedulers and runners can
> enforce without consulting the model.

### 9. technique: The planner's uncertainty calibration step may only pick from candidate scope regions that deterministic repository analysis produced; it cannot invent paths or ranges
file: `experiments/cooperbench/README.md`
> The calibration
> step can only select bounded candidates produced by deterministic repository analysis;
> it cannot invent additional paths or ranges.
file: `experiments/cooperbench/planner_v1/engine.py`
>         candidates = build_uncertainty_candidates_v2(tree, feature_text, primary_plan)
>         prompt_candidates = _calibration_v2_candidate_prompt_payload(candidates)

### 10. instance: When a producer changes a premise, mark consumers stale and propagate staleness transitively so only the affected dependency frontier is repaired, not all work (unmeasured)
file: `docs/DESIGN_RATIONALE.md`
> Long-running agents should not be forced into one global serial queue. When a producer changes a premise, Claim Plane filters the direct invalidation by resource. Once a consumer is stale, its own outputs are no longer trustworthy, so stale state propagates transitively. The planner or worker repairs the affected dependency frontier instead of restarting unrelated work.

### 11. instance: Verification freezes the worker's tree into an immutable commit and patch, runs acceptance read-only in a detached worktree, and integrates only the hashed bytes that were verified, closing the time-of-check/time-of-use gap (unmeasured)
file: `docs/DESIGN_RATIONALE.md`
> A mutable worktree creates a time-of-check/time-of-use gap: a manifest can be collected, an acceptance command can change files, and a later `git diff` can integrate bytes that were never verified.
