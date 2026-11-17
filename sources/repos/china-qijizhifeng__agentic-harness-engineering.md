---
repo: china-qijizhifeng__agentic-harness-engineering
url: https://github.com/china-qijizhifeng/agentic-harness-engineering
commit: 182ea06e578df7b1d503eca537503c1e4c5a8a58
studied: 2026-11-16
files_read: [README.md, README_zh.md, configs/base.yaml, configs/experiments/exp-simple-code-gpt54-wo-adb.yaml, evolve.py, agents/evolve_agent/evolve_prompt.md, agents/evolve_agent/evolve_agent.yaml, agents/evolve_agent/middleware/long_tool_output.py, agents/evolve_agent/middleware/round_and_token_reminder.py, agents/evolve_agent/middleware/context_compaction/compact_stratigies/compact_tool_result.py, agents/evolve_agent/middleware/context_compaction/compact_stratigies/user_model_full_trace_adaptive.py, agents/code_agent_simple/tool_descriptions/run_shell_command.tool.yaml, experiments/evolved_harness/README.md, experiments/evolved_harness/code_agent.yaml, experiments/evolved_harness/systemprompt.md, experiments/evolved_harness/LongTermMEMORY.md, experiments/evolved_harness/middleware/execution_risk_hints.py, experiments/evolved_harness/tools/shell_tools/run_shell_command.py, experiments/evolved_harness/tool_descriptions/run_shell_command.tool.yaml, skills/agentic-harness-engineering/SKILL.md, skills/agentic-harness-engineering/references/docs/rollback-strategy.md]
---
AHE is a research framework that holds a coding agent's model fixed and lets a meta-agent (Evolve Agent) iteratively rewrite the agent's harness (system prompt, tool descriptions and implementations, middleware, skills, sub-agents, long-term memory) in an evaluate, analyze, improve loop on Terminal-Bench 2, using LLM-distilled trace analyses as evidence. The repo ships the loop, the meta-agent, and one evolved harness.

## Items

### 1. finding: Ten evaluate-analyze-improve harness-evolution iterations lift Terminal-Bench 2 pass@1 from 69.7% to 77.0% on GPT-5.4, above hand-written Codex harness (71.9%); frozen harness transfers to SWE-bench-verified and four other base models.
file: `README.md`
> Across ten `evaluate → analyze → improve` iterations, **AHE (Agentic Harness Engineering)** lifts Terminal-Bench 2 pass@1 from **69.7% to 77.0%** on GPT-5.4, surpasses the hand-written Codex (71.9%) and the self-evolving ACE and TF-GRPO baselines, and produces a frozen harness that transfers without re-evolution to SWE-bench-verified and to four alternate base models, indicating that the evolved components encode general engineering experience rather than benchmark-specific tuning.
file: `configs/base.yaml`
> k: 2                                  # 每个 task 的 rollout 次数
limits: Numbers are README summaries of the arXiv paper; the repo text gives no trial count or variance for the 69.7/77.0 figures. Default config runs k=2 rollouts per task. Transfer results are only shown as figures, not numbers. The repo ships a "wo-adb" ablation config but no ablation numbers in text.

### 2. finding: AHE on GPT-5.5 scored 84.7% on the Terminal-Bench 2.0 leaderboard, ranked #3 as of 2026-05-15.
file: `README.md`
> - **[2026-05-14]** 🏆 AHE (on GPT-5.5) ranked **#3** on the [Terminal-Bench 2.0 leaderboard](https://www.tbench.ai/leaderboard/terminal-bench/2.0) with **84.7%** — ranking as of 2026-05-15
limits: Leaderboard submission; no setup, rollout count or comparison harness on the same model stated in the repo.

### 3. idea: Treat harness edits as falsifiable hypotheses: every change must name its failure evidence, root cause, targeted fix and predicted task flips/risks, so the next evaluation can confirm or refute it.
file: `agents/evolve_agent/evolve_prompt.md`
> **Every change must be traceable to specific failure evidence.** Do not make changes based on intuition, speculation, or "best practices" alone.
>
> **Before making any change, you must have:**
> 1. **Failure evidence** — which tasks failed, and what specifically went wrong (from analysis reports or traces)
> 2. **Root cause** — why it failed, not just what failed
> 3. **Targeted fix** — a change that directly addresses the root cause
> 4. **Predicted impact** — which tasks this should fix, and which tasks might be at risk

