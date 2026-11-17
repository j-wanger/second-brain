---
name: Review agents' recall differed sharply by bug class
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
On a code-review benchmark, every review agent's recall on memory bugs was zero, recall was highest on high-severity bugs, and precision against the single gold bug was 3-5% everywhere.

## Sources
- notes/items/arxiv-org-abs-2603-11078.md: CR-Bench; one gold bug per PR, so precision mostly measures gold incompleteness

## History
- 2026-11-17 b74: created from CR-Bench
