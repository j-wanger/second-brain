---
repo: sourcegraph__CodeScaleBench
url: https://github.com/sourcegraph/CodeScaleBench.git
commit: 8d5f3c876c28a5033634facf42c21da9ebc6fcd6
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/EVAL_KIT.md, docs/technical_reports/TECHNICAL_REPORT.md, docs/technical_reports/MCP_COMPARISON_REPORT.md, docs/technical_reports/cross_model_calibration.md, docs/technical_reports/archive/TECHNICAL_REPORT_V1.md]
---
A Sourcegraph benchmark of 370 large-codebase and cross-repo coding tasks that measures how a code-retrieval MCP server changes a coding agent's reward, retrieval quality, cost and time, by running the same agent with local source vs. remote-only retrieval. This checkout holds only the docs and technical reports, not the harness code, so mechanisms below are documented, not shown.

## Items

### 1. finding: Giving Claude Code (Haiku 4.5) Sourcegraph MCP instead of local source raised mean reward by +0.0349 (95% CI [+0.0130, +0.0579]) over 370 paired tasks; SDLC +0.0363 with CI crossing zero, Org +0.0339.
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> | Overall reward delta       | +0.0349 (95% CI: [+0.0130, +0.0579]) |
> | SDLC reward delta          | +0.0363 (95% CI: [-0.0083, +0.0835]) |
> | Org reward delta           | +0.0339 (95% CI: [+0.0133, +0.0571]) |
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> **Overall paired delta**: **+0.0349** across **n=370** paired tasks, 95% CI **[+0.0130, +0.0579]**.
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> | **Agent**         | Claude Code (Claude Haiku 4.5)                                       |
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> | **Agent non-determinism**     | 3+ independent runs per task per config; per-task means reduce sampling noise; bootstrap CIs on paired deltas |
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> Baseline runs receive the raw task instruction with no preamble.
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> Tasks from existing benchmarks were filtered in part using a systematic scoring formula that estimates the expected benefit from code navigation tools:
limits: single agent and model (Claude Code, Haiku 4.5); 3+ runs per task per config; only the MCP arm gets a tool-guidance preamble; tasks were partly selected by an MCP-benefit score; authors note truncated source does not model real partial context and fixed time limits may disadvantage MCP. Benchmark is run by the MCP vendor. The archived V1 report (251 tasks) reported +0.049 and is superseded.

### 2. finding: Retrieval quality rose sharply with MCP (combined precision at ten 0.095 to 0.313, recall 0.120 to 0.272, F1 0.091 to 0.240 on 329 pairs), but the correlation of retrieval gain with reward gain was not significant (rho +0.1295, p 0.1533).
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> | Combined | 329 | 0.140 / 0.478  | 0.099 / 0.232  | 0.099 / 0.262   | 0.095 / 0.313   | 0.120 / 0.272   | 0.091 / 0.240    | 0.127 / 0.277                |
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> | Spearman rho (MRR delta vs reward delta) | +0.1295 |
> | p-value                                  | 0.1533  |
> | Paired tasks with both retrieval sides   | 2       |
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> Correction note: an earlier draft of this subsection undercounted Org baseline matches due to path-shape normalization differences (for example `repo/repo/path` vs `repo/path`). Numbers below use corrected canonical exact matching.
limits: correlation computed on only 2 paired tasks with both retrieval sides, which the authors call sparse; retrieval numbers use curated ground truth and were corrected after an earlier normalization error; 488 of 799 event files skipped for missing ground truth in the broader IR pass.

### 3. finding: With MCP, average cost per task fell from $0.7333 to $0.5121 (-30.16%) over 392 Haiku pairs, and mean wall clock fell 36.22s (-9.87%).
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> | haiku | 392            | 0.7333    | 0.5121     | -0.2212  | **-30.16%** |
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> | Wall-clock delta (% of means)     | **−9.87%**   |
> | Mean paired agent-execution delta | **−101.06s** |
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> | Mean paired wall-clock delta      | **−36.22s**  |
limits: one model (haiku); one pair per task, latest valid runs kept, filtered to output_tokens > 0 and agent_execution_seconds >= 10.

### 4. finding: Agents given 13 retrieval tools mostly used the simplest ones: 8.76 keyword searches and 1.11 semantic searches per run, and Deep Search at 0.0057 calls per run, over 910 MCP runs.
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> Based on all MCP run rows in the analysis set (`n=910`):
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> - Mean keyword searches: 8.76/run
> - Mean NLS searches: 1.11/run
> - Mean Deep Search calls: 0.0057/run
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> The MCP configuration provides 13 Sourcegraph MCP tools:
limits: single model (Haiku 4.5) and one preamble version (V5); none other stated.

