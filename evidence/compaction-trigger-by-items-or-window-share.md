---
name: Trigger compaction by item count or share of the window
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Trigger compaction at a fixed point: in session history once 10 or more non-user candidate items accumulate; in a sandbox at 0.9 of the context window, or 240_000 tokens when it is unknown, then drop context before the compaction item.

## Sources
- sources/repos/openai__openai-agents-python.md: src/agents/memory/openai_responses_compaction_session.py and src/agents/sandbox/capabilities/compaction.py (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
