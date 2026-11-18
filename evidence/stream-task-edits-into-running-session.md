---
name: Stream task edits into the running session as old and new values
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
When a task's title, description or attachments change mid-session, send the running agent a block holding old and new values and ask it to judge whether the plan changes. Idle sessions are not resumed.

## Sources
- sources/repos/cyrusagents__cyrus.md: PromptBuilder.ts issue_update block; a runner without streaming input silently ignores the update (the case to avoid, unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
