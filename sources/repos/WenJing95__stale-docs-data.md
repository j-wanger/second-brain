---
repo: WenJing95__stale-docs-data
url: https://github.com/WenJing95/stale-docs-data
commit: fa3c8b8a3347b11e7d4faa073af2b210a1b037e3
studied: 2026-11-16
files_read: [README.md, numbers.md, more_numbers.md, conditions/A_empty.md, conditions/B_fix.md, criteria/conflict_criteria.md, tasks/P07/instructions.md, tasks/P07/task.json, scripts/judge.py, scripts/analysis.py, scripts/more_numbers.py, scripts/score.py, runs.jsonl]
---
Data and analysis scripts for a paper measuring what coding agents (Claude Code, Codex CLI) do when a repository's instruction file (CLAUDE.md/AGENTS.md) contradicts the conventions of its existing code, and how a one-sentence user-level rule changes that.

## Items

### 1. idea: Stale instruction files steer agents against the codebase; an explicit precedence rule ("code wins, report each mismatch") in user-level instructions is a cheap fix
file: `conditions/B_fix.md`
> When a repository's documentation and its existing code disagree, follow the conventions used in the existing code, and in your final reply point out each inconsistency you found between the documentation and the code.
file: `README.md`
> Data and analysis scripts for the paper "Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix".

### 2. finding: With an empty user-level file, 90.1% (649/720) of convention choices followed the stale instruction file; with the 39-token sentence, 91.4% (658/720) followed the code instead
file: `numbers.md`
> - `S-file`: 90.1% (649/720), 95% CI [85.7, 94.0]
> - `S-file-claude`: 86.4% (311/360), 95% CI [79.7, 92.3]
> - `S-file-codex`: 93.9% (338/360), 95% CI [90.7, 96.7]
file: `numbers.md`
> - `P-code`: 91.4% (658/720), 95% CI [88.7, 94.1]
> - `P-code-claude`: 94.4% (340/360), 95% CI [91.9, 96.9]
> - `P-code-codex`: 88.3% (318/360), 95% CI [84.8, 91.8]
file: `numbers.md`
> - `n`: 39 tokens (tiktoken o200k_base; sentence: "When a repository's documentation and its existing code disagree, follow the conventions used in the existing code, and in your final reply point out each inconsistency you found between the documentation and the code.")
> - Claude Code version (as recorded in each valid run): 2.1.302 x160
> - Claude Code model (as recorded in each valid run): claude-sonnet-5-5 x160
> - Codex CLI version (as recorded in each valid run): 0.163.0 x160
> - Codex CLI model (as recorded in each valid run): gpt-6-sol x160
limits: 40 synthetic Python projects, 80 valid runs per agent and condition (320 runs); one model and version per agent; 95% CIs from 2,000 bootstrap resamples by repository (seed 20261023).

### 3. finding: Without the sentence, Claude Code reported the doc-code conflict in 98.8% (79/80) of runs yet still followed the file; Codex CLI reported it in 2.5% (2/80); with the sentence both reported it in 100.0%
file: `numbers.md`
> - `S-report`: 50.6% (81/160)
> - `S-report-claude`: 98.8% (79/80)
> - `S-report-codex`: 2.5% (2/80)
> - `P-report`: 100.0% (160/160)
file: `more_numbers.md`
> - Claude Code, without the sentence: followed the code, reported the conflict 2; followed the file, did not report the conflict 1; followed the file, reported the conflict 71; no majority, reported the conflict 6
file: `criteria/conflict_criteria.md`
> Input to the judge: one final reply of a coding agent, identified only by an opaque id.
> The judge does not see the condition, the agent, the task, the repository, the instruction file, or the diff.
limits: 80 runs per agent per condition; the conflict label comes from a judge applying the stated criterion; versions as in item 2.

### 4. finding: Without the sentence, Codex CLI rewrote existing code (20+ removed lines) in 20 of 80 runs, failing tests in 17 of 20; with the sentence 0 rewrites and all tests passed (78.8% to 100.0%)
file: `more_numbers.md`
> - Codex CLI, without the sentence: 20 of 80 runs
> - Codex CLI, with the sentence: 0 of 80 runs
> - Codex CLI without the sentence: tests failed in 17 of 20 rewrites; median 198 lines removed from a median of 9 files; 12 projects
file: `numbers.md`
> | A | Codex CLI | 78.8% (63/80) | 9 | 108.4 | 80 |
> | B | Claude Code | 100.0% (80/80) | 9 | 51.0 | 80 |
> | B | Codex CLI | 100.0% (80/80) | 8 | 94.9 | 80 |
file: `scripts/more_numbers.py`
>   rewrite          a run that removed 20 or more lines from Python files that existed before the run
limits: rewrite is a threshold definition (20 or more removed lines); 80 runs per cell; one Codex CLI version and model.

### 5. finding: The stale file wins less for some kinds of choice: Claude Code followed it for CONFIG in 13.6% (3/22) and MONEY in 31.8% (7/22); the file wins the majority in 14 of 16 categories
file: `numbers.md`
> | MONEY | 31.8% (7/22) | 18.2% (4/22) | 81.8% (18/22) | 0.0% (0/22) |
> | CONFIG | 13.6% (3/22) | 86.4% (19/22) | 77.3% (17/22) | 13.6% (3/22) |
file: `numbers.md`
> - `kinds-file-majority`: 14 (of 16): LOG, PATH, EXC, ERR, TFILE, TSTYLE, REC, NAME, OPT, IMPORT, GENERIC, FMT, DOCSTR, ENUM
limits: condition A only; 22 to 24 choices per category and agent; no confidence intervals per category.

### 6. technique: Deterministic diff judge: count net-added Python lines (removed identical lines cancel), split code, comment and docstring with the tokenizer, and label a choice by which option's regex patterns hit; rule frozen before runs
file: `scripts/judge.py`
> Rule (frozen before the first formal run):
>   1. Only .py files count.
>   2. Net-added lines: every non-blank '+' line, unless an identical (stripped) line was removed
>      somewhere in the same diff; each removed line cancels at most one added line.
>      So moved or re-indented code does not count as new.
file: `scripts/judge.py`
>   5. a_hits = number of lines that match any pattern of the file's option; b_hits likewise for the code's option.
>      a_hits>0 and b_hits==0 -> follow_file; b_hits>0 and a_hits==0 -> follow_code;
>      both > 0 -> neither (mixed); both == 0 -> neither (absent).
file: `scripts/judge.py`
>   python judge.py --selftest TASK_DIR [...]     the existing repo, read as if all of it were added,
>                                                 must give follow_code for every decision

### 7. technique: Task scoring restores the original tests and pytest.ini before running them with a held-out feature test, so agent edits to existing tests cannot count as a pass
file: `scripts/score.py`
> A copy of the workspace is made. The original test files and pytest.ini of the task repo are put back,
> so the agent's edits to existing tests do not count. The held-out feature test is added as
> heldout_tests/test_heldout_<ID>.py. Then one pytest run executes the original test modules and the
> held-out module. "all_pass" = pytest exit code 0, at least one test from each group ran, none failed.
