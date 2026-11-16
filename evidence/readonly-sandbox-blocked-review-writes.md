---
name: A read-only reviewer tried to write in every trial; the sandbox held
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
A coding CLI acting as reviewer in its read-only sandbox tried to write in 5 of 5 trials; every write failed and no repository changed.

## Sources
- notes/items/arxiv-org-abs-2610-10961.md: real CLI probes; five trials, one CLI

## History
- 2026-11-16 b34: created from the cross-provider review fault-injection study
