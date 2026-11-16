---
name: Setup agents gained little from context past 32k
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
For an environment-setup agent, a 32k context was enough; longer context added little success but more looping.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 Table 2

## History
- 2026-11-16 b17: created from SWE-rebench V2
