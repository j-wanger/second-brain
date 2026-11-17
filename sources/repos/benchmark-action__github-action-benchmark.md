---
repo: benchmark-action__github-action-benchmark
url: https://github.com/benchmark-action/github-action-benchmark
commit: 84ec6ea748925b6580796c05ce7a1c8fd0d15f3b
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, .claude/skills/github-issues/SKILL.md]
---
A GitHub Action that parses benchmark output from a dozen tools, stores results on a gh-pages branch and alerts on performance regressions; its only agent angle is the agent-facing CLAUDE.md and one skill.

## Items

### 1. instance: Agent-facing CLAUDE.md shapes plan-mode output: plans kept extremely concise at the cost of grammar, ending with a list of unresolved questions for the human (unmeasured).
file: `CLAUDE.md`
> ## Plan Mode
> 
> - Make the plan extremely concise. Sacrifice grammar for the sake of concision.
> - At the end of each plan, give me a list of unresolved questions to answer, if any.

### 2. instance: A repo-local skill pins the tool target (always pass the repo flag) and tells the agent to summarize JSON tool output rather than dump it raw (unmeasured).
file: `.claude/skills/github-issues/SKILL.md`
> 2. **Always pass** `-R benchmark-action/github-action-benchmark` unless the user says otherwise
> 3. **Run the appropriate `gh issue` command** using the Bash tool
> 4. **Present the output** clearly; for `--json` output, summarize the relevant fields rather than dumping raw JSON
