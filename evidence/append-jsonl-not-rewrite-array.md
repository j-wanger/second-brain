---
name: Log hook calls by appending lines, not rewriting one array
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Log each hook call as one appended JSONL line rather than reading and rewriting a single JSON array per call, whose cost grows with the log and which loses entries when parallel agents write.

## Sources
- notes/items/gh-disler-claude-code-hooks-mastery.md: the repo's pre_tool_use.py rewrites logs/pre_tool_use.json on every call (the case to avoid)
- notes/items/agent-trace-dev.md: Agent Trace's reference uses PostToolUse and session hooks to append one JSON line per event to a gitignored traces.jsonl

## History
- 2026-11-17 b73: created from the hooks-mastery repo study
- 2026-11-17 b83: Sources line added from the Agent Trace spec study
