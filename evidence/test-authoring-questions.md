---
name: Four questions before writing a test
aliases: [authoring gate, one owner test per contract]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Before writing a test, answer: what observable behaviour it protects, which credible regression makes it fail, why existing proof misses it, and whether it needs a test-only hook. Each contract gets one owner test at its strongest boundary.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: the test-audit skill's authoring gate; a bug fix gets one regression test, not one per layer
- notes/items/docs-openclaw-ai-help-testing-writing-tests.md: the test-writing page restates the four questions and one owner regression per bug, never replayed at every crossed layer; prose only, no checker

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 b35: Sources line added from OpenClaw's test-writing guide
