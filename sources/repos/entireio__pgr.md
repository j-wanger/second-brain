---
repo: entireio__pgr
url: https://github.com/entireio/pgr
commit: 2e702e6521ef26fe1f4a104ce56dca4531e1d6e4
studied: 2026-11-16
files_read: [README.md, docs/usage.md, src/tools.rs, src/search.rs, src/ranking.rs, public_release/README.md, public_release/analysis/entireio_cli_search_usage_2026_04_15.md, public_release/benchmarks/entireio_cli_fff_vs_baseline_public60/SUMMARY.md, public_release/benchmarks/entireio_cli_ranking_public60/README.md, public_release/benchmarks/entireio_cli_ranking_public60/full60/SUMMARY.md, public_release/benchmarks/entireio_cli_ranking_public60/pilot25/SUMMARY.md, public_release/benchmarks/entireio_cli_offline_ir_public60/README.md, public_release/benchmarks/entireio_cli_offline_ir_public60/first_search/SUMMARY.md, public_release/benchmarks/entireio_cli_offline_ir_public60/pre_read/SUMMARY.md, eval/v2/agent.py]
---
A stateless MCP code-search server for coding agents that wraps ripgrep with ranking and agent-oriented output shaping, plus public benchmarks on traces from a real repository measuring whether search speed or result shaping changes agent behavior.

## Items

### 1. idea: Faster search alone does not help agents much; what matters is whether a search result helps the model choose a better next action
file: `README.md`
> `pgr` is built around a simple idea: faster search alone is not enough. What
> matters just as much is whether the search result helps the model choose a
> better next action.

### 2. finding: Cutting median search latency from 14.7ms to 1.7ms (fff vs ripgrep) moved end-to-end wall clock only from 38.57s to 36.99s; tool execution was 0.4% of wall clock
file: `public_release/benchmarks/entireio_cli_fff_vs_baseline_public60/SUMMARY.md`
> - Tasks: 60
> - Repeats per condition: 1
> - Conditions: `baseline` (raw ripgrep) vs `fff`
> - Model: `claude-sonnet-4-6`
> - Max turns: 12
file: `public_release/benchmarks/entireio_cli_fff_vs_baseline_public60/SUMMARY.md`
> | Avg wall clock per run | 38.57s | 36.99s |
> | Avg tool calls | 19.12 | 17.90 |
> | Avg total tool execution time per run | 0.140s | 0.055s |
> | Tool execution share of wall clock | 0.4% | 0.1% |
> | Avg `search_code` duration | 15.5ms | 5.7ms |
> | Median `search_code` duration | 14.7ms | 1.7ms |
limits: 60 tasks, 1 repeat per condition, claude-sonnet-4-6 only, max 12 turns, one repo (entireio/cli); no significance test reported.

### 3. finding: Ranked, shaped search (pgr) lowered average cost per run from $0.4030 to $0.3698 and search calls from 6.12 to 5.53 vs raw ripgrep, while read calls rose from 8.55 to 9.98
file: `public_release/benchmarks/entireio_cli_ranking_public60/full60/SUMMARY.md`
> | Avg cost per run | $0.4030 | $0.3797 | $0.3698 |
> | Avg search calls | 6.12 | 5.70 | 5.53 |
> | Avg read calls | 8.55 | 9.60 | 9.98 |
> | Avg output chars | 54762 | 51676 | 47380 |
file: `public_release/benchmarks/entireio_cli_ranking_public60/full60/SUMMARY.md`
> - Tasks: 60
> - Repeats per condition: 1
> - Conditions: `baseline`, `fff`, `pgr`
> - Model: `claude-sonnet-4-6`
limits: 60 tasks, 1 repeat per condition, claude-sonnet-4-6 only, one repo; no confidence intervals; a 25-task pilot showed fff cheaper than pgr ($0.4161 vs $0.4824), so the cost ordering is not stable across subsets.

### 4. finding: On replayed first agent queries, ranked search raised MRR from 0.3177 to 0.4053 and Hit@1 from 26.0% to 34.0% vs raw ripgrep, with far less output, but the confidence intervals cross zero
file: `public_release/benchmarks/entireio_cli_offline_ir_public60/first_search/SUMMARY.md`
> | MRR | 0.3177 | 0.3059 | 0.4053 |
> | Hit@1 | 26.0% | 18.0% | 34.0% |
> | Hit@3 | 34.0% | 42.0% | 42.0% |
> | Avg output chars | 6565.9 | 1427.0 | 1587.1 |
file: `public_release/benchmarks/entireio_cli_offline_ir_public60/first_search/SUMMARY.md`
> - **MRR pgr vs baseline:** +0.088, 95% CI [-0.007, +0.182]
file: `public_release/benchmarks/entireio_cli_offline_ir_public60/first_search/SUMMARY.md`
> - **Hit@1 pgr vs baseline:** +8.0 points, 95% CI [-4.7, +20.7]
file: `public_release/benchmarks/entireio_cli_offline_ir_public60/README.md`
> The original private study used hand-labeled relevant files. For this public release, relevance is approximated with a weak but fully public signal: the unique files the baseline agent actually opened with `read_code` in that run.
limits: 50 query cases; weak labels (files the baseline agent opened), which favor whatever the baseline surfaced; 95% CIs for MRR and Hit@1 include zero; on the 132-case pre-read subset only Hit@3 (+10.4 points, CI [+0.8, +20.0]) excludes zero.

### 5. finding: Search is a first-order agent activity: 98,555 of 202,142 tool calls (48.8%) in a repo's coding-agent transcripts were search-related, mostly reads, bash search fallback and grep
file: `public_release/analysis/entireio_cli_search_usage_2026_04_15.md`
> - Total tool calls analyzed: `202,142`
> - Search-related tool calls: `98,555` (`48.8%` of all tool calls)
file: `public_release/analysis/entireio_cli_search_usage_2026_04_15.md`
> | Read / file retrieval | 48,322 | 49.0% |
> | Bash search fallback | 23,180 | 23.5% |
> | Grep / content search | 23,136 | 23.5% |
limits: one repository (entireio/cli), 1,983 transcript-backed checkpoints across 766 sessions; the classification of "search-related" calls is the authors' own.

### 6. technique: Search results are re-ranked so files with a definition match come first, then source before tests before low-priority paths (vendor, fixtures, examples), using keyword prefixes and path rules, not an index
file: `src/search.rs`
> // Sort files:
>     // 1. Files with ANY definition match sort before files with only references
>     // 2. Within each tier: by file_priority() (0=source, 1=test, 2=vendor)
>     // 3. Within each priority: alphabetical
file: `src/ranking.rs`
> /// | 0     | Regular source file (highest rank – shown first) |
> /// | 1     | Test file |
> /// | 2     | Low-priority file (examples, vendor, fixtures, …) |

### 7. technique: Search output tells the model what to do next: a summary header with bucket counts and a best_next_step pointer, a per-file "why" reason, lines cut at 180 chars, an explicit truncation note, and a no-match message with scope and a hint
file: `src/search.rs`
> "    best_next_step: read {} around line {}\n",
file: `src/search.rs`
> "\n  note: truncated to top {} files; refine the query or filters to narrow further.",
file: `src/search.rs`
> "No matches found.\n  query: {}\n  scope: {}\n  hint: broaden the query, remove path_glob/file_type filters, or try a simpler symbol name.",
file: `src/ranking.rs`
> /// Truncate a line to at most 180 characters.
