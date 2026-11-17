---
repo: pepealonso95__TDAD
url: https://github.com/pepealonso95/TDAD
commit: 73d1234d3fd02817bc58f1c03b434aca5027ea78
studied: 2026-11-16
files_read: [README.md, paper.tex, EXPERIMENTS.md, tdad/SKILL.md, tdad/src/tdad/analyzer/impact.py, claudecode_n_codex_swebench/utils/qwen_mini_interface.py]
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