### 4. technique: Per-change automatic attribution: each change in change_manifest.json lists predicted_fixes and risk_tasks; after next eval, code intersects them with fail→pass and pass→fail sets and labels the change EFFECTIVE, PARTIALLY_EFFECTIVE, MIXED, INEFFECTIVE or HARMFUL, fed back to the meta-agent as rollback guidance.
file: `evolve.py`
> actually_fixed = [t for t in predicted if t in flipped_set]
>         still_failed = [t for t in predicted if t not in flipped_set]
>         risk_realized = [t for t in risks if t in regressed_set]
file: `evolve.py`
> if n_risk_hit > 0 and n_fixed == 0:
>             verdict = "HARMFUL"
>         elif n_risk_hit > 0 and n_fixed > 0:
>             verdict = "MIXED"
>         elif n_fixed == n_predicted and n_predicted > 0:
>             verdict = "EFFECTIVE"
>         elif n_fixed > 0:
>             verdict = "PARTIALLY_EFFECTIVE"
>         else:
>             verdict = "INEFFECTIVE"
file: `evolve.py`
> lines.append(f"You must use this report to decide whether to rollback previous changes. HARMFUL and INEFFECTIVE changes should be prioritized for rollback.")

### 5. idea: If a failure class persists across iterations despite fixes at one harness level (e.g. prompt rules), roll back and re-fix it at a different component level (middleware, tool implementation) rather than adding more of the same.
file: `agents/evolve_agent/evolve_prompt.md`
> **Anti-pattern:** If the same failure class persists across 2+ iterations despite fixes at one component level, that level may be the wrong choice. Rollback the ineffective change and re-approach from a different component level.
file: `agents/evolve_agent/evolve_prompt.md`
> - **ROLLBACK + PIVOT** — not working at this component level. Rollback the change, then re-approach the same failure pattern from a **different component level** (e.g., a prompt rule that keeps failing → replace with middleware or a new tool)

### 6. technique: Optimize on distilled traces, not scores: an LLM debugger (adb) turns per-task raw traces (>10M tokens per iteration) into an overview plus per-task detail reports that the meta-agent must read first, with raw traces only as drill-down.
file: `README.md`
> *Agent Debugger* compresses each iteration's raw traces (routinely >10M tokens) into layered reports:
>
> - `analysis/overview.md` — cross-task root-cause summary
> - `analysis/detail/{task}.md` — per-task deep analysis
file: `configs/base.yaml`
> agent_debugger:
>   enabled: true
>   max_concurrent: 16            # 并行 adb ask 进程数（1 个 task = 1 个进程，含该 task 所有 rollout 轨迹）
>   max_tasks: 90                  # 最多分析几个 task（debug 优先，summary 排后）
file: `agents/evolve_agent/evolve_prompt.md`
> 4. Only fall back to reading raw `nexau_in_memory_tracer.cleaned.json` when analysis is missing or insufficient for a specific question — this should be rare

