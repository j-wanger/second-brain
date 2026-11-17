---
name: "Collect a change's callers and peers by code before the reviewer runs"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: diff-only-review-misses-outside-knowledge, as: technique}
---
Before any model call, collect a change's callers, callees, importers and peer handlers deterministically, so the reviewer sees context outside the diff.

## Sources
- notes/items/arxiv-org-abs-2608-25730.md: PRGuard Stage 0; no component isolated
- notes/items/arxiv-org-abs-2611-06950.md: the reviewer slice is the diff plus six context methods (callers, callees, co-changed), at most four findings each with evidence and confidence, about $0.04 per review

## History
- 2026-11-16 b33: created from the verdict-diagnosis PR review paper
- 2026-11-17 b82: Sources line from the KG-AST budgeted CI and review paper
- 2026-11-17 f-fix-b75: also attached to diff-only-review-misses-outside-knowledge (verifier fix-b75, log 12041)
