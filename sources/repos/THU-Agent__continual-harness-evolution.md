---
repo: THU-Agent__continual-harness-evolution
url: https://github.com/THU-Agent/continual-harness-evolution
commit: bb84e4a68fe0b51d7420ef4413c5061f4f074c04
studied: 2026-11-16
files_read: [README.md, agentic-harness-engineering/README.md, agentic-harness-engineering/evolve.py, agentic-harness-engineering/configs/mini_swe/workspace_policy.yaml, agentic-harness-engineering/configs/mini_swe/evaluation_lock.yaml, agentic-harness-engineering/agents/evolve_agent/mini_swe_evolve_prompt.md, agentic-harness-engineering/agents/evolve_agent/evolve_agent.yaml, agentic-harness-engineering/agents/evolve_agent/compact_prompt.md, agentic-harness-engineering/agents/evolve_agent/middleware/long_tool_output.py, agentic-harness-engineering/agents/evolve_agent/middleware/round_and_token_reminder.py, agentic-harness-engineering/agents/evolve_agent/middleware/ralph_loop.py, mini-swe-agent-seed/src/minisweagent/models/host_guard.py, meta-harness/reference_examples/mini_swe_harbor/README.md, meta-harness/reference_examples/mini_swe_harbor/meta_harness.py]
---
An empirical study of continual harness self-evolution: two automatic harness-evolution methods (AHE and Meta-Harness) evolve a Mini-SWE-Agent harness on one software task type, then continue on another, and the study measures how much the first capability is lost. It vendors both methods with a shared, locked evaluation setup.

## Items

