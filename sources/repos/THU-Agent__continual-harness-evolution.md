---
repo: THU-Agent__continual-harness-evolution
url: https://github.com/THU-Agent/continual-harness-evolution
commit: bb84e4a68fe0b51d7420ef4413c5061f4f074c04
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, agentic-harness-engineering/README.md, agentic-harness-engineering/evolve.py, agentic-harness-engineering/configs/mini_swe/workspace_policy.yaml, agentic-harness-engineering/configs/mini_swe/evaluation_lock.yaml, agentic-harness-engineering/agents/evolve_agent/mini_swe_evolve_prompt.md, agentic-harness-engineering/agents/evolve_agent/evolve_agent.yaml, agentic-harness-engineering/agents/evolve_agent/compact_prompt.md, agentic-harness-engineering/agents/evolve_agent/middleware/long_tool_output.py, agentic-harness-engineering/agents/evolve_agent/middleware/round_and_token_reminder.py, agentic-harness-engineering/agents/evolve_agent/middleware/ralph_loop.py, mini-swe-agent-seed/src/minisweagent/models/host_guard.py, meta-harness/reference_examples/mini_swe_harbor/README.md, meta-harness/reference_examples/mini_swe_harbor/meta_harness.py, agentic-harness-engineering/agents/evolve_agent/evolve_prompt.md, agentic-harness-engineering/skills/agentic-harness-engineering/SKILL.md, agentic-harness-engineering/skills/agentic-harness-engineering/references/HARNESS.md, meta-harness/README.md, meta-harness/ONBOARDING.md, meta-harness/reference_examples/terminal_bench_2/README.md, meta-harness/reference_examples/text_classification/README.md, meta-harness/reference_examples/text_classification/memory_system.py, meta-harness/reference_examples/terminal_bench_2/anthropic_caching.py, meta-harness/experimental/harbor_meta_harness/README.md, meta-harness/experimental/harbor_meta_harness/controller.py, meta-harness/reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md, meta-harness/reference_examples/terminal_bench_2/.claude/skills/meta-harness-terminal-bench-2/SKILL.md, meta-harness/reference_examples/mini_swe_harbor/.claude/skills/meta-harness-mini-swe-harbor/SKILL.md, agentic-harness-engineering/agents/code_agent_simple/systemprompt.md, agentic-harness-engineering/agents/code_agent_simple/LongTermMEMORY.md, agentic-harness-engineering/agents/code_agent_simple/ShortTermMEMORY.md, agentic-harness-engineering/agents/code_agent_simple/README.md, agentic-harness-engineering/agents/code_agent_simple/code_agent.yaml, agentic-harness-engineering/agents/explore_agent/source_agent/prompt.md, agentic-harness-engineering/agents/explore_agent/run.py, agentic-harness-engineering/agents/evolve_agent/middleware/llm_failover.py, agentic-harness-engineering/agents/evolve_agent/tools/recall_sub_agent_tool.py, agentic-harness-engineering/agents/evolve_agent/tools/llm_friendly.py, agentic-harness-engineering/agents/evolve_agent/middleware/environment_info.py, agentic-harness-engineering/trace_converter.py, meta-harness/reference_examples/text_classification/meta_harness.py, meta-harness/reference_examples/text_classification/benchmark.py, meta-harness/reference_examples/text_classification/config.yaml, mini-swe-agent-seed/src/minisweagent/config/mini.yaml, meta-harness/experimental/harbor_meta_harness/agents/inspect_validate.py, meta-harness/experimental/harbor_meta_harness/agents/baseline.py, meta-harness/experimental/harbor_meta_harness/agents/meta_harness.py]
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

### 12. instance: The Meta-Harness memory-system proposer is told that parameter variants are the usual failure: a candidate whose predict and learn logic differs from its base only in constants must be rewritten with a new mechanism (unmeasured).
file: `meta-harness/reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md`
> The most common failure mode is creating systems that are just parameter variants of existing ones. Check `evolution_summary.jsonl` for what's been tried — parameter sweeps (pool sizes, retrieval counts, context budgets, similarity metrics) almost always regress or tie.
file: `meta-harness/reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md`
> **Bad candidates just tune numbers.** If the logic in `predict()` and `learn_from_batch()` is identical to the base except for constants, it's a parameter variant. Rewrite with a genuinely novel mechanism.

