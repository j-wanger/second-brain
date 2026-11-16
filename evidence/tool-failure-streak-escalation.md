---
name: Escalate repeated failures of one tool; refuse to repair cut-short arguments
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
  - {to: guard-fails-closed, as: technique}
---
Track a streak of failures of one tool and escalate when it repeats. Repair tool arguments sent as broken JSON, but refuse when a value looks cut short.

## Sources
- notes/items/gh-alibaba-open-code-review.md: tool_failure_streak.go, added after one finding was resent 6 times; comment_args_repair.go

## History
- 2026-11-16 b36: created from the ocr repo
