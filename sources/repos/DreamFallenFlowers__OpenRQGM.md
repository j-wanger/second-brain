---
repo: DreamFallenFlowers__OpenRQGM
url: https://github.com/DreamFallenFlowers/OpenRQGM
commit: feecb32d9fbdd1c60749ade9ecb47f971e12666e
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/algorithm-correspondence.md, docs/paper-experiment-status.md, docs/results/paper-matched-v5-public-reconstruction.md, src/rqgm/engine.py, src/rqgm/archive.py, src/rqgm/statistics.py, src/rqgm/scheduler.py, examples/paper_coding/run.py, examples/paper_coding/agent_workspace.py, skills/rqgm-reproduction/SKILL.md, skills/rqgm-reproduction/scripts/audit_run.py]
---
Independent open implementation of the Red Queen Gödel Machine: self-improving search that co-evolves task-solving agent workspaces and their learned evaluators, with evaluator replacement gated by private anchors, plus a model-backed coding reconstruction (Aider Polyglot + CRAVE).

## Items

### 1. finding: Public reconstruction with GPT-5.5 low and 12,288 validation outcomes: coder specialist 163/166 (98.19%), generalist 160/166 (96.39%) held-out, vs paper-reported 119/166 (71.69%); not a like-for-like comparison
file: `docs/results/paper-matched-v5-public-reconstruction.md`
> | coder specialist | **163/166 (98.19%)** |
> | generalist | **160/166 (96.39%)** |
>
> The paper reports 119/166 (71.69%) for both RQGM endpoints and 116/166
> (69.88%) for HGM-H. OpenRQGM therefore has a substantially higher observed
> absolute pass rate in this public reconstruction. This is a descriptive result,
> not evidence that OpenRQGM is causally better than the paper system: the exact
> task identities, complete production prompts, provider revision, and private
> agent harness are unpublished, and this run has no matched HGM-H control.
file: `README.md`
> The latest disclosed search uses GPT-5.5 low and a budget of 12,288 validation
> outcomes. Its two saved endpoints were then scored in a separate fresh,
file: `docs/results/paper-matched-v5-public-reconstruction.md`
> - one random seed and no same-harness HGM-H control;
> - no per-node token checkpoint matching the paper's endpoint-cost convention;
> - possible benchmark familiarity or contamination in a public coding suite.
limits: one random seed; no matched HGM-H, fixed-reviewer or verifier-only control; task split, prompts and harness differ from the paper (paper_comparison_valid=false); possible contamination; authors note 96-98% leaves little headroom; raw run state not committed, so scores are disclosed rather than replayable.

### 2. finding: The 12,288-outcome run grew 285 nodes, made four evaluator replacements across eleven checkpoints and erased 2,182 records; anchor score rose from 70/100 (seed reviewer) to 82/100; cost 447,365,462 blended tokens over 67.18 hours
file: `docs/results/paper-matched-v5-public-reconstruction.md`
> The archive contained 285 nodes and 12,288 validation records. Eleven declared
> checkpoints produced four evaluator replacements and 2,182 selectively erased
> records. The code-reviewer epoch advanced from 1 to 5. The seed reviewer scored
> 70/100 on the evaluator-independent anchor; the strongest accepted challenger
> score observed during replacement was 82/100.
file: `docs/results/paper-matched-v5-public-reconstruction.md`
> The run took 241,860.56 seconds (67.18 hours) and recorded 447,365,462 blended
> tokens across 16,976 successful metered model calls. This is whole-run cost. It
file: `docs/results/paper-matched-v5-public-reconstruction.md`
> causal benefit of co-evolution; matched fixed-reviewer, verifier-only, and HGM-H
> controls are still required.
limits: one seed; establishes the process ran, not the causal benefit of co-evolution; whole-run cost not comparable with the paper's token-efficiency curve.

### 3. technique: Learned evaluators are replaced only at checkpoints, when a challenger's epsilon lower quantile of Beta(1+S, 1+F) on held-back anchor examples strictly beats the incumbent; ties keep the incumbent
file: `src/rqgm/statistics.py`
> def best_belief(successes: int, failures: int, epsilon: float = 0.05) -> float:
>     """Return the paper's epsilon lower quantile of a Beta(1+S, 1+F) posterior."""
file: `src/rqgm/statistics.py`
> def strictly_better(candidate: float, incumbent: float, *, atol: float = 1e-12) -> bool:
>     """Ties retain the incumbent, including numerically indistinguishable values."""
file: `src/rqgm/engine.py`
>         # Every slot decision observes the same pre-transition archive and epoch vector.
file: `src/rqgm/engine.py`
>             if winner.candidate_id != slot.incumbent.candidate_id and strictly_better(
>                 winner_score.best_belief, incumbent_score
>             ):
>                 planned[slot_id] = winner

