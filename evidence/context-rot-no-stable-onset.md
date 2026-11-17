---
name: A context-length failure did not recur on replay
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Probing where long context starts to break a coding agent found no stable onset length: a failure at 90K chars vanished on replay.

## Sources
- notes/items/arxiv-org-abs-2607-17937.md: sec. 5.1; n = 10 per cell, exploratory

## History
- 2026-11-16 b59: created from the context-rot white-box study
