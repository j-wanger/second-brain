---
repo: pepealonso95__TDAD
url: https://github.com/pepealonso95/TDAD
commit: 73d1234d3fd02817bc58f1c03b434aca5027ea78
studied: 2026-11-16
files_read: [README.md, paper.tex, EXPERIMENTS.md, tdad/SKILL.md, tdad/src/tdad/analyzer/impact.py, claudecode_n_codex_swebench/utils/qwen_mini_interface.py, RESEARCH_SUMMARY.md, NEXT_STEPS.md, AGENTS.md, .claude/CLAUDE.md, claudecode_n_codex_swebench/exp010_repair_template.md, claudecode_n_codex_swebench/exp011_context.md, claudecode_n_codex_swebench/REGRESSION_ANALYSIS.md, claudecode_n_codex_swebench/GRAPHRAG_TDD_AGENT_GRAPH_FLOW.md, claudecode_n_codex_swebench/utils/qwen_mini_interface.py.exp013c_backup, claudecode_n_codex_swebench/analysis/first100_graph_regressed_vs_best_baseline.txt, claudecode_n_codex_swebench/analysis/first100_graph_only_wins.txt, tdad/references/IMPACT_STRATEGIES.md, tdad/eval/README.md]
deepened: 2026-11-16
---
Master's thesis repo (TDAD) testing whether TDD prompting and a code-test dependency graph reduce regressions by coding agents on SWE-bench Verified with small local Qwen models; includes the indexing/impact tool, an agent skill, the benchmark harness and a long experiment log.

## Items

### 1. finding: Giving the agent a code-to-test map cut pass-to-pass test failures from 562 to 155 (6.08% to 1.82% test-level regression) at a resolution cost of 31% to 29%, on 100 SWE-bench Verified instances with Qwen3-Coder 30B
file: `paper.tex`
> P2P Failures $\downarrow$  & 562            & 799            & \textbf{155} \\
> Test Regr.\ $\downarrow$   & 6.08\%         & 9.94\%         & \textbf{1.82\%} \\
file: `README.md`
> | Baseline (vanilla) | 31% (31/100) | 6.08% | 562 |
> | TDD Prompting | 31% (31/100) | 9.94% | 799 |
> | **GraphRAG + TDD** | **29% (29/100)** | **1.82%** | **155** |
file: `paper.tex`
> Resolution decreased modestly ($-2$~pp), driven by a higher empty-patch rate
> (26\% vs.\ 14\%); the agent abstained more often when the test map indicated
> risk.
file: `README.md`
> AI coding agents. We evaluate three approaches on SWE-bench Verified (100
> instances) using a local Qwen3-Coder 30B model: vanilla baseline, TDD prompt
file: `paper.tex`
> \item \textbf{Scale and statistical power.} 100~instances (Phase~1) and
>     25~instances (Phase~2) without formal significance tests.  The Phase~1
limits: 100 instances, no formal significance tests; two smaller local models only; configurations run sequentially not interleaved; instance-level regression rate (30.2% vs 33.3%) moves the other way because of different patch denominators.

### 2. finding: TDD workflow instructions alone raised test-level regressions from 6.08% to 9.94% (42% more P2P failures); authors attribute it to procedure crowding out repository context and more ambitious edits
file: `paper.tex`
> TDD prompting \emph{without} graph context increased regressions
> (6.08\%~$\to$~9.94\%), producing 42\% more P2P failures than
> vanilla.  Two factors explain this:
file: `paper.tex`
> The TDD prompt consumed context tokens with procedural instructions, pushing
> out repository context that the 30B model needed for accurate changes.
file: `paper.tex`
> models with longer context windows may not exhibit the same
> TDD-prompting paradox, as verbose instructions would consume a smaller
limits: 100 instances, Qwen3-Coder 30B Q4_K_M only; authors note frontier models with longer context may not show the paradox.

### 3. idea: For smaller models, surfacing the right facts (which tests are at risk) beats prescribing a workflow; prefer short, dense context over procedural completeness
file: `paper.tex`
> Tool designers
> for AI agents should prioritize \emph{information density} over
> \emph{procedural completeness}: short, factual context that fits within
> tight context windows outperforms verbose instructions that crowd out
> useful information.

