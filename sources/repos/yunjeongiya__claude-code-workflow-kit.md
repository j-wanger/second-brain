---
repo: yunjeongiya__claude-code-workflow-kit
url: https://github.com/yunjeongiya/claude-code-workflow-kit
commit: f6f6b05fc29728e6a1081d782671c9c4a2631929
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, .claude/settings.local.json.example, .claude/hooks/git-commit-check.sh, .claude/hooks/feature-reminder.sh, .claude/commands/pause.md, .claude/commands/resume.md, .claude/commands/finish.md, .claude/commands/snapshot.md, .claude/commands/blog.md]
---
A drop-in Claude Code configuration (CLAUDE.md, slash commands, hooks) that keeps work state in git-tracked feature files across sessions and blocks broad git staging commands.

## Items

### 1. technique: A PreToolUse hook on Bash pattern-matches the command, blocks `git commit -a`, `git add -A` and `git add .` with exit code 2, and prints the safe alternative back to the agent.
file: `.claude/hooks/git-commit-check.sh`
> if echo "$COMMAND" | grep -qE "git commit.*-a|git add -A|git add \\."; then
>   echo "BLOCKED: Dangerous git command detected."
>   echo "- git commit -a: May include unintended files"
>   echo "- git add -A or git add .: May stage sensitive files"
>   echo ""
>   echo "Instead, explicitly add specific files:"
>   echo "  git add file1.ts file2.tsx && git commit -m 'message'"
>   exit 2  # Block the tool

### 2. technique: A UserPromptSubmit hook injects a fixed one-line reminder into context on every user prompt, re-asserting a CLAUDE.md rule (track work in features/INDEX.md) rather than relying on the agent remembering it.
file: `.claude/hooks/feature-reminder.sh`
> # UserPromptSubmit hook: Remind to track features
> # Fires on every user prompt submission
> # stdout → injected into Claude's context
>
> echo "FEATURE_TRACKER: If starting new work, check docs/features/INDEX.md for existing features or create a new one. All work should be tracked via Features."

### 3. technique: Cross-session memory lives in git-tracked files: /pause writes a feature README checklist, daily log and WIP commit; /resume, via a subagent, reads INDEX.md for IN_PROGRESS features and reloads one README.
file: `.claude/commands/pause.md`
> ## 4. Update Feature file + work log
> - Update Feature file's `updated` timestamp
> - Update "In progress" checklist
> - Update daily_work_summary/YYYY-MM-DD.md
file: `.claude/commands/resume.md`
> ## 1. Read Features INDEX.md
> - Find docs/features/INDEX.md
> - List all IN_PROGRESS features
file: `.claude/commands/resume.md`
> ## 3. Load Feature context
> For selected Feature:
> - Read Feature README.md fully

### 4. technique: On feature completion, generalizable learnings from the work log are promoted into CLAUDE.md only after the user approves, so the standing instructions grow from experience under human gating.
file: `.claude/commands/finish.md`
> ## 5. Promote learnings to CLAUDE.md (optional)
> If work log has "key learnings" that can be generalized:
> - Ask user about adding to CLAUDE.md
> - Add to appropriate section if approved

### 5. technique: Commands scope the agent's summary and staging to the current session only (not all git history or all in-progress work), keeping context and commits narrow.
file: `.claude/commands/pause.md`
> - **Only summarize work from THIS session** (not all IN_PROGRESS features)
> - **Only git add files modified in THIS session** (never use `git add -A` or `git commit -a`)
