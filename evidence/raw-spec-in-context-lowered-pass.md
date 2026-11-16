---
name: Raw spec or test modules in context lowered pass rates; retrieved chunks did better
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Adding the first 10k tokens of a library's spec, or its test modules, to a coding agent's context lowered pass rates; BM25-retrieved spec chunks beat raw spec at the same budget.

## Sources
- notes/items/gh-commit-0-commit0.md: Commit0 ablation; figure values not in the text; the raw-spec result may partly be a truncation artifact (inferred by the note)

## History
- 2026-11-16 b14: created from Commit0
