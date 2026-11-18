---
name: Give a session reviewer assembled input that fails rather than truncates
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Instead of the raw transcript, give a supervisor reviewer user utterances from the whole session and actions since its last cursor. Over the input limit, report failure rather than truncate, since truncated input looks like a complete review.

## Sources
- sources/repos/nirecom__agents.md: docs/architecture/claude-code/supervisor-codex-input.md; raw transcripts exceeded the 1,048,576-character limit

## History
- 2026-11-18 b144: created from the nirecom/agents repo
