---
name: Score reviewer changes on past incident-causing changes
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Turn engineer-confirmed past incident-causing changes into a set the reviewer runs against daily, and drop any prompt, tool or model change that does not raise its score.

## Sources
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: first-party post; no score given

## History
- 2026-11-16 b43: created from the Claude Code team's code review post