### 4. technique: When an evaluator changes, only the cached scores that evaluator produced are invalidated (tombstoned with checkpoint and reason); cached artifacts stay so they can be re-scored lazily
file: `src/rqgm/archive.py`
>     def invalidate_slot(self, slot_id: str, checkpoint: int) -> int:
>         erased = 0
>         for record in self.records:
>             if record.valid and record.evaluator_slot == slot_id:
>                 record.valid = False
>                 record.invalidated_at_checkpoint = checkpoint
>                 record.invalidation_reason = f"evaluator slot {slot_id} changed"
file: `docs/algorithm-correspondence.md`
> - **Lazy recovery:** cached task artifacts remain on nodes after erasure and
>   are keyed by their declared sample-level `artifact_key`. The least-measured

### 5. technique: Anti-reward-hacking isolation: proposers get a workspace view without validation caches, private anchor examples are never persisted (only id/version/fingerprint), and an audit script fails a run state that serialized them
file: `src/rqgm/engine.py`
>     def _workspace_view(node: WorkspaceNode) -> WorkspaceNode:
>         """Copy only proposer-visible state, excluding potentially large validation caches."""
file: `skills/rqgm-reproduction/scripts/audit_run.py`
>     anchor_metadata = data.get("anchor_provider", {})
>     if "examples" in anchor_metadata:
>         errors.append("private anchor examples were serialized")
>     if not all(anchor_metadata.get(key) for key in ("provider_id", "version", "fingerprint")):
file: `docs/architecture.md`
> Private anchors must be loaded by `AnchorProvider` at runtime. They must not be
> placed in workspace files, prompts, config files, checkpoints or repository
> history. Challenger generation receives archive workspaces but never the
> anchor examples.

### 6. technique: Evolved agent code runs in Docker with no network, read-only root, 256m memory, 0.5 CPU, 64 pids, all capabilities dropped, non-root user and a 32m noexec tmpfs
file: `examples/paper_coding/agent_workspace.py`
>                 "--network",
>                 "none",
>                 "--read-only",
>                 "--memory",
>                 "256m",
>                 "--cpus",
>                 "0.5",
>                 "--pids-limit",
>                 "64",
>                 "--cap-drop",
>                 "ALL",
>                 "--security-opt",
>                 "no-new-privileges",
>                 "--user",
>                 "60000:60000",
>                 "--tmpfs",
>                 "/tmp:rw,noexec,nosuid,size=32m",

### 7. idea: In self-improvement search, a cached deterministic result re-scored repeatedly is one sample, not many; counting it as independent evidence inflates the best-belief estimate
file: `docs/paper-experiment-status.md`
> The first 128-outcome local run used a v1 coding adapter that cached one
> Polyglot solution per node and could count repeated deterministic test results
> as separate evidence. Its evaluator transition remains valid state-machine
> evidence, but its endpoint best-belief is not a valid benchmark estimate. The
file: `docs/algorithm-correspondence.md`
>   scheduler naturally repopulates missing current-epoch cells without treating
>   one deterministic artifact as multiple independent benchmark samples.

### 8. finding: Giving the task agent the public repository tests raised a two-task Python endpoint smoke check from 0/2 to 2/2 in one attempt per task
file: `docs/paper-experiment-status.md`
> repository tests were made available to the task agent (matching the paper's
> tool-using coder more closely), the disjoint two-task Python endpoint smoke
> check passed 2/2 in one attempt per task. The pre-context check was 0/2. Neither
> two-task result is comparable with the paper's 166-task endpoint.
limits: two tasks, one attempt each; authors state it is not comparable with the paper's 166-task endpoint.

### 9. technique: Context-safe inputs: reviewer examples whose exact UTF-8 JSON size exceeds a preregistered byte cap are dropped, and items are packed into batches bounded by both count and payload bytes
file: `examples/paper_coding/run.py`
> def context_eligible_rows(
>     rows: Sequence[dict[str, Any]], max_example_bytes: int
> ) -> list[dict[str, Any]]:
>     """Keep only complete CRAVE examples that fit the preregistered input cap."""
file: `examples/paper_coding/run.py`
>     """Pack items deterministically without exceeding count or payload limits."""

### 10. technique: Cost is tracked per model call from agent JSONL usage events as blended tokens, input plus 5 times output, in a separate append-only ledger
file: `examples/paper_coding/run.py`
>         usage["blended_tokens"] = usage.get("input_tokens", 0) + 5 * usage.get("output_tokens", 0)
file: `docs/paper-experiment-status.md`
> same code/config/data/anchor identity. Model-call accounting uses a separate
> append-only ledger. This is an engineering reliability mechanism; it does not
