---
name: Save session notes to disk on a token interval
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Every 50,000 cumulative input tokens, a cheap model summarizes the last 30 messages into state, files, errors, learnings and worklog sections on disk; only a one-line notice enters the agent's context.

## Sources
- sources/repos/opendev-to__opendev.md: attachments/collectors/session_memory.rs (unmeasured; code reading suggests the extraction call never returns notes, see the test-model-output-readers line)

## History
- 2026-11-18 b147: created from the OpenDev repo study
