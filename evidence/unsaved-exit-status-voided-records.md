---
name: Unsaved per-attempt exit status forced a restart from zero
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
---
A defect found after 25 review records could not be scoped, because exit status was not saved per attempt, so collection restarted at zero.

## Sources
- notes/items/arxiv-org-abs-2610-10961.md: the nonzero-exit false success, found after collection began

## History
- 2026-11-16 b34: created from the cross-provider review fault-injection study
