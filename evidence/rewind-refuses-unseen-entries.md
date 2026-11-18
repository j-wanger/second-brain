---
name: Refuse a rewind that would drop entries the caller never saw
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
When resuming a session cut back to a turn, the caller names the turn it means to drop, and the load is refused if the discarded range holds anything else, such as a queued user message the caller never saw.

## Sources
- sources/repos/anthropics__claude-agent-sdk-python.md: types.py resume_session_at validation, checked by the CLI at load time; unmeasured

## History
- 2026-11-17 b113: created from the Claude Agent SDK repository
