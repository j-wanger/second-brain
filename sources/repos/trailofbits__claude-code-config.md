---
repo: trailofbits__claude-code-config
url: https://github.com/trailofbits/claude-code-config
commit: 2109be998c09f0c271fb9f46a283bbc92db5b5a7
studied: 2026-11-16
files_read: [README.md, settings.json, claude-md-template.md, rules/python.md, commands/fix-issue.md, hooks/enforce-package-manager.sh]
---
An organisation's opinionated Claude Code configuration: settings with deny rules and blocking hooks, a two-layer global CLAUDE.md, path-scoped language rules, autonomous slash commands, and written guidance on sandboxing and context management.

## Items

### 1. technique: Split agent instructions into a ~100-line always-loaded file and path-scoped rule files that load only when the agent touches a matching file
file: `README.md`
> **`claude-md-template.md`** is the always-loaded layer, kept to about 100 lines. It carries only what has to hold before any file is read: task scoping, communication and progress-reporting standards, quality gates, testing methodology, code review order, the CLI tool table, one default toolchain per language, and workflow conventions (commits, hooks, subagents, memory, PRs).
file: `rules/python.md`
> paths:
>   - "**/*.py"
>   - "**/*.pyi"

### 2. idea: Place each instruction by the guarantee it needs: lazily loaded rules can vanish after compaction, so unconditional rules go in the always-loaded file and must-hold rules go in a hook
file: `README.md`
> One rule of thumb when deciding which layer something goes in: path-scoped rules are not automatically re-injected after auto-compaction -- they come back only when Claude next reads a matching file -- so anything that must hold unconditionally belongs in `CLAUDE.md`, and anything that must hold *regardless of what Claude decides* belongs in a [hook](#hooks).

### 3. idea: Hooks are structured prompt injection at decision points: more reliable than a system-prompt rule under context pressure, but guardrails rather than a security boundary
file: `README.md`
> This is more powerful than system prompt instructions alone because hooks fire at specific, contextual moments. An instruction in your CLAUDE.md saying "never use `rm -rf`" can be forgotten or overridden by context pressure. A `PreToolUse` hook that blocks `rm -rf` fires every single time, with the error message right at the point of decision.
> 
> Hooks are not a security boundary -- a prompt injection can work around them. They are **structured prompt injection at opportune times**: intercepting tool calls, injecting context, blocking known-bad patterns, and steering agent behavior. Guardrails, not walls.

### 4. technique: PreToolUse hooks regex-match the Bash command and exit 2 with a message naming the alternative (trash instead of rm -rf, feature branch instead of push to main)
file: `settings.json`
>             "command": "CMD=$(jq -r '.tool_input.command'); if echo \"$CMD\" | grep -qE 'git[[:space:]]+push.*(main|master)'; then echo 'BLOCKED: Use feature branches, not direct push to main' >&2; exit 2; fi"
file: `hooks/enforce-package-manager.sh`
>   echo "BLOCKED: This project uses pnpm, not npm. Use pnpm instead." >&2
>   exit 2

### 5. technique: Deny Read/Edit of credential paths and shell rc files in agent permissions; the docs note these only bind built-in tools unless the OS sandbox enforces them for Bash too
file: `settings.json`
>       "Read(~/.ssh/**)",
>       "Read(~/.gnupg/**)",
>       "Read(~/.aws/**)",
file: `README.md`
> Without `/sandbox`, deny rules only block Claude's built-in tools -- Bash commands bypass them. With `/sandbox` enabled, the same rules are enforced at the OS level (Seatbelt/bubblewrap), so Bash commands are also blocked. Use both.

### 6. technique: Pin subagent nesting depth to 3 by env var, because the built-in default comes from a remote feature flag and could change without a release
file: `settings.json`
>     "CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH": "3"
file: `README.md`
> Three is the current built-in default, so this changes nothing today -- the point is that the default is delivered by a remote feature flag (observed in the binary; the docs don't say so), so without pinning it the effective nesting limit can move without a release.

### 7. instance: Anti-rationalization Stop gate: a fast model reviews the final response for cop-outs ("pre-existing", "out of scope") and feeds a reason back to force continuation; documented only, not in the shipped settings (unmeasured)
file: `README.md`
> **Anti-rationalization gate** (`Stop`, prompt hook): Claude has a tendency to declare victory while leaving work undone. It rationalizes skipping things: "these issues were pre-existing," "fixing this is out of scope," "I'll leave these for a follow-up." A prompt-based `Stop` hook catches this by asking a fast model to review Claude's final response for cop-outs before allowing it to stop.
file: `README.md`
> **Important:** The prompt must explicitly instruct the evaluator to respond with raw JSON only. Without this, Haiku wraps the JSON in markdown code fences or adds explanatory text, which fails JSON parsing and silently breaks the hook.

### 8. idea: Compaction is lossy; scope each task to one context window, prefer a fresh session with a written handoff, and restart after two failed corrections because the context is polluted
file: `README.md`
> **Cut your losses after two corrections.** If you've corrected Claude twice on the same issue and it's still wrong, don't keep pushing -- the context is polluted with failed approaches.
file: `README.md`
> If you need to pass context between sessions, commit your work, write a brief plan to a file, `/clear`, and start the next session by pointing Claude at that file.

### 9. instance: Autonomous fix-issue command treats the project's CI config as the source of truth for which checks to run, then self-reviews and must fix or explicitly dismiss every finding (unmeasured)
file: `commands/fix-issue.md`
> Before running anything, read the project's CI configuration to
> learn what the project *actually* runs. This takes priority over
> the fallback tables below.
file: `commands/fix-issue.md`
> - **Dismiss it** — explain why it's a false positive or not worth
>   the churn (e.g. a stylistic disagreement or an impossible edge
>   case). Document the reasoning inline.

### 10. instance: Progress reports must be audited claim by claim against tool results from the session; unverified work is said to be unverified (unmeasured)
file: `claude-md-template.md`
> Before reporting progress on a long task, audit each claim against a tool result from this session. Only report work you can point to evidence for; if something is not yet verified, say so explicitly.
