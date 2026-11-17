---
repo: simonw__claude-code-transcripts
url: https://github.com/simonw/claude-code-transcripts
commit: 316fd093aca3c9c0ad8aa70092711aee3adacc6e
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, src/claude_code_transcripts/__init__.py]
---
A Python CLI that converts Claude Code session logs (JSON/JSONL) into paginated, browsable HTML transcripts, used to review and publish what a coding agent did in a session.

## Items

### 1. technique: Agent session review is anchored on git commits: commit hashes are regex-extracted from tool_result text and merged with user prompts into one timestamp-ordered index timeline.
file: `src/claude_code_transcripts/__init__.py`
> # Regex to match git commit output: [branch hash] message
> COMMIT_PATTERN = re.compile(r"\[[\w\-/]+ ([a-f0-9]{7,})\] (.+?)(?:\n|$)")
file: `src/claude_code_transcripts/__init__.py`
> # Build timeline items: prompts and commits merged by timestamp

### 2. technique: A transcript is segmented into turns at each real user prompt, and each turn is summarised by counting tool_use blocks per tool name for a compact "N bash · M edit" line.
file: `src/claude_code_transcripts/__init__.py`
>            if block_type == "tool_use":
>                 tool_name = block.get("name", "Unknown")
>                 tool_counts[tool_name] = tool_counts.get(tool_name, 0) + 1
file: `src/claude_code_transcripts/__init__.py`
>     for name, count in sorted(tool_counts.items(), key=lambda x: -x[1]):
>         short_name = abbrev.get(name, name.lower())
>         parts.append(f"{count} {short_name}")

### 3. technique: Context-compaction boundaries stay visible in the review: log entries flagged isCompactSummary start a turn marked as a continuation rather than a new user prompt.
file: `src/claude_code_transcripts/__init__.py`
>         is_compact_summary = entry.get("isCompactSummary", False)
file: `src/claude_code_transcripts/__init__.py`
>                 "is_continuation": bool(is_compact_summary),

### 4. technique: Bulk archiving hides sub-agent logs (files prefixed "agent-") and trivial "warmup" sessions unless explicitly requested, keeping the archive to top-level human-driven sessions.
file: `src/claude_code_transcripts/__init__.py`
>         # Skip agent files unless requested
>         if not include_agents and session_file.name.startswith("agent-"):
>             continue
> 
>         # Get summary and skip boring sessions
>         summary = get_session_summary(session_file)
>         if summary.lower() == "warmup" or summary == "(no summary)":
>             continue

### 5. instance: The repo's agent instructions enforce test-first work and atomic commits bundling test, code and docs; CLAUDE.md just imports AGENTS.md so one file serves both agents (unmeasured).
file: `AGENTS.md`
> Always practice TDD: write a faliing test, watch it fail, then make it pass.
> 
> Commit early and often. Commits should bundle the test, implementation, and documentation changes together.
file: `CLAUDE.md`
> @AGENTS.md