### 7. technique: Post-validation publish guard (evolved): after a shell command described as a final/evaluator check exits 0, the tool records protected files and roots; later deletes, rewrites, generator reruns or git-history edits on them are blocked with exit code 90.
file: `experiments/evolved_harness/tools/shell_tools/run_shell_command.py`
> if exit_code != 0 or not description or not FINAL_CHECK_RE.search(description):
>         return None
file: `experiments/evolved_harness/tools/shell_tools/run_shell_command.py`
> if _command_is_dangerous_git_meta_op(command):
>         reason = "mutate git history or repository metadata after publish state"
file: `experiments/evolved_harness/tools/shell_tools/run_shell_command.py`
> "duration_ms": 0,
>         "exit_code": 90,
>         "error": {
>             "message": warning,
>             "type": "POST_SUCCESS_STATE_GUARD",

### 8. technique: Evolved after-tool middleware detects recurring failure patterns (same error signature twice, repeated failed dependency probes, long steps) and appends targeted "Execution note" hints to the tool output, at most 2 per call, each note at most once per run.
file: `experiments/evolved_harness/middleware/execution_risk_hints.py`
> if state["same_error_repeats"] >= 2:
>             candidates.append(
>                 (
>                     60,
>                     "retry",
>                     "The same error family just repeated. Stop retrying the same command pattern; inspect the contract/path/tool signature once, then switch strategy.",
file: `experiments/evolved_harness/middleware/execution_risk_hints.py`
> for _, key, note in sorted(candidates, reverse=True):
>             if state["emitted"].get(key):
>                 continue
>             state["emitted"][key] = 1
>             notes.append(note)
>             if len(notes) >= self.max_notes_per_call:
>                 break
file: `experiments/evolved_harness/middleware/execution_risk_hints.py`
> max_notes_per_call: int = 2,

### 9. instance: The harness the meta-agent evolved concentrates almost entirely on verifying against the evaluator's literal contract and freezing state once a check passes, not on new capabilities (unmeasured).
file: `experiments/evolved_harness/LongTermMEMORY.md`
> - Exact contract surfaces matter more than equivalent substitutes: if the evaluator names a literal public path, socket, artifact filename, or API signature, final validation must hit that exact surface.
> - Once an evaluator-style end-to-end check passes, freeze the published state. Cleanup should be narrowly bounded; do not rerun live generators, reset webroots/repos, or rewrite git history after success unless new failing evidence demands it.
file: `experiments/evolved_harness/systemprompt.md`
> - For constrained DSL/config/script outputs, validate the final file from disk line-by-line or token-by-token against the contract’s literal allowlist; do not reuse the same regex or generator that produced the file as the validator.

### 10. technique: Meta-agent long tool outputs over 10000 chars are cut to head/tail (50/30 lines or 5000/5000 chars) with the full text written to a temp file and a pointer left for read_file.
file: `agents/evolve_agent/middleware/long_tool_output.py`
> 2. Writes the **full** output to a temporary file under ``temp_dir`` via the
>    Sandbox API (``sandbox.write_file``).  This ensures the file is written to
>    the correct environment regardless of whether the agent runs locally or
>    inside a remote sandbox (e.g. E2B).
> 3. Replaces the original tool output with the truncated version plus a
>    human-/LLM-readable note pointing to the temp file so the model can
>    ``read_file`` it if needed.
file: `agents/evolve_agent/evolve_agent.yaml`
> max_output_chars: 10000
>       head_lines: 50
>       tail_lines: 30
>       head_chars: 5000
>       tail_chars: 5000

### 11. technique: Meta-agent context compaction triggers at 0.75 of 220000 tokens and replaces tool results older than the last 10 iterations with a stub, keeping all user/assistant messages in full.
file: `agents/evolve_agent/evolve_agent.yaml`
> max_context_tokens: 220000
>       auto_compact: true
>       threshold: 0.75
>       compaction_strategy: "tool_result_compaction"
>       keep_iterations: 10
file: `agents/evolve_agent/middleware/context_compaction/compact_stratigies/compact_tool_result.py`
> 2. All user/assistant/framework messages (in full)
>     3. Tool results in the last N iterations (in full, controlled by keep_iterations)
>     4. Older tool results with compacted content: "Tool call result has been compacted"

### 12. technique: Best-of-N harness evolution: N parallel meta-agents each get a mandatory strategy constraint (structural code changes vs guidance/prompt changes), all variants are evaluated, the best is adopted, and the next iteration sees the cross-variant comparison.
file: `configs/base.yaml`
> best_of_n:
>   enabled: false
>   n: 2
>   strategy_hints:
>     - "You MUST focus on STRUCTURAL changes: middleware, tool implementations, or sub-agents. Do NOT modify system prompt or skill content this iteration."
>     - "You MUST focus on GUIDANCE changes: system prompt rules, skill packages, tool descriptions, or LongTermMEMORY. Do NOT create or modify middleware Python files this iteration."
file: `evolve.py`
> winner_idx = select_variant_winner(valid_variants, base_stats=stats)

### 13. instance: The meta-agent is barred from touching model/LLM config, on the stated observation that such changes cause broad, hard-to-diagnose regressions; it may only edit the harness workspace (unmeasured).
file: `agents/evolve_agent/evolve_prompt.md`
> > **LLM Config Hands-Off Rule**: Do NOT modify `llm_config` fields. LLM config changes consistently cause broad, hard-to-diagnose regressions.
