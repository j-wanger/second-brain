---
name: Compact by pruning scored tool outputs, never the conversation
kind: technique
attached_to:
  - {to: cut-refetchable-context-first, as: technique}
---
Compact without a summary: drop outputs superseded by a later read or rerun by rule, score and prune the rest to a budget, save pruned text to a file, leaving its path, and never alter what was said.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/04-injection-points.md; falls back to a model summary when the dialogue alone exceeds the budget (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