### 13. instance: Two proposer setups disagree on delegation: the memory-system proposer must do all work in the main session because constraints get lost in delegation, while the Terminal-Bench 2 proposer runs one analysis subagent and one implementation subagent (unmeasured).
file: `meta-harness/reference_examples/text_classification/.claude/skills/meta-harness/SKILL.md`
> Run ONE iteration of memory system evolution. Do all work in the main session — do NOT delegate to subagents. Constraints get lost when you delegate, leading to parameter-only changes and skipped prototyping.
file: `meta-harness/reference_examples/terminal_bench_2/.claude/skills/meta-harness-terminal-bench-2/SKILL.md`
> ### Step 1: Analyze (1 subagent)

### 14. instance: Anti-overfitting test for harness edits: no task names in code or prompts, one mechanism per candidate, and a rule is general enough only if it would help a human developer on many unfamiliar tasks (unmeasured).
file: `meta-harness/reference_examples/terminal_bench_2/.claude/skills/meta-harness-terminal-bench-2/SKILL.md`
> - **General guidance is OK.** Rules like "back up files before opening them with tools that modify on read" are fine -- they happen to help specific tasks but apply broadly. The test: would this advice be useful to a human developer working on MANY unfamiliar tasks?
file: `meta-harness/reference_examples/terminal_bench_2/.claude/skills/meta-harness-terminal-bench-2/SKILL.md`
> - One mechanism per candidate. Each candidate tests exactly one hypothesis. If you're tempted to add "and also..." -- that's a second candidate.

### 15. technique: Leakage gate for generated harnesses: the trusted controller rejects any candidate source containing a universal denylist (tests, verifier, solution, task.toml) or per-task forbidden strings before scoring, and never imports candidate code itself.
file: `meta-harness/experimental/harbor_meta_harness/controller.py`
> UNIVERSAL_FORBIDDEN = (
>     "/tests",
>     "test_outputs",
>     "verifier",
>     "/solution",
>     "task.toml",
> )
file: `meta-harness/experimental/harbor_meta_harness/controller.py`
>     lowered = source.lower()
>     for item in forbidden:
>         if item.lower() in lowered:
>             return f"forbidden benchmark reference: {item}"
file: `meta-harness/experimental/harbor_meta_harness/README.md`
> It is never imported by the long-lived outer Harbor agent or controller.

