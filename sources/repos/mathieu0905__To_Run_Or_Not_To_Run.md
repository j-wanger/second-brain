---
repo: mathieu0905__To_Run_Or_Not_To_Run
url: https://github.com/mathieu0905/To_Run_Or_Not_To_Run
commit: 27aee9b22ae4005b85f60a3c0a2a95af5a60f592
studied: 2026-11-16
files_read: [README.md, analysis/OVERVIEW.md, experiments/hard_limit/DESIGN.md, analysis/RQ2_effectiveness_cost/compliance_table.md, analysis/RQ2_effectiveness_cost/compliant_subset.md, analysis/RQ3_why_limited_impact/rq3_comprehensive_report.md, experiments/PROMPT_DESIGN.md, experiments/prompt_builder.py, experiments/agent_caller.py]
---
Artifact for an ISSTA 2026 paper measuring how code-execution policies (prohibited, quota-limited, cost-guided, unrestricted) change pass rate and cost of coding agents (Claude Code, Codex, OpenCode+Qwen2.5-Coder) repairing SWE-bench Lite and Verified issues.

## Items

### 1. finding: Letting the repair agent execute code barely moved pass rate (Run-Full over Run-Free: +1.0, +3.0, -1.0, +2.0 points; average 1.2%) while Run-Free saved 56.4% and 61.9% of tokens for Claude Code, 13.4% and 0.8% for Codex.
file: `analysis/OVERVIEW.md`
> | Claude Code | Lite | 63.0% | 64.0% | +1.0% |
> | Claude Code | Verified | 64.0% | 67.0% | +3.0% |
> | Codex | Lite | 74.5% | 73.5% | -1.0% |
> | Codex | Verified | 73.0% | 75.0% | +2.0% |
>
> **Average Difference**: Run-Full improves over Run-Free by only **1.2%**
file: `analysis/OVERVIEW.md`
> | Claude Code | Lite | 69K | 158K | **56.4%** |
> | Claude Code | Verified | 63K | 167K | **61.9%** |
> | Codex | Lite | 409K | 473K | 13.4% |
> | Codex | Verified | 539K | 544K | 0.8% |
file: `analysis/OVERVIEW.md`
> - Dataset: SWE-bench Lite (100 instances), SWE-bench Verified (100 instances)
limits: 100 instances per benchmark, one run per cell; OVERVIEW's Codex Lite numbers (74.5 / 73.5) differ from the later compliant-subset table (74/100, 73/100); the authors' own "within statistical noise" reading; prompt-level prohibition was not fully obeyed (see item 2), which the authors later addressed with a tool-level run.

### 2. finding: Prompt-level execution limits are obeyed by some agents and not others: under "Quota-1" Claude Code launched 6.39 test runs per task on Lite (Codex 1.24), and under "Prohibited" Claude Code still attempted 0.79 per task (Codex 0.00).
file: `analysis/RQ2_effectiveness_cost/compliance_table.md`
> | Claude Code | Prohibited | 100 (18) | 79 (0.79) | 22 (0.22) | 55 (0.55) | 39 (0.39) |
> | Claude Code | Quota-1 | 100 (89) | 639 (6.39) | 182 (1.82) | 452 (4.52) | 269 (2.69) |
file: `analysis/RQ2_effectiveness_cost/compliance_table.md`
> | Codex | Prohibited | 100 (0) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 0 (0.00) |
> | Codex | Quota-1 | 100 (97) | 124 (1.24) | 55 (0.55) | 54 (0.54) | 47 (0.47) |
limits: SWE-bench Lite, 100 instances per cell; "Attempted" counts test-framework and direct .py invocations detected in traces by the authors' classifier.

### 3. idea: A tool restriction stated in the prompt is a request, not a control; to measure or enforce "no execution", remove the tool from the agent's toolset so it never sees it.
file: `experiments/hard_limit/DESIGN.md`
> Reviewer C and the metareview require a **tool-level** hard-limit run of the
> \textsc{Prohibited} mode so the main result is no longer tied to prompt-level
> compliance.
file: `experiments/hard_limit/DESIGN.md`
> Instead of intercepting shell invocations at the filesystem layer (a shim
> on `PATH`), we remove the shell/Bash tool from the agent's capability set
> at the CLI level. The agent never sees the tool, so it cannot attempt to
> execute code — no refused-command logs, no context pollution, and no grey
> area.