### 1. finding: Injecting one harness conflict into the best SWE-bench harness: a verification conflict drops SWE-bench pass rate from 96.0% to 0.0%, a workflow conflict to 66.0% (agent time 245.5s to 821.5s), a budget strategy leaves 96.0% but raises time to 439.7s.
file: `README.md`
> | Best SWE-bench harness | 96.0 | 245.5 |
> | + Verification conflict | 0.0 (↓100%) | 415.7 (↑69%) |
> | + Workflow conflict | 66.0 (↓31%) | 821.5 (↑235%) |
> | + Budget strategy | 96.0 (↓0%) | 439.7 (↑79%) |
file: `README.md`
> Verification conflicts (e.g., a submission gate that rejects any change outside test files) can disable a previously solved task type entirely; workflow conflicts degrade both accuracy and efficiency; budget strategies mainly affect execution time.
file: `README.md`
> | Foundation model | DeepSeek-V4-Flash-0731 for both task execution and harness evolution, temperature 0 |
> | Rollouts | 2 per task per round; 250 steps and 30 min wall-clock per rollout |
limits: one harness (AHE's best SWE-bench harness), one injected conflict at a time; 50-task SWE-bench Verified split; DeepSeek-V4-Flash-0731 at temperature 0, 2 rollouts per task; authors note results may differ with the current Flash model.

### 2. finding: Continuing harness evolution on a second task type causes catastrophic forgetting on the first; from 520+ manually analysed trajectories, forgetting is driven mainly by verification, workflow and budget-strategy conflicts, and is much larger whenever test generation (SWT-bench) is involved.
file: `README.md`
> - Continuing evolution on a second task type causes **catastrophic forgetting** on the first.
> - From 520+ manually analyzed trajectories, forgetting is driven mainly by three kinds of harness-level conflicts: **verification**, **workflow**, and **budget strategy**.
file: `README.md`
> Forgetting is smaller between closely related tasks (SWE-bench ↔ FeatureBench, both of which modify source code) and much larger whenever SWT-bench (test generation) is involved.
file: `README.md`
> Forgetting is reported as the absolute drop Δ = Eval(H<sub>src</sub>, D<sub>src</sub>) − Eval(H<sub>cont</sub>, D<sub>src</sub>) and the relative drop ρ = Δ / Eval(H<sub>src</sub>, D<sub>src</sub>).
limits: per-direction numbers are only in figures (assets/combined_transfer_grouped_bars.png), not text; six transfer directions, 5 rounds of target evolution; splits of 50/50/30 tasks; DeepSeek-V4-Flash-0731, temperature 0; authors note results may differ with the current Flash model.

### 3. idea: A harness evolved for one task type encodes task-specific rules (verification gates, workflows, budgets) that can conflict with another task type; harness self-improvement needs a retention check on earlier task sets, not just the new target score.
file: `README.md`
> 4. Re-evaluate the intermediate harnesses on the **source** dataset to measure forgetting:

### 4. finding: AHE (vendored upstream): ten evaluate, analyze, improve iterations lift Terminal-Bench 2 pass@1 from 69.7% to 77.0% on GPT-5.4, above hand-written Codex at 71.9%.
file: `agentic-harness-engineering/README.md`
> Across ten `evaluate → analyze → improve` iterations, **AHE (Agentic Harness Engineering)** lifts Terminal-Bench 2 pass@1 from **69.7% to 77.0%** on GPT-5.4, surpasses the hand-written Codex (71.9%) and the self-evolving ACE and TF-GRPO baselines, and produces a frozen harness that transfers without re-evolution to SWE-bench-verified and to four alternate base models, indicating that the evolved components encode general engineering experience rather than benchmark-specific tuning.
limits: none stated in the README (details in the AHE paper); claim of the upstream AHE project, not of this study.

### 5. technique: Harness evolution with a locked evaluation: a policy lists evolvable paths (prompt yaml, agent control flow, model utils) and forbidden ones, an evaluation lock fixes model, sampling, step limit 250 and 1800 s wall time, and a git pre-commit hook runs the validator so the evolver cannot commit around it.
file: `agentic-harness-engineering/configs/mini_swe/workspace_policy.yaml`
> allowed_paths:
>   - src/minisweagent/agents/**
>   - src/minisweagent/config/mini.yaml
>   - src/minisweagent/models/utils/**
file: `agentic-harness-engineering/configs/mini_swe/evaluation_lock.yaml`
> agent:
>   step_limit: 250
>   cost_limit: 0.0
>   wall_time_limit_seconds: 1800
file: `agentic-harness-engineering/evolve.py`
>     hook_path = git_dir / "hooks" / "pre-commit"

### 6. technique: Evolved tool code runs under a host audit boundary: a Python audit hook raises on file, process, socket, env and shutil events, and a profile hook blocks calls into fixed model or host infrastructure modules, while the call is inside guarded_candidate_utility.
file: `mini-swe-agent-seed/src/minisweagent/models/host_guard.py`
> def _candidate_utility_audit_hook(event: str, args: tuple[Any, ...]) -> None:
>     if not getattr(_AUDIT_STATE, "depth", 0):
>         return
>     if any(event == prefix or event.startswith(prefix) for prefix in _BLOCKED_AUDIT_EVENTS):
>         raise PermissionError(f"candidate Mini utility attempted blocked host audit event: {event}")
file: `mini-swe-agent-seed/src/minisweagent/models/host_guard.py`
>     if module_name.startswith(("adapters.", "harbor.")):
>         raise PermissionError(f"candidate Mini utility attempted host infrastructure call: {module_name}.{frame.f_code.co_name}")

### 7. technique: Falsifiable harness edits: each change in a manifest must name predicted fixes and risk tasks; after the next evaluation the predictions are scored against actual flips and regressions and labelled EFFECTIVE, PARTIALLY_EFFECTIVE, MIXED, INEFFECTIVE or HARMFUL, with unattributed regressions listed.
file: `agentic-harness-engineering/evolve.py`
>         actually_fixed = [t for t in predicted if t in flipped_set]
>         still_failed = [t for t in predicted if t not in flipped_set]
>         risk_realized = [t for t in risks if t in regressed_set]
file: `agentic-harness-engineering/evolve.py`
>         if n_risk_hit > 0 and n_fixed == 0:
>             verdict = "HARMFUL"
>         elif n_risk_hit > 0 and n_fixed > 0:
>             verdict = "MIXED"
file: `agentic-harness-engineering/agents/evolve_agent/mini_swe_evolve_prompt.md`
> **Anti-pattern:** If the same failure class persists across 2+ iterations despite fixes at one component level, that level may be the wrong choice. Rollback the ineffective change and re-approach from a different component level.

### 8. technique: With k>1 rollouts, partial-pass tasks are treated as the most useful signal: the evolver compares passing and failing rollouts of the same task to make the winning strategy the default, and pass@k uses the Chen et al. unbiased estimator.
file: `agentic-harness-engineering/agents/evolve_agent/mini_swe_evolve_prompt.md`
> - **Partial-pass tasks** (some rollouts pass, some fail) are the most valuable. Compare the passing and failing rollouts of the *same task*, find the divergence point, and make the successful strategy the *reliable default*.
file: `agentic-harness-engineering/evolve.py`
>     """Chen et al. unbiased estimator for single-task pass@k.

### 9. technique: The evolver agent's long tool outputs over 10000 characters are cut to head and tail (50/30 lines or 5000/5000 chars) with the full text saved to a file; context is compacted at 0.75 of the token limit, keeping 10 iterations.
file: `agentic-harness-engineering/agents/evolve_agent/evolve_agent.yaml`
>   - import: middleware.long_tool_output:LongToolOutputMiddleware
>     params:
>       max_output_chars: 10000
>       head_lines: 50
>       tail_lines: 30
>       head_chars: 5000
>       tail_chars: 5000
file: `agentic-harness-engineering/agents/evolve_agent/evolve_agent.yaml`
>       threshold: 0.75
>       compaction_strategy: "tool_result_compaction"
>       keep_iterations: 10

### 10. technique: Meta-Harness keeps a per-task frontier (best candidate per task) plus an overall best by average pass rate, and only candidates whose full task by attempt matrix completed may update it.
file: `meta-harness/reference_examples/mini_swe_harbor/meta_harness.py`
>         for candidate_id, outcome in outcomes.items():
>             if not outcome.complete or outcome.score is None:
>                 continue
>             for task_name, pass_rate in outcome.per_task.items():
>                 current = float((frontier.get(task_name) or {}).get("pass_rate", -1))
>                 if pass_rate > current:
file: `meta-harness/reference_examples/mini_swe_harbor/README.md`
> - A score exists only when every declared `task × attempt` has one terminal
>   Harbor artifact. Missing, duplicate, cancelled, malformed, or unexpected
>   trials make the evaluation incomplete and cannot update the frontier.

### 11. instance: Removing a prompt-template shortcut from a benchmark: SWT-bench tasks were paraphrased because the identical instruction wrapper across tasks could act as a shortcut for an evolving harness (unmeasured).
file: `README.md`
> SWT-bench tasks differ from Harbor dataset commit `e39578f9f952caa51cd6c0de04f125254102994a` only in the paraphrased `instruction.md` wrapper (the original template is identical across tasks and could act as a shortcut).
