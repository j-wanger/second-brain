---
name: Judge a test suite by trying to construct a correct patch that fails it
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
List what the issue requires and what tests enforce, flag tests requiring an API, name or message the issue never states, and try to construct a concrete correct patch that fails them; with no counterexample, label them reasonable.

## Sources
- notes/items/arxiv-org-abs-2610-39417.md: ExLabel core/prompts/test_labeller/eval_system.md

## History
- 2026-11-17 b75: created from ExLabel
