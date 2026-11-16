---
name: Budget each context file, and keep policy lines when cutting
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap each injected context file (20,000 chars each, 60,000 total) and user preferences separately (4,000) so they cannot crowd out rules. Cut over-budget files to 75% head and 25% tail with a notice, pulling must/never lines in first.

## Sources
- notes/items/gh-openclaw-openclaw.md: OpenClaw bootstrap budgets and policy digest; the note calls keyword selection brittle and untested

## History
- 2026-11-16 b31: created from OpenClaw
