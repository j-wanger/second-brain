---
repo: disler__claude-code-hooks-mastery
url: https://github.com/disler/claude-code-hooks-mastery
commit: 052ad1cbd5aeb1ec4a1def22012d1293c6225625
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, .claude/settings.json, .claude/hooks/pre_tool_use.py, .claude/hooks/stop.py, .claude/hooks/session_start.py, .claude/hooks/user_prompt_submit.py, .claude/hooks/pre_compact.py, .claude/hooks/validators/ruff_validator.py, .claude/hooks/validators/validate_file_contains.py, .claude/agents/team/builder.md, .claude/agents/team/validator.md, .claude/agents/meta-agent.md, .claude/commands/plan_w_team.md, .claude/commands/prime.md]
---
Demonstration repo of Claude Code lifecycle hooks, sub-agents, slash commands and a builder/validator team workflow; hooks are Python scripts that log, block tool calls, inject context and validate agent output.

## Items

### 1. technique: Deterministic completion gate: a planning prompt declares Stop hooks that check a new spec file exists and contains required section headings; failing checks block stopping, so the agent keeps working until the output meets the schema.
file: `.claude/commands/plan_w_team.md`
> hooks:
>   Stop:
>     - hooks:
>         - type: command
>           command: >-
>             uv run $CLAUDE_PROJECT_DIR/.claude/hooks/validators/validate_new_file.py
>             --directory specs
>             --extension .md

### 2. technique: Validator failure messages are written as instructions to the agent: what failed, the exact missing items, which tool to use to fix it, and "do not stop until" the check passes.
file: `.claude/hooks/validators/validate_file_contains.py`
> MISSING_CONTENT_ERROR = (
>     "VALIDATION FAILED: File '{file}' is missing {count} required section(s).\n\n"
>     "MISSING SECTIONS:\n{missing_list}\n\n"
>     "ACTION REQUIRED: Use the Edit tool to add the missing sections to '{file}'. "
>     "Each section must appear exactly as shown above (case-sensitive). "
>     "Do not stop until all required sections are present in the file."
> )

### 3. technique: Per-edit lint/type feedback: a PostToolUse hook on Write/Edit runs ruff on the single changed .py file and returns a block decision with the first 500 chars of errors; it fails open (passes) when ruff is not installed.
file: `.claude/hooks/validators/ruff_validator.py`
> error_output = stdout or stderr or "Lint check failed"
>             print(json.dumps({
>                 "decision": "block",
>                 "reason": f"Lint check failed:\n{error_output[:500]}"
>             }))

### 4. instance: Pair a builder agent with a separate read-only validator agent (write tools removed by config, not by instruction) to spend more compute for more trust that work was delivered. (unmeasured)
file: `.claude/agents/team/validator.md`
> description: Read-only validation agent that checks if a task was completed successfully. Use after a builder finishes to verify work meets acceptance criteria.
> model: opus
> disallowedTools: Write, Edit, NotebookEdit

### 5. idea: A sub-agent definition is a system prompt, not a user prompt; the sub-agent starts with no conversation history and is prompted by the parent agent, so the delegation prompt must carry everything it needs, and the description field drives when it is chosen.
file: `README.md`
> - Sub-agents NEVER communicate directly with you
> - Sub-agents start fresh with no conversation history
> - Sub-agents respond to the primary agent's prompt, not yours
> - The `description` field tells the primary agent WHEN to use the sub-agent

### 6. technique: PreToolUse guardrail as regex denylist: blocks rm -rf variants and any .env access (except .env.sample) with exit code 2, error shown to the model. Code fails open: any exception in the hook exits 0 and allows the call.
file: `.claude/hooks/pre_tool_use.py`
>             if is_dangerous_rm_command(command):
>                 print("BLOCKED: Dangerous rm command detected and prevented", file=sys.stderr)
>                 sys.exit(2)  # Exit code 2 blocks tool call and shows error to Claude
file: `.claude/hooks/pre_tool_use.py`
> except json.JSONDecodeError:
>         # Gracefully handle JSON decode errors
>         sys.exit(0)
>     except Exception:
>         # Handle any other errors gracefully
>         sys.exit(0)

### 7. technique: SessionStart hook injects startup context: timestamp, git branch, uncommitted-file count, the first 1000 chars of each project context file (CONTEXT.md, TODO.md) and recent GitHub issues, returned as additionalContext.
file: `.claude/hooks/session_start.py`
> for file_path in context_files:
>         if Path(file_path).exists():
>             try:
>                 with open(file_path, 'r') as f:
>                     content = f.read().strip()
>                     if content:
>                         context_parts.append(f"\n--- Content from {file_path} ---")
>                         context_parts.append(content[:1000])  # Limit to first 1000 chars

### 8. technique: Back up the full transcript before context compaction (PreCompact hook), so the lossy summary does not destroy the original record. The copy runs only with a --backup flag, which the repo's settings.json does not pass.
file: `.claude/hooks/pre_compact.py`
> def backup_transcript(transcript_path, trigger):
>     """Create a backup of the transcript before compaction."""
file: `.claude/hooks/pre_compact.py`
>         if args.backup and transcript_path:
>             backup_path = backup_transcript(transcript_path, trigger)
file: `.claude/settings.json`
>             "command": "uv run $CLAUDE_PROJECT_DIR/.claude/hooks/pre_compact.py"

### 9. instance: Template meta-prompts: a prompt that generates plans in a fixed, vetted format makes agent output predictable; the README frames this as the difference from "vibe coding". (unmeasured)
file: `README.md`
> The generated plan follows your engineering patterns exactly. This is the difference between agentic engineering and "vibe coding"—you know the outcome your agent will generate because you've templated the format.