### 16. technique: Scarce evaluation as a budgeted tool: the outer harness-improving agent gets an evaluate_harness tool limited to eval_budget calls (8 per collection suite), told to prefer local checks, with every result appended to a frozen history.
file: `meta-harness/experimental/harbor_meta_harness/agents/meta_harness.py`
>                     "Use the terminal to inspect and edit it. evaluate_harness is scarce: "
>                     "each call validates then scores the current file on a hidden task suite. "
>                     "Prefer more turns, inspect/validate prompting, and local checks. "
file: `meta-harness/experimental/harbor_meta_harness/agents/meta_harness.py`
>         if state.remaining == 0:
>             return state, {
>                 "error": "evaluation budget exhausted",
file: `meta-harness/experimental/harbor_meta_harness/README.md`
> Each collection suite uses `eval_budget = 8`; CodePDE and TB2 Easy also set `child_timeout_sec`.

### 17. finding: Harbor Meta-Harness pilot with gpt-5.4-nano as child model: seed to best observed suite score went 0.0 to 0.5 on TB2 Easy (4 tasks), 0.0 to 0.7 on HumanEvalFix lite (10 tasks), 0.0 to at least 0.75 on CodePDE (4 tasks).
file: `meta-harness/experimental/harbor_meta_harness/README.md`
> The following probe scores came from local runs with `openai/gpt-5.4-nano`.
> They are exploratory results from the same tasks used during optimization.
file: `meta-harness/experimental/harbor_meta_harness/README.md`
> | `suites/tb2-easy.toml` | TB2 Easy | 4 | 0.0 → 0.5 |
> | `suites/humanevalfix-lite.toml` | HumanEvalFix lite | 10 | 0.0 → 0.7 |
> | `suites/codepde.toml` | CodePDE (no `cns1d`) | 4 | 0.0 → ≥0.75; child timeout 900s |
limits: exploratory probe runs; scores are on the same tasks used during optimization (no held-out set); 4, 10 and 4 tasks; one child model.

### 18. finding: On the pilot's handmade three-task suite, a one-turn "solve with the terminal" harness scores 0, while a 6-turn harness that inspects inputs and runs a local validation before stopping can score 1 on all three.
file: `meta-harness/experimental/harbor_meta_harness/README.md`
> The starting harness uses one terminal turn.
> It scores 0 on the default handmade suite.
> An inspect-and-validate harness can score 1 on all three tasks.
file: `meta-harness/experimental/harbor_meta_harness/agents/inspect_validate.py`
> Run a local validation command against the artifact before you stop.
> Do not claim completion until the required output file exists."""
>     max_turns = 6
limits: three handmade tasks; "can score" with no trial count stated; child model per suite config (default openai/gpt-5.4-nano).

### 19. technique: Selection uses validation results only; the held-out test is run once at an explicit finalization step that then permanently blocks further evolution under that run name (the authors note this is operational isolation, not access control).
file: `meta-harness/reference_examples/text_classification/meta_harness.py`
> Validation-only during evolution. Test evaluation requires explicit finalization.
file: `meta-harness/reference_examples/text_classification/meta_harness.py`
>             f"ERROR: run '{run_name}' is finalized; use a new --run-name to continue evolution"
file: `meta-harness/reference_examples/text_classification/README.md`
> Finalization permanently blocks more evolution under that run name. The test
> data is included in this public repository, so this is operational isolation,
> not access control.

### 20. technique: Memory-system candidates are ranked on a Pareto frontier of accuracy versus injected context length, where each system reports the characters it actually injects per query rather than its stored state.
file: `meta-harness/reference_examples/text_classification/benchmark.py`
>     """Compute Pareto frontier for (name, accuracy, ctx_tokens).
>
>     A point is Pareto-optimal if no other point is at least as accurate and no
>     more expensive, with at least one strict improvement.
file: `meta-harness/reference_examples/text_classification/memory_system.py`
>         """Return the character length of context actually injected per query.
>
>         Override in subclasses where the injected context differs from stored state
>         (e.g., fewshot memories that store all examples but only inject N).

### 21. finding: MCE reference results (Qwen3.5-27B): on Symptom2Disease few-shot N=64 scores 79.7 using 17455 average context chars, ACE 77.8 using 202968 and MCE 83.0 using 114028; on LawBench ACE 29.0 beats MCE 23.0; on USPTO ACE 16.0, MCE 14.0.
file: `meta-harness/reference_examples/text_classification/benchmark.py`
> # Reference results from mce_reproduce (Qwen3.5-27B, 3 datasets)
> # Context chars are avg across LawBench, Symptom2Disease, USPTO
> MCE_REF_METHODS = [
>     ("No Context", 0),
>     ("Few-shot (N=4)", 1176),
>     ("Few-shot (N=16)", 4113),
>     ("Few-shot (N=64)", 17455),
>     ("ACE (9)", 202968),
>     ("MCE", 114028),
> ]
file: `meta-harness/reference_examples/text_classification/benchmark.py`
>     ("USPTO", "ACE (9)"): 16.0,
>     ("USPTO", "MCE"): 14.0,
file: `meta-harness/reference_examples/text_classification/benchmark.py`
>     ("Symptom2Disease", "Few-shot (N=64)"): 79.7,
>     ("Symptom2Disease", "ACE (9)"): 77.8,
>     ("Symptom2Disease", "MCE"): 83.0,
file: `meta-harness/reference_examples/text_classification/benchmark.py`
>     ("LawBench", "ACE (9)"): 29.0,
>     ("LawBench", "MCE"): 23.0,
limits: hardcoded reference values reproduced from MCE (mce_reproduce), not produced by this repo's runs; Qwen3.5-27B; 3 datasets; context chars are averaged across the three datasets, not per dataset; seeds or trials not stated.

### 22. technique: The evolver's read_file makes structured files context-sized: JSON, CSV, Parquet and similar are normalized with arrays cut to 10 items, dicts to 10 keys and long strings truncated with a remaining-count marker, depth reduced until under a byte budget, and tables sampled with a total-rows note.
file: `agentic-harness-engineering/agents/evolve_agent/tools/llm_friendly.py`
> LLM_FRIENDLY_MAX_ARRAY_LENGTH = int(os.getenv("LLM_FRIENDLY_MAX_ARRAY_LENGTH", 10))
> LLM_FRIENDLY_MAX_DICT_KEYS = int(os.getenv("LLM_FRIENDLY_MAX_DICT_KEYS", 10))
file: `agentic-harness-engineering/agents/evolve_agent/tools/llm_friendly.py`
>         # Iteratively reduce depth until size fits
>         while size > max_size_in_bytes and max_depth > 0:
file: `agentic-harness-engineering/agents/evolve_agent/tools/llm_friendly.py`
>                     return f"{obj[:LLM_FRIENDLY_MAX_STRING_LENGTH]}...{length - LLM_FRIENDLY_MAX_STRING_LENGTH} more characters"
file: `agentic-harness-engineering/agents/evolve_agent/tools/llm_friendly.py`
>                 content["note"] = f"This is a sample of the first {min(LLM_FRIENDLY_MAX_SAMPLE_ROWS, length)} rows. Total rows: {length}"

### 23. technique: One-shot environment probe: before the first model call a middleware runs cheap shell probes (OS, language runtimes, git, package managers, working directory listing) within a 5000 ms per-probe and 30000 ms total budget and injects the result as a framework message.
file: `agentic-harness-engineering/agents/evolve_agent/middleware/environment_info.py`
> Hooks into the before_model phase (one-shot).  On the very first model call
> it runs a set of lightweight shell probes through the sandbox, formats the
> results into a compact text block, and injects it as a FRAMEWORK message so
> the agent can skip manual environment discovery.
file: `agentic-harness-engineering/agents/evolve_agent/middleware/environment_info.py`
>         timeout_per_command_ms: int = 5000,
>         total_timeout_ms: int = 30000,

### 24. technique: Truncated-turn recovery: when the model's response hit the output token limit before producing a tool call, the error template tells it so and asks for a more concise reply ending in exactly one tool call, instead of a generic format error.
file: `mini-swe-agent-seed/src/minisweagent/config/mini.yaml`
>     {% if finish_reason is defined and (finish_reason == "length" or (finish_reason == "tool_calls" and not has_tool_calls)) -%}
>     Your previous response reached the output token limit (finish_reason={{ finish_reason }}) before you produced a tool call, so it was cut off. Respond more concisely and finish with exactly one bash tool call. If you need to think more, do so briefly.

### 25. technique: Before evolution, two explore sub-agents run in parallel (framework source and web research) and distill their findings into skill files for the evolver, which is assumed to have no framework knowledge; the source explorer must write its skill before iteration 20 and keep updating it.
file: `agentic-harness-engineering/agents/explore_agent/run.py`
> 并行运行两个 sub-agent（源码探索 + Web 调研），
> 将蒸馏后的知识写入 skill 文件，供 evolve agent 使用。
file: `agentic-harness-engineering/agents/explore_agent/source_agent/prompt.md`
> **The Evolution Agent has NO pre-existing NexAU framework knowledge.** Your output will be its **sole reference**. Focus on:
file: `agentic-harness-engineering/agents/explore_agent/source_agent/prompt.md`
> - You MUST call `write_file` for SKILL.md **before iteration 20**. No exceptions.

### 26. instance: The AHE evolver is barred from touching model configuration, on the stated grounds that LLM config changes cause broad, hard-to-diagnose regressions, and must read pre-built failure analyses before raw traces (unmeasured).
file: `agentic-harness-engineering/agents/evolve_agent/evolve_prompt.md`
> > **LLM Config Hands-Off Rule**: Do NOT modify `llm_config` fields. LLM config changes consistently cause broad, hard-to-diagnose regressions.
file: `agentic-harness-engineering/agents/evolve_agent/evolve_prompt.md`
> 4. Only fall back to reading raw `nexau_in_memory_tracer.cleaned.json` when analysis is missing or insufficient for a specific question — this should be rare

### 27. instance: A harness spec splits a harness into 7 orthogonal components, warns against putting long-term memory in system rules because it bloats every load, and says to start minimal and add components only when needed; the AHE seed agent registers a single shell tool (unmeasured).
file: `agentic-harness-engineering/skills/agentic-harness-engineering/references/HARNESS.md`
> ## 核心架构：7 个正交组件
file: `agentic-harness-engineering/skills/agentic-harness-engineering/references/HARNESS.md`
> - ❌ 把长期记忆塞进 System Rules（每次加载都膨胀上下文）
file: `agentic-harness-engineering/skills/agentic-harness-engineering/references/HARNESS.md`
> 其他组件（Middleware、Skills、Sub-Agents、Long-Term Memory）应**在需要时才添加**。AHE 论文证明：从最小化状态开始演化的效果最好——所有改进都是"挣来的"，不是"预设的"。
file: `agentic-harness-engineering/agents/code_agent_simple/code_agent.yaml`
>   - name: run_shell_command

### 28. idea: Automated harness search pays off when tasks are long-horizon and repeated, the base model is fixed, and a measurable evaluation loop exists; it is a poor fit when the gain must come from the model or there is no stable evaluation.
file: `meta-harness/ONBOARDING.md`
> - The task is long-horizon or multi-step, so harness choices matter.
> - There are repeated tasks or episodes, not just one-off bespoke workflows.
> - The base model is fixed, and the main opportunity is better retrieval, memory, context construction, planning, or tool-use scaffolding.
file: `meta-harness/ONBOARDING.md`
> Meta-Harness is usually a poor fit when most of the gain would need to come from changing the base model or when solving a task that has no stable evaluation loop.

### 29. finding: One Meta-Harness Terminal-Bench 2 search iteration (89 tasks x 2 trials, Opus 4.6, concurrency 50) takes about 4-6 hours and roughly $500; many failures at high concurrency are API-throughput timeouts, not reasoning failures.
file: `meta-harness/reference_examples/terminal_bench_2/README.md`
> With Opus 4.6 and a high-tier API key, the default 89x2 search run at concurrency `50` takes about 4-6 hours and costs roughly $500 _per iteration_. The recommended bring-up path is `extract-elf`, then `hard`, then the full default run.
file: `meta-harness/reference_examples/terminal_bench_2/README.md`
> - Many failures at higher concurrency are timeout failures caused by insufficient API throughput, not necessarily reasoning failures.
limits: depends on Anthropic API tier and on sharing the API key with other projects, as the README states; no counts of timeout failures given.

### 30. technique: Model-provider failover middleware: on 500, 502 or 503 (or listed exception types) it tries fallback providers in order, and a circuit breaker skips the primary for 60 s after 3 consecutive failures.
file: `agentic-harness-engineering/agents/evolve_agent/middleware/llm_failover.py`
>     status_codes: list[int] = field(default_factory=lambda: [500, 502, 503])
file: `agentic-harness-engineering/agents/evolve_agent/middleware/llm_failover.py`
>     failure_threshold: int = 3
>     recovery_timeout_seconds: float = 60.0

### 31. technique: The Terminal-Bench 2 baseline marks the most recent 3 messages with ephemeral cache_control for Anthropic models, so the growing conversation prefix is served from prompt cache.
file: `meta-harness/reference_examples/terminal_bench_2/anthropic_caching.py`
>     # Add cache_control to the most recent 3 messages
>     for n in range(len(cached_messages)):
>         if n >= len(cached_messages) - 3:
