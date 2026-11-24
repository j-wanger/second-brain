---
repo: pepealonso95__TDAD
lens: measure
docs_read: [claudecode_n_codex_swebench/EXP009_SESSION_SUMMARY.md, claudecode_n_codex_swebench/exp010_repair_template.md, claudecode_n_codex_swebench/exp011_context.md, claudecode_n_codex_swebench/README_THESIS.md, claudecode_n_codex_swebench/README.md, claudecode_n_codex_swebench/REGRESSION_ANALYSIS.md, claudecode_n_codex_swebench/SESSION_MANAGEMENT_GUIDE.md]
---
## Items

### finding: A multi-turn Qwen agent loop hit server 500 errors at ~28K accumulated context and produced no usable rate; a single-shot rewrite (one call, fixed output format) reached 65% (65/100) patch generation on SWE-bench
file: `claudecode_n_codex_swebench/EXP009_SESSION_SUMMARY.md`
> - ⚠️ SWE-bench instances hit 500 errors at ~28K context (memory limit)
file: `claudecode_n_codex_swebench/EXP009_SESSION_SUMMARY.md`
> | Generation Rate | **65%** (65/100) |
file: `claudecode_n_codex_swebench/EXP009_SESSION_SUMMARY.md`
> | EXP-006 | Agent loop | N/A (500 errors) | Too much context accumulation |
> | EXP-007 | Single-shot | **65%** | Simple is better |
limits: generation rate only (patch produced), no resolution measured for either arm; the agent-loop failure is a local Ollama memory limit, not a measured rate; Qwen via local Ollama; single run.

### finding: Scaling the qwen-mini (mini-swe-agent, local Qwen) baseline from 10 to 100 SWE-bench Verified instances gave 9/100 (9%) resolved and 42/100 generated, matching the ~10% seen at n=10
file: `claudecode_n_codex_swebench/exp011_context.md`
> | **Generation rate** | 42/100 (42%) |
> | **Resolution rate** | **9/100 (9%)** |
> | **Resolution among generated** | 9/42 (21%) |
file: `claudecode_n_codex_swebench/exp011_context.md`
> **Key finding**: 9% resolution at n=100 confirms the ~10% rate from n=10 experiments. This is the established qwen-mini baseline.
file: `claudecode_n_codex_swebench/exp011_context.md`
> | EXP-010 | qwen-mini baseline | 10 | 50% | 10% (1/10) | Done |
limits: Qwen3-Coder 30B via Ollama; single run at each size; the n=10 runs were all astropy instances while 8 of the 9 n=100 resolutions are django; generation rate differs (50% vs 42%); authors note nondeterminism across runs.

### finding: Run back-to-back on one Claude Code subscription, the 50-instance baseline reached 46% generation but the following TDD and GraphRAG arms (3.5x and 5.5x larger prompts) got 0% because the session limit was exhausted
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
