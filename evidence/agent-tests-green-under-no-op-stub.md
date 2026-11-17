---
name: Agent-written tests often stayed green when the code was stubbed out
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On SWE Atlas test writing, models passed a stub-mutation check more often than must-have comprehensiveness rubrics; the main failure was weak assertions that stay green under a no-op stub. Tests rarely checked what must not happen or stay unchanged.

## Sources
- notes/items/arxiv-org-abs-2605-08366.md: section 2.1.2 results; better models wrote fewer, more targeted tests

## History
- 2026-11-16 b56: created from SWE Atlas
