---
name: "An empty test collection is not a pass"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Treat an empty or missing test collection as a failure, treat a piped or wrapped command as possibly hiding an earlier failing stage, and never generalize a focused check to the whole suite.

## Sources
- notes/items/arxiv-org-abs-2608-28281.md: reporter rules; the note proposes them as deterministic stop checks

## History
- 2026-11-16 b42: created from the runtime-controller benchmark
