---
name: "Collect a change's callers and peers by code before the reviewer runs"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before any model call, collect a change's callers, callees, importers and peer handlers deterministically, so the reviewer sees context outside the diff.

## Sources
- notes/items/arxiv-org-abs-2608-25730.md: PRGuard Stage 0; no component isolated

## History
- 2026-11-16 b33: created from the verdict-diagnosis PR review paper
