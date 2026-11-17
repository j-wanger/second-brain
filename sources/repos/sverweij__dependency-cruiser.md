---
repo: sverweij__dependency-cruiser
url: https://github.com/sverweij/dependency-cruiser
commit: f51bc48d7fb57ce15a920893bd6c25dbc8395c0f
studied: 2026-11-16
files_read: [AGENTS.md, .rtk/filters.toml, .github/hooks/rtk-rewrite.json, .github/PULL_REQUEST_TEMPLATE.md, .gitignore]
---
A tool that validates and visualizes JavaScript/TypeScript module dependencies against user-defined rules; its agent-facing files show how a maintainer configures coding agents for contributions.

## Items

### 1. instance: One AGENTS.md serves both humans and agents and opens with a hard invariant: a single full check command must pass before code is proposed, plus a targeted-test command for fix-verify loops. (unmeasured)
file: `AGENTS.md`
> Meant for both humans and agents. 
>
> ## Invariants
>
> - before proposing/ committing code `node --run=check:full` MUST ALWAYS pass without errors.
> - fix formatting issues with  `node --run=format`
> - if there's a need to run targeted tests e.g. in a fix-verify loop use `node --run=test -- -f "title of the test"`

### 2. instance: The agent is told to answer in a compressed "caveman" style that drops articles and filler, with an escape back to clear prose for security warnings, irreversible actions or a confused user, and normal prose for code, commits and PRs. (unmeasured)
file: `AGENTS.md`
> Respond terse like smart caveman. All technical substance stay. Only fluff die.
file: `AGENTS.md`
> Auto-Clarity: drop caveman for security warnings, irreversible actions, user confused. Resume after.
>
> Boundaries: code/commits/PRs written normal.

### 3. technique: A PreToolUse hook (5-second timeout) pipes every agent shell command through rtk, a CLI proxy that filters and compresses command output before it reaches context; the 60-90% saving is the tool's claim, not measured here.
file: `.github/hooks/rtk-rewrite.json`
>     "PreToolUse": [
>       {
>         "type": "command",
>         "command": "rtk hook copilot",
>         "cwd": ".",
>         "timeout": 5
>       }
>     ]
file: `AGENTS.md`
> **rtk** is a CLI proxy that filters and compresses command outputs, saving 60-90% tokens.

### 4. instance: Agent-made commits carry provenance: an [AI] suffix and the user's prompt in the commit body (minus secrets), and PRs get a required AI disclosure section. (unmeasured)
file: `AGENTS.md`
> - ALWAYS postfix commit messages with `[AI]`.
> - ALWAYS include user prompt in the commit body in markdown code block. NEVER include secrets, PII, or proprietary prompt content.
file: `.github/PULL_REQUEST_TEMPLATE.md`
> ## AI disclosure