### 4. finding: Shrinking the agent skill file from 107 to 20 lines raised resolution from 12% to 50% in an auto-improvement loop; over 15 iterations 4 changes were accepted, ending at 80% generation and 60% resolution
file: `paper.tex`
> The most impactful single change (iteration~1) was simplifying SKILL.md from
> 107~lines of detailed 9-phase TDD instructions to 20~lines of concise
> guidance: fix, grep, verify.  This alone quadrupled resolution (12\%~$\to$~50\%),
file: `paper.tex`
> Over 15~iterations (Table~\ref{tab:autoloop}), 4~changes were accepted (27\%
> rate).  Generation rose from 28\% to 80\% ($+52$~pp) and resolution from 12\%
> to 60\% ($+48$~pp), with 0\% regression throughout all iterations.
file: `paper.tex`
> evaluation set; overfitting to those instances cannot be ruled out.
limits: 10 instances per iteration on a fixed eval set; overfitting cannot be ruled out (authors cite a disjoint 25-instance Phase 2 as mitigation); Qwen3.5-35B-A3B, 4-bit.

### 5. instance: Self-improvement loop where a coding agent edits the tool, unit tests gate acceptance, benchmark regressions roll back, and the evaluator is checksummed and read-only to prevent gaming (unmeasured)
file: `paper.tex`
> Integrity safeguards prevent gaming: the evaluation script is checksummed
> (SHA-256) and set read-only, and 5~consecutive reverts trigger a mandatory
> restore to the best snapshot.