### 4. technique: The hard-prohibited mode appends `--disallowedTools Bash` to the Claude Code CLI call, keeping Read/Write/Edit/Glob/Grep, and deliberately avoids plan mode because it would also block source edits; Codex needs two feature flags off.
file: `experiments/agent_caller.py`
> # Hard-limit mode: remove Bash tool at the CLI level so the agent
>         # cannot invoke shell commands. Do NOT add --permission-mode plan:
>         # it would also restrict Write/Edit to plan files, blocking patch
>         # generation. --disallowedTools Bash alone keeps Read/Write/Edit/
>         # Glob/Grep available, which is what the hard-Prohibited experiment
>         # requires (the agent must still be able to modify source files).
>         hard_flags = ""
>         if self.mode == "run_hard_free":
>             hard_flags = " --disallowedTools Bash"
file: `experiments/hard_limit/DESIGN.md`
> - Codex exposes two exec paths: `shell_tool` (classic) and
>   `unified_exec` (PTY-backed, on-by-default on non-Windows). **Both must
>   be set to `false`**; disabling only one leaves a bypass.

### 5. finding: On the subset where Claude Code obeyed the prompt-level prohibition (zero actionable executions), the prohibited-vs-unrestricted gap was -1.2 points on Lite (N=82) and -4.8 points on Verified (N=84); Codex gaps were +1.0 and -2.0.
file: `analysis/RQ2_effectiveness_cost/compliant_subset.md`
> | Lite | Claude Code | Prohibit-strict | 82 | 53/82 (64.6\%) | 54/82 (65.9\%) | -1.2 |
file: `analysis/RQ2_effectiveness_cost/compliant_subset.md`
> | Verified | Claude Code | Prohibit-strict | 84 | 52/84 (61.9\%) | 56/84 (66.7\%) | -4.8 |
file: `analysis/RQ2_effectiveness_cost/compliant_subset.md`
> | Lite | Codex | Prohibit-strict | 100 | 74/100 (74.0\%) | 73/100 (73.0\%) | +1.0 |
file: `analysis/RQ2_effectiveness_cost/compliant_subset.md`
> | Verified | Codex | Prohibit-strict | 99 | 73/99 (73.7\%) | 75/99 (75.8\%) | -2.0 |
limits: subsets are post-hoc and self-selected by compliance; env-clean subsets are small (N=7 to 34); the tool-level run_hard_free cell (Claude Code Verified, 100 instances) shows zero executions in the compliance table but its resolve rate is not in the committed reports.

### 6. finding: The agent's own verification disagreed with the benchmark's tests: in cases both modes failed, 81.2% (Claude Code) and 100.0% (Codex) of unrestricted runs had a passing self-run test at some point; 41.6% of Claude Code's first verifications were environment errors.
file: `analysis/RQ3_why_limited_impact/rq3_comprehensive_report.md`
> | 3 | **Claude Code: Environment errors interfere with verification** | 41.6% of first verifications are environment errors |
> | 4 | **Claude Code: Verification inconsistent with evaluation** | In F→F, 81.2% had successful verification but ultimately failed |
> | 5 | **Codex: Verification inconsistent with evaluation** | In F→F, 100.0% had successful verification but ultimately failed |
limits: Claude Code 116 P→P / 84 F→F cases, Codex 142 / 55, pooled over Lite and Verified; categorization of verification runs is heuristic from traces.

### 7. finding: Execution did not improve localization: final edits hit the ground-truth file 97.4% (unrestricted) vs 98.3% (prohibited) for Claude Code; unrestricted Claude Code made 5.0 edits and 8.8 test runs on average vs 1.8 and 1.1, for the same solved cases.
file: `analysis/RQ3_why_limited_impact/rq3_comprehensive_report.md`
> | Final edit hits GT | 113 (97.4%) | 114 (98.3%) |
file: `analysis/RQ3_why_limited_impact/rq3_comprehensive_report.md`
> | Claude Code | Unrestricted | 93.7 | 5.0 | 8.8 |
> | Claude Code | Prohibited | 44.5 | 1.8 | 1.1 |
limits: P→P cases only (116 for Claude Code); SWE-bench issues; the authors attribute it to clear problem descriptions, which is their interpretation, not a test.

### 8. instance: The execution-mode prompts vary only one section (the execution constraint) and share every other part, to isolate one factor (unmeasured); the shipped prompt code differs from the design doc (no `[EXECUTION]` cost markers, and adds "Unused budget is wasted opportunity!").
file: `experiments/PROMPT_DESIGN.md`
> - **Single Point of Difference**: The only difference is in the "Execution Constraint" section
file: `experiments/prompt_builder.py`
> You have a budget of {k} test run(s). **Unused budget is wasted opportunity!**
