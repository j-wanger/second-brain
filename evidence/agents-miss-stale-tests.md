---
name: Agents rarely find tests that still pass but no longer check the change
kind: finding
attached_to:
  - {to: propagate-invalidation, as: evidence+}
---
Agents asked to find stale tests after a code change (tests still passing but no longer checking the changed behaviour) scored F1 33 to 37 in every setup: no test fails, so nothing prompts a look.

## Sources
- notes/items/arxiv-org-abs-2605-06125.md: TEBench; stale labels from a JaCoCo coverage gap between versions

## History
- 2026-11-16 b33: created from TEBench
