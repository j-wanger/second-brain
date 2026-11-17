---
name: Feed failing impacted tests back after the first edit
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
After the agent's first edit, the harness runs the tests impacted by the changed files and, if any fail, re-prompts with the failing test names, error text and truncated output, for up to 3 rounds.

## Sources
- notes/items/arxiv-org-abs-2603-17973.md: TDAD Phase 1 harness, re-prompt headed "REGRESSION DETECTED"

## History
- 2026-11-16 b51: created from TDAD
