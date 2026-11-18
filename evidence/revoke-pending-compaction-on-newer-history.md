---
name: Skip a pending automatic compaction when newer history arrived
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Track a mutation generation for the session history; a later write revokes a pending automatic compaction, so a replacement planned on old history is not applied after the history moved.

## Sources
- sources/repos/openai__openai-agents-python.md: src/agents/memory/openai_responses_compaction_session.py (unmeasured)

## History
- 2026-11-18 f-b146: created from the OpenAI Agents SDK repo study, extraction item 28, which got no outcome in b146 (verifier b146, missed twice)
