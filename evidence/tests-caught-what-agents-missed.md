---
name: "Agents missed most of their own mistakes; tests caught them"
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Software agents missed 76% of their own mistakes yet solved 72% of tasks, because tests and tracebacks caught the errors; noticing a mistake did not raise recovery (76% vs 76%).

## Sources
- notes/items/arxiv-org-abs-2609-17930.md: SWE runs of a v1 preprint; numbers preliminary

## History
- 2026-11-16 b42: created from the first-mistake localization preprint