### 6. finding: Packaged as an agent skill with a different model and agent (OpenCode, Qwen3.5-35B-A3B), the test map raised resolution 24% to 32% and generation 40% to 68% on 25 instances
file: `paper.tex`
> Resolved          & 6/25 (24\%) & \textbf{8/25 (32\%)} & +8pp \\
> Generated         & 10/25 (40\%) & \textbf{17/25 (68\%)} & +28pp \\
file: `paper.tex`
> \textbf{Phase~2} (25~instances) uses \textbf{Qwen3.5-35B-A3B} (4-bit
file: `paper.tex`
> previously-empty instances were resolved with the TDAD skill, while two
> baseline resolutions were lost due to model non-determinism.
limits: 25 instances, no significance tests; two baseline resolutions were lost to model non-determinism; regression rate 0% in both arms so no regression effect measurable.

### 7. technique: Graph-based impact analysis is precomputed into a static `source: tests` text file; the agent just greps it and runs those tests before submitting, so no graph DB, MCP server or API is needed at runtime
file: `tdad/src/tdad/analyzer/impact.py`
> Writes to repo_dir/.tdad/test_map.txt so the AI agent can look up
>     impacted tests without needing the tdad CLI or Neo4j at runtime.
>     Supplements graph-based mappings with filename heuristics.
file: `tdad/SKILL.md`
> ```bash
> grep 'path/to/changed_file.py' .tdad/test_map.txt
> ```
file: `tdad/SKILL.md`
> - **Never submit a patch without running impacted tests first.**

### 8. technique: Impacted tests are scored by link type (direct 0.95, coverage 0.8, transitive 0.7, imports 0.5 in balanced mode) blended with link confidence, then selected in tiers (>=0.8, 0.5-0.8, <0.5) up to a cap
file: `tdad/src/tdad/analyzer/impact.py`
> "balanced": {
>         "direct": 0.95, "transitive": 0.7, "coverage": 0.8, "imports": 0.5,
>         "confidence_weight": 0.3, "line_boost_max": 0.2,
file: `tdad/src/tdad/analyzer/impact.py`
> """Select tests by confidence tiers: high >= 0.8, medium 0.5-0.8, low < 0.5."""

### 9. finding: Ollama's default ~2048-token context left almost no room after the system prompt and task; fixing context to 32768, temperature 0 and the finish-signal check took resolution from 0/10 to 3/10 and generation from 30% to 70%
file: `EXPERIMENTS.md`
> **The context window issue alone explains most failures**: the system prompt (~900 tokens) + instance template (~1500 tokens) nearly filled the 2048-token window, leaving almost nothing for actual code context and conversation history.
file: `EXPERIMENTS.md`
> | **Generation Rate** | 30% (3/10) | **70% (7/10)** | +133% |
> | **Resolution Rate** | 0% (0/10) | **30% (3/10)** | +∞ |
file: `EXPERIMENTS.md`
> - **Configuration**: Qwen3-Coder 30B (Q4_K_M) via Ollama + mini-swe-agent
>   - `temperature=0.0`, `max_tokens=8192`, `num_ctx=32768`
limits: 10 instances (first 10, all astropy); single run; one instance regressed from patch to empty, attributed to non-determinism.

### 10. finding: Context-management variants (pruning old turns to one-line summaries, observation masking, loop detection) all lowered resolution versus the unmanaged baseline: 30% vs 10%, 20% and 10% on the same 10 instances
file: `EXPERIMENTS.md`
> | **EXP-012d** | Vanilla (no context mgmt) | **30% (3/10)** | 13236, 13453, 14309 | 90 min |
> | EXP-013a | Aggressive pruning + new prompts | 10% (1/10) | 13579 | 59 min |
> | EXP-013c | Obs masking + trimmed prompts | 20% (2/10) | 13453, 14309 | 63 min |
> | EXP-013d | Obs masking + original prompts | 10% (1/10) | 14309 | 194 min |
file: `EXPERIMENTS.md`
> 6. **Context management adds overhead without benefit** — 194 min total (vs 90 min for 012d). The masking/pruning makes the model lose context of what it already tried.
file: `EXPERIMENTS.md`
> 3. **astropy-13236 is highly stochastic** — resolved only in 012d (59s), failed in all 013x variants (107+ min each time). The model's struggle with macOS `sed -i` syntax causes exploration spirals.
limits: 10 instances, single runs per variant; prompts also changed in 013a/013c (confounded with context management); authors call one instance "highly stochastic"; Qwen3-Coder 30B Q4_K_M.

### 11. technique: Every observation returned to the agent carries a step counter, a near-limit warning in the last 5 steps, and a reminder of the exact submit command
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py`
> <step>{{n_model_calls}}/{{step_limit}}</step>{% if n_model_calls >= step_limit - 5 %} <warning>You are almost out of steps. Submit now with: echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT</warning>{% endif %}
> <reminder>When done, submit with ONLY this command (no other commands): echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT</reminder>

### 12. idea: Coding-agent benchmarks should report regression rate alongside resolution, e.g. net score = resolution - alpha * regression with alpha > 1, since a fix that breaks other tests can have negative value
file: `paper.tex`
> A simple composite metric could capture both dimensions:
> $\text{net score} = \text{resolution rate} - \alpha \cdot
> \text{regression rate}$, where $\alpha > 1$ reflects the asymmetric
> cost of regressions versus missed fixes.

### 13. finding: Telling the model to write tests first put tests in 2 of 64 patches (3.1%); when the harness enforced TDD with graph-selected tests, all 95 non-empty patches had tests and generation rose from 64% to 95%, on 100 SWE-bench Verified instances
file: `EXPERIMENTS.md`
> | **Generation Rate** | 65.0% (65/100) | 64.0% (64/100) | -1.0% |
> | **Avg Patch Size** | 59,206 chars | 59,978 chars | +772 |
> | **Patches with Tests** | 0 (0%) | 2 (3.1%) | +2 |
file: `EXPERIMENTS.md`
> - Only **2 out of 64** patches included test files (3.1%)
file: `EXPERIMENTS.md`
> 2. **100% Test Coverage in Patches** - All 95 non-empty patches include test files
>    - EXP-008 (prompt-only TDD) achieved only 3.1% test inclusion
file: `EXPERIMENTS.md`
> | EXP-007: Baseline | 65% | 23% | No TDD |
> | EXP-008: Prompt TDD | 64% | 20% | "Please write tests" |
> | **EXP-009: GraphRAG TDD** | **95%** | **100%** | Enforced by system |
limits: generation only, no Docker resolution measured; Qwen single-shot and a different GraphRAG pipeline, so enforcement is confounded with architecture; the same file's summary table gives 23% and 20% test inclusion for baseline and prompt TDD, inconsistent with 0% and 3.1%.

### 14. finding: Pruning that stripped the agent's old reasoning but kept tool outputs failed both test instances (0/2), turning a previously resolved instance into a patch with 590 pass-to-pass regressions; the authors conclude reasoning is the signal and old outputs the noise
file: `EXPERIMENTS.md`
> - Tier 1 (soft prune): Strip THOUGHT reasoning from old assistant messages, keep observations intact
file: `EXPERIMENTS.md`
> | astropy-13236 | 721 chars, **RESOLVED** | 1041 chars, FAILED (590 P2P regressions) |
file: `RESEARCH_SUMMARY.md`
> | EXP-013b | Strip reasoning, keep observations | 0% (0/2) | -30pp | **Backwards** — reasoning is signal, not noise |
file: `EXPERIMENTS.md`
> **Conclusion:** We had it backwards. Agent reasoning is the signal; old tool output is the noise.
limits: 2 instances, single run; the authors call astropy-13236 highly stochastic elsewhere; Qwen3-Coder 30B Q4_K_M.

### 15. technique: Observation masking: past the last 4 turn pairs, old tool outputs are replaced by a one-line placeholder with line count and return code while the agent's reasoning stays; past 10 pairs the oldest pairs are removed and replaced by a command summary
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py.exp013c_backup`
>                     obs_window = 4   # keep last N observations in full
>                     max_pairs = 10   # hard limit before removal
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py.exp013c_backup`
>                                 msgs[i]["content"] = f"[Previous output omitted ({line_count} lines). Return code: {rc}]"
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py.exp013c_backup`
>                         summary_lines = [f"[Summary of {pairs_to_remove} removed steps]"]

### 16. technique: Loop warnings prepended to observations: the same command 3 times in the last 5, 4 consecutive find/grep/ls commands, or 2 import attempts in the last 3 commands each trigger a warning naming a different action
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py.exp013c_backup`
>                         last5 = command_history[-5:]
>                         for cmd in set(last5):
>                             if last5.count(cmd) >= 3:
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py.exp013c_backup`
>                                 f"<warning>You have run 4 consecutive `{base_cmds[0]}` commands. "
>                                 "Stop searching and try a different approach — read the files you found.</warning>"
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py.exp013c_backup`
>                         import_cmds = [c for c in command_history[-3:]
>                                        if "python3 -c" in c and "import " in c]
>                         if len(import_cmds) >= 2:

### 17. finding: Observation masking traded resolution for bounded runtime: 20% vs 30% resolved, but 80% vs 70% generation, 63 vs 90 minutes total and a worst instance of 6.5 vs 73 minutes, on the same 10 instances
file: `RESEARCH_SUMMARY.md`
> | Resolution | 30% (3/10) | 20% (2/10) |
> | Generation | 70% (7/10) | 80% (8/10) |
> | Total time | 90 min | 63 min |
> | Worst instance | 73 min (14182) | 6.5 min (13236) |
limits: 10 instances, single run each; 013c also trimmed prompts, so masking is confounded with prompt changes; masking with the original prompts (013d) took 194 min, so the runtime gain did not hold across variants.

### 18. finding: A pre-submission patch-quality gate cut instance-level regressions from 4/10 to 0/10 while resolution stayed at 1/10 and generation fell from 50% to 40%
file: `EXPERIMENTS.md`
> | Generation Rate | 50% (5/10) | 40% (4/10) | -10% |
> | Resolution Rate | 10% (1/10) | 10% (1/10) | No change |
> | Regressions | 4/10 (40%) | 0/10 (0%) | -40% (improvement) |
file: `EXPERIMENTS.md`
> - Quality enforcement prevents regressions but doesn't improve resolution
file: `claudecode_n_codex_swebench/exp010_repair_template.md`
> - **Sample Size**: 10 instances (9 regenerated + 1 kept from EXP-010)
limits: 10 instances, 9 regenerated and 1 carried over; 6/10 ended as empty patches, so fewer regressions partly reflects submitting nothing; authors note nondeterminism across runs.

### 19. technique: Patch-quality gate before submission: reject empty diffs, more than 3 files, deletions over 50 lines that exceed 5 times the additions, comment-only diffs, any line repeated 4+ times, and placeholder markers
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py`
>         if files_changed > 3:
>             fail_reasons.append(f"too_many_files:{files_changed}")
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py`
>         if removed_lines_count > 50 and added_lines_count > 0 and removed_lines_count > 5 * added_lines_count:
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py`
>             fail_reasons.append("comment_only_diff")
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py`
>         if duplicate_line_max_count >= 4:
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py`
>         placeholder_markers = ("TODO", "FIXME", "Placeholder", "NotImplementedError")

### 20. technique: Gated regression repair: after a non-empty patch the harness runs graph-selected impacted tests on a graph built once per instance, and starts a repair round only when the failure source is eligible, failures are present and the run is reliable; that round gets 1 retry
file: `claudecode_n_codex_swebench/GRAPHRAG_TDD_AGENT_GRAPH_FLOW.md`
> - the structural graph is built once per instance
> - the graph is not re-indexed after code edits
> - GraphRAG runs only on changed source files from a non-empty patch
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py`
>         continue_regression_fix = bool(
>             repair_source_eligible and regression_failures_present and regression_signal_reliable
>         )
file: `claudecode_n_codex_swebench/utils/qwen_mini_interface.py`
>                 "max_retries": 1,

### 21. instance: The experiment log is the agent's persistent memory: agent instructions require every change or benchmark run to be appended to a log with config, hypothesis, command and results, as new entries rather than edits (unmeasured)
file: `AGENTS.md`
> - Whenever a benchmark run is executed, record the run in `EXPERIMENTS.md` before finishing the task.
file: `AGENTS.md`
>   - Reasoning/hypothesis for the tweak
file: `.claude/CLAUDE.md`
> 4. **Make new logs at end of file for each new experiment instead of editing old ones.**

### 22. finding: A multi-turn Qwen agent loop hit server 500 errors at ~28K accumulated context and produced no usable rate; a single-shot rewrite (one call, fixed output format) reached 65% (65/100) patch generation on SWE-bench
file: `claudecode_n_codex_swebench/EXP009_SESSION_SUMMARY.md`
> - ⚠️ SWE-bench instances hit 500 errors at ~28K context (memory limit)
file: `claudecode_n_codex_swebench/EXP009_SESSION_SUMMARY.md`
> | Generation Rate | **65%** (65/100) |
file: `claudecode_n_codex_swebench/EXP009_SESSION_SUMMARY.md`
> | EXP-006 | Agent loop | N/A (500 errors) | Too much context accumulation |
> | EXP-007 | Single-shot | **65%** | Simple is better |
limits: generation rate only (patch produced), no resolution measured for either arm; the agent-loop failure is a local Ollama memory limit, not a measured rate; Qwen via local Ollama; single run.

### 23. finding: Scaling the qwen-mini (mini-swe-agent, local Qwen) baseline from 10 to 100 SWE-bench Verified instances gave 9/100 (9%) resolved and 42/100 generated, matching the ~10% seen at n=10
file: `claudecode_n_codex_swebench/exp011_context.md`
> | **Generation rate** | 42/100 (42%) |
> | **Resolution rate** | **9/100 (9%)** |
> | **Resolution among generated** | 9/42 (21%) |
file: `claudecode_n_codex_swebench/exp011_context.md`
> **Key finding**: 9% resolution at n=100 confirms the ~10% rate from n=10 experiments. This is the established qwen-mini baseline.
file: `claudecode_n_codex_swebench/exp011_context.md`
> | EXP-010 | qwen-mini baseline | 10 | 50% | 10% (1/10) | Done |
limits: Qwen3-Coder 30B via Ollama; single run at each size; the n=10 runs were all astropy instances while 8 of the 9 n=100 resolutions are django; generation rate differs (50% vs 42%); authors note nondeterminism across runs.

### 24. finding: Run back-to-back on one Claude Code subscription, the 50-instance baseline reached 46% generation but the following TDD and GraphRAG arms (3.5x and 5.5x larger prompts) got 0% because the session limit was exhausted
file: `claudecode_n_codex_swebench/SESSION_MANAGEMENT_GUIDE.md`
> 01:09:47 AM → 03:27:59 AM | Baseline completed (2h 19m) ✓ 46% generation rate
> 03:27:59 AM → 03:44:28 AM | TDD failed (16m)          ✗ 0% generation rate
> 03:44:49 AM → 04:02:00 AM | GraphRAG failed (17m)     ✗ 0% generation rate
file: `claudecode_n_codex_swebench/SESSION_MANAGEMENT_GUIDE.md`
> - All 100 instances (50 TDD + 50 GraphRAG) failed with: `"Session limit resets 5am (America/Los_Angeles)"`
file: `claudecode_n_codex_swebench/SESSION_MANAGEMENT_GUIDE.md`
> | TDD | 7 KB (~3.5× larger) | ~1,750 tokens/instance | Exhausted instantly |
> | GraphRAG | 11 KB (~5.5× larger) | ~2,750 tokens/instance | Exhausted instantly |
limits: one run of 50 instances per arm; the 0% is an infrastructure failure, not an arm effect; token-per-instance figures are estimates from prompt size; Claude Code default model.
