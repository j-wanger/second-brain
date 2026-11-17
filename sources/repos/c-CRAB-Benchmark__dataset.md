---
repo: c-CRAB-Benchmark__dataset
url: https://github.com/c-CRAB-Benchmark/dataset
commit: 856dfa3102b8996d168c4f195217b7603e1d1bc6
studied: 2026-11-16
files_read: [README.md, execution/README.md, results_pipeline_funnel/summary.json, pipeline/comment_filter.py, pipeline/test_generator.py, pipeline/agent_resolver.py, run_batch_tool_eval.py, run_batch_testgen.py]
---
Code-review benchmark built from SWE-CARE: human review comments are turned into executable fail-before/pass-after tests, and AI review tools are judged by whether a coding agent that applies their findings makes those tests pass.

## Items

### 1. technique: Review tools are scored executably: a Claude Code agent in Docker applies the tool's findings to the code, and the change is judged against tests generated from the human reviewers' comments.
file: `run_batch_tool_eval.py`
> Processes Stage 3 verified instances in parallel, invoking Claude Code inside
> Docker containers to apply tool-generated findings and verifying against all
> successful Stage 3 tests.
file: `pipeline/agent_resolver.py`
> 1. Read each finding and understand what code problem it identifies.
> 2. Modify the code to address ALL of the findings.
> 3. Make the minimal changes necessary — do not make unrelated modifications.

### 2. technique: The resolving agent never sees the oracle: its prompt carries comment text, file path and diff hunk, but excludes test code, the merged patch and after-file content.
file: `pipeline/agent_resolver.py`
>     Each comment includes its text, file path, and diff hunk.
>     Excludes: test code, merged_patch, after-file content.

### 3. technique: Generated tests get a repair loop of up to 3 attempts; the failure output is classified (import, path, config, build, runtime) and fed back with a matching strategy hint.
file: `run_batch_testgen.py`
>         "--max-attempts", type=int, default=3,
>         help="Max generate/execute/feedback attempts per comment (default: 3)",
file: `pipeline/test_generator.py`
>                 "\n\nSTRATEGY CHANGE: The module cannot be imported (likely due to "
>                 "missing C extensions or complex dependencies). Switch to a SOURCE "
>                 "INSPECTION test instead: read the source file as a string using "
file: `pipeline/test_generator.py`
>             "The test PASSES on BOTH the 'before' and 'after' versions, "
>             "so it doesn't detect the change. Your test needs a stronger "

### 4. technique: The test-generation prompt forbids early returns, skips and fallback paths so a generated test cannot silently pass on the "before" code.
file: `pipeline/test_generator.py`
> 11. CRITICAL: The test MUST reliably FAIL on the "before" version. Do NOT include early returns, skip conditions, or fallback paths that could cause the test to silently pass. Every test path must reach an assertion.

### 5. technique: An LLM filter drops review comments that give a near-verbatim code fix, so a benchmark item cannot be passed by transcription instead of review ability.
file: `pipeline/comment_filter.py`
>     "verbatim_code_solution": (
>         "Provides a near-direct code patch or copy-paste solution, making it possible to pass by transcription rather than demonstrating code-improvement ability."
>     ),

### 6. finding: Building the benchmark kept 184 of 671 instances (234 of 1313 comments): 410 survived the LLM comment filter, 339 got a verified fail-to-pass test, 184 were resolved by the agent.
file: `README.md`
> | Stage 0 | `stage0_full_test_split.jsonl` | 671 | 1313 |
> | Stage 1 | `stage1_comment_filter.jsonl` | 410 | 595 |
> | Stage 2 | `stage2_docker_image.jsonl` | 410 | 595 |
> | Stage 3 | `stage3_testgen_verified.jsonl` | 339 | 485 |
> | Stage 4 | `stage4_agent_resolved.jsonl` | 184 | 234 |
limits: none stated (single pipeline run on the SWE-CARE test split; models used per stage are not given with the counts)
