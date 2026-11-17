---
repo: mmaaz-git__agentic-pbt
url: https://github.com/mmaaz-git/agentic-pbt
commit: 7ac6a15f891cae90f176ca7dbb0e76144383a1b1
studied: 2026-11-16
files_read: [README.md, paper/README.md, hypo.md, run.py, scoring.py, paper/score_rubric_final.md, utils/dedupe_bug_reports.py, utils/check-issue-exists.md, utils/run_check_issues.py, paper/hypo.md, hypo-plugin/commands/hypo.md, paper/evaluation/clean_data.py, paper/evaluation/run.py, paper/evaluation/scoring.py, paper/evaluation/select_packages.py, paper/score_rubric_initial.md, paper/reported_bugs/numpy.md, paper/score_results_final.csv, paper/results/numpy/call_mappings.jsonl, paper/results/numpy/logs/claude_call_0d484284.json]
deepened: 2026-11-16
---
A Claude Code command plus batch runner that has an agent mine properties from Python libraries, test them with Hypothesis, and write bug reports, with LLM-judge scoring and deduplication of the reports. The repo holds the paper's artifacts but states no aggregate numbers in its text.

## Items

### 1. technique: Headless agent batch runs get a narrow tool allowlist: only python/pytest bash, edits limited to .py/.md files, read access to the package venv via --add-dir, acceptEdits mode, 3600 s timeout per call.
file: `run.py`
>     timeout: int = 3600,
file: `run.py`
>                 "--allowedTools",
>                 "Bash(python:*)",
>                 "Bash(pytest:*)",
>                 "Edit(*.py)",
>                 "Edit(*.md)",
>                 "Write(*.py)",
>                 "Write(*.md)",
>                 "Update(*.py)",
>                 "Update(*.md)",
>                 "Todo",
>                 "WebFetch",
>                 "--add-dir",
>                 # Add the entire venv as accessible so it can read source code
>                 str(venv_path),
>                 "--permission-mode",
>                 "acceptEdits",

### 2. idea: To cut false positives from a bug-hunting agent, ground every test in a property the code itself claims (docstring, comments, callers) rather than one the model believes is true, and prefer sound over complete input strategies.
file: `hypo.md`
> **Only test properties that the code is explicitly claiming to have.** either in the docstring, comments, or how other code uses it. Do not make up properties that you merely think are true. Proposed properties should be **strongly supported** by evidence.
file: `hypo.md`
>   If soundness and completeness are in conflict, prefer writing sound but incomplete properties. Do not chase completeness: 90% is good enough.

### 3. instance: The agent prompt makes the model triage its own failing tests (reproducibility, legitimacy against callers' assumptions, impact) and loop back to refine strategies on a false alarm before writing any report (unmeasured).
file: `hypo.md`
> **Step 2: Legitimacy check**
> - Does the failing input represent realistic usage?
file: `hypo.md`
> **If false alarm detected**: Return to Step 4 and refine your test strategy using `st.integers(min_value=...)`, `strategy.filter(...)`, or `hypothesis.assume(...)`. If unclear, return to Step 2 for more investigation.

### 4. technique: Agent-written bug reports are ranked by an LLM judge on three 0-5 dimensions (obviousness, input reasonableness, maintainer defensibility), max 15; the code's total regex expects /25, so it falls back to summing parsed dimensions.
file: `paper/score_rubric_final.md`
> 4. **Calculate the total score** (sum of all 3 dimensions, max 15)
file: `scoring.py`
>             'total': r'TOTAL\s*SCORE:\s*(\d+)\s*/\s*25',
file: `scoring.py`
>             # Fallback: sum available dimensions if present
>             dims = [parsed_scores.get('obviousness'), parsed_scores.get('input_reasonableness'),
>                     parsed_scores.get('maintainer_defensibility')]

### 5. technique: An LLM deduplicates agent bug reports under strict rules (identical target function, same root cause, same manifestation) and picks the best representative per group by analysis, reproduction and fix quality.
file: `utils/dedupe_bug_reports.py`
> Two bug reports are considered duplicates ONLY if they have ALL of the following:
> - **IDENTICAL target function/method**: Must be testing the exact same function or method (e.g., `validators.integer()` vs `validators.boolean()` are NOT duplicates even if both are validators)
> - **Exact same root cause**: Same underlying issue causing the failure
> - **Same manifestation**: Same symptoms or failing conditions

### 6. instance: A follow-up agent command checks whether a bug was already reported upstream via gh search, constrained to a single machine-parseable output line so a script can consume it (unmeasured).
file: `utils/check-issue-exists.md`
> **IMPORTANT**: Your final output to stdout should be a SINGLE LINE, either `issue:<number>` or `pr:<number>`, or `None`. NOTHING ELSE. THIS IS CRITICAL for extracting key information.

### 7. technique: Batch runs are resumable: the runner skips modules already recorded as completed and logs each call's JSON output with a call id mapped to its module and reports.
file: `run.py`
>     # Check for already completed modules
file: `run.py`
>     # Build task list (skip already completed modules)

### 8. finding: One sampled headless module run (numpy.lib) took 160 turns, 791756 ms and a total_cost_usd of 11.142540000000006, with 4943916 cache-read input tokens against 332 uncached input tokens and 23638 output tokens.
file: `paper/results/numpy/logs/claude_call_0d484284.json`
>   "duration_ms": 791756,
>   "duration_api_ms": 813552,
>   "num_turns": 160,
file: `paper/results/numpy/logs/claude_call_0d484284.json`
>   "total_cost_usd": 11.142540000000006,
file: `paper/results/numpy/logs/claude_call_0d484284.json`
>     "input_tokens": 332,
file: `paper/results/numpy/logs/claude_call_0d484284.json`
>     "cache_read_input_tokens": 4943916,
file: `paper/results/numpy/logs/claude_call_0d484284.json`
>     "output_tokens": 23638,
limits: a single run log sampled by this note out of the paper's results; the repo states no aggregate cost or turn figures.

### 9. instance: The bug-report grading rubric was cut from 5 dimensions (max 25, including impact clarity and fix simplicity) to 3 (max 15); both versions were graded by Claude Opus 4.1 and the authors recommend only the final one (unmeasured).
file: `paper/score_rubric_initial.md`
> 4. **Calculate the total score** (sum of all 5 dimensions, max 25)
file: `paper/README.md`
> * `score_results_initial.csv` is the results of `score_rubric_initial`, as graded by Claude Opus 4.1.
> * `score_rubric_final.md` is the final rubric we used to score bug reports. This is the prompt we recommend using in practice, over `score_rubric_initial`.
file: `paper/score_rubric_final.md`
> 4. **Calculate the total score** (sum of all 3 dimensions, max 15)
