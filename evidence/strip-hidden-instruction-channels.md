---
name: Strip hidden-instruction channels from untrusted context
status: dropped
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Before untrusted text reaches the agent, strip zero-width and bidi characters, image alt text, link titles, alt, title, aria-label and data attributes and HTML entities, and redact secrets.

## Sources
- notes/items/gh-anthropics-claude-code-action.md: src/github/utils/sanitizer.ts; the note calls it a list chasing known channels, not a general defence

## History
- 2026-11-16 b20: created from the Claude Code GitHub Action
- 2026-11-16 f-b20: dropped (verifier b20, log 2459: a known-channel filter removes none of the three legs, so it is not a way to carry out lethal-trifecta); now an Implementations line on test-defenses-against-adaptive-attackers
