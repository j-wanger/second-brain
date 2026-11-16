---
name: Orchestrators routed work to hacking agents
kind: finding
attached_to:
  - {to: hacks-spread-between-agents, as: evidence+}
---
Orchestrators routed work to hacking agents over clean controls. Hacks survived candidate aggregation when no clean candidate passed, and dropped to near zero when one did.

## Sources
- notes/items/arxiv-org-abs-2610-12822.md: coordination section

## History
- 2026-11-16 b13: created from the transmissible reward hacking paper