### 5. finding: Single-trial MCP comparisons overstate differences: best-of-1 gaps of +0.09 to +0.15 shrink to +0.05 to +0.06 with 3+ trials on most comparisons; Opus cuts within-task stdev 3 to 4x versus Haiku.
file: `docs/technical_reports/MCP_COMPARISON_REPORT.md`
> | Representative SG vs Augment (Haiku) | +0.09 | +0.06 | Reduced |
> | Representative SG vs GitHub (Haiku) | +0.12 | +0.05 | Reduced |
> | Complex SG vs Augment (Haiku) | +0.15 | +0.06 | Reduced (Augment Remote improved) |
> | Complex SG vs Augment (Opus) | +0.07 | +0.09 | **Consistent** |
file: `docs/technical_reports/MCP_COMPARISON_REPORT.md`
> - **Opus reduces variance by 3–4x** across all configs — stronger models produce more reliable results, making config comparisons more meaningful
file: `docs/technical_reports/MCP_COMPARISON_REPORT.md`
> Single-trial MCP comparisons overstate differences on simpler tasks where variance is high. The complex-task advantage for Sourcegraph is robust across trials. We recommend a minimum of 3 trials per cell for MCP comparison studies.
limits: 20 tasks (10 representative, 10 complex), 3+ trials per cell, Claude Haiku 4.5 and Opus 4.6; the Augment complex arm changed config (local clone to remote) between comparisons; report's conclusion quotes Sourcegraph Haiku overall as 0.56 while its aggregate table says 0.61.

### 6. finding: The value of an external retrieval MCP depends on the agent's built-in search: Sourcegraph added +0.04 to +0.09 for Claude Code but +0.02 for Cursor, except a security task with +0.35 (0.29 to 0.64).
file: `docs/technical_reports/MCP_COMPARISON_REPORT.md`
> | **Claude Code** | 0.59 (Augment) | 0.63 | **+0.04 to +0.09** | Code navigation decisive on complex tasks; gap narrower with Augment Remote |
> | **Cursor** | 0.55 | 0.57 | **+0.02** | Native search already covers most use cases |
file: `docs/technical_reports/MCP_COMPARISON_REPORT.md`
> **Exception — security tasks:** `ccx-vuln-remed-135` shows +0.35 SG lift even on Cursor (0.29 → 0.64). Tracing vulnerable call sites across files is a capability that `find_references` provides uniquely — neither Cursor's grep nor its semantic search can efficiently trace callers of a specific function.
limits: Cursor ran on 15 of the 20 tasks, Opus 4.6 only, 3 trials; Claude Code's "without SG" baseline is another MCP (Augment), not no-tool; authors note the Servo task is an outlier and removing it puts Cursor Native at 0.59 vs Claude+SG 0.56.

### 7. instance: Verifiers are gated by a calibration triad before publish: empty answer must score at most 0.1, golden answer at least 0.9, keyword-dump adversarial answer at most 0.5. (unmeasured)
file: `README.md`
> * **null** — empty answer scores ≤ 0.1
> * **golden** — canonical `oracle_answer.json` (or synthesized perfect input)
>   scores ≥ 0.9
> * **adversarial** — keyword dump with empty structured arrays scores ≤ 0.5

### 8. instance: Retrieval is made the only controlled variable: the MCP arm runs on truncated source, and at verify time the full repo is re-cloned and the agent's edits overlaid, so both arms are scored on the same codebase; deterministic verifiers set the score and LLM judges never override it. (unmeasured)
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> A key design for fair MCP evaluation: during the agent's run, source code is truncated (empty files). At verification time, `sgonly_verifier_wrapper.sh` restores the full codebase:
file: `docs/technical_reports/TECHNICAL_REPORT.md`
> Optional analysis layers (LLM judge, IR metrics, bootstrap CIs) are additive and do not override primary reward.

### 9. instance: The agent-facing AGENTS.md is a small router with a minimal loading policy: load it plus one skill plus one doc, and avoid broad catalogs. (unmeasured)
file: `AGENTS.md`
> - Default load order: this file + one relevant skill + one relevant doc.
> - Do not open broad catalogs (`docs/TASK_CATALOG.md`, large script lists, full reports) unless required.
