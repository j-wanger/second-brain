---
repo: SWE-rebench__SWE-rebench-V2
url: https://github.com/SWE-rebench/SWE-rebench-V2
commit: c71902a8cf8d2b725f63d51f199f4d3e56f68d2d
studied: 2026-11-16
files_read: [README.md, prompts/installer/agent.j2, prompts/installer/log_parser.j2, prompts/annotations/interfaces.j2, prompts/annotations/meta_info.j2, prompts/annotations/pr_description.j2, prompts/issue_clarity_ablation/spice.j2, scripts/eval.py]
---
Builder for the SWE-rebench V2 task collection: LLM prompts that set up per-repo Docker environments, synthesize test-log parsers, filter and annotate tasks for RL validity, plus a Docker eval harness that checks FAIL_TO_PASS / PASS_TO_PASS tests. The paper's measured results are not in the repo.

## Items

### 1. technique: An installer agent explores freely but emits a replayable recipe holding only the commands that succeeded and were necessary; command outputs it sees are truncated to 64 lines of 500 characters.
file: `prompts/installer/agent.j2`
> - Outputs of the commands will be truncated to 64 lines of 500 characters each.
file: `prompts/installer/agent.j2`
> - Only include commands in "install" that were **necessary** and **succeeded** in this run (no stray `cd`, `rm`, or env exports unless required). **Do not** add commands that failed or were later replaced.

### 2. technique: The installer agent is told to make tool output cheap: quiet flags on installs, no color, and piping noisy builds through `tail -n 30` while keeping the exit code.
file: `prompts/installer/agent.j2`
> - For noisy commands (especially building the project), prefer: ... 2>&1 | tail -n 30 (or a tool's --tail option, if it exists) to show only the last lines while preserving the exit code.

### 3. technique: An LLM writes a stdlib-only `parse_log` function per test runner from example logs, turning raw test output into a per-test PASSED/FAILED/SKIPPED map used as the grader.
file: `prompts/installer/log_parser.j2`
> You are given raw stdout/stderr from a repository test run. Your task is to write a Python log parser that converts this log into a structured per-test status map.
file: `prompts/installer/log_parser.j2`
> - Use only Python standard library modules (e.g., re, typing). Do not import external dependencies.

### 4. technique: An LLM judge classifies each candidate task as solvable (A) or one of eleven environment/spec defects (B1-B11), such as tests expecting names not stated in the issue, before the task is used for RL.
file: `prompts/annotations/meta_info.j2`
> You are classifying software engineering tasks for RL validity. Determine if a task is of high-quality or reflects environment preparation issues (B1-B11).
file: `prompts/annotations/meta_info.j2`
> | B2 | IMPLICIT_NAMING | Tests expect specific names, signatures, error message strings, or output values derived from the patch implementation but not specified in the problem statement |

### 5. technique: To reduce unfair hidden-test coupling, an LLM extracts only the new or changed interfaces that the test patch calls explicitly, and these are appended to the issue text given to the solver.
file: `prompts/annotations/interfaces.j2`
> 3. Use the test patch to see which of them, if any, are explicitly called in the new test code
file: `prompts/annotations/meta_info.j2`
> These are interfaces that you need to implement, they will be tested:

### 6. technique: Task statements are rewritten from the gold patch into a PR description that states the problem and required behaviour while hiding file names, symbols and implementation, so the statement does not leak the solution.
file: `prompts/annotations/pr_description.j2`
> Produce a PR description that explains the problem and what correctness requires, without revealing details unique to this patch.
file: `prompts/annotations/pr_description.j2`
> - Do NOT mention file names, symbols, line numbers, commit hashes, or code snippets.

### 7. technique: The grader strips timing suffixes from both expected and actual test names before comparing, so runs that print durations do not cause false FAIL_TO_PASS/PASS_TO_PASS mismatches.
file: `scripts/eval.py`
>     # Normalize expected names so timing differences between runs don't cause
>     # spurious mismatches (some datasets were captured with timing in test names).
