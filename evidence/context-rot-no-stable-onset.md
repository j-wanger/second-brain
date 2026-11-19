---
name: A context-length failure did not recur on replay
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
  - {to: measure-effective-context-length, as: evidence-}
---
Probing where long context starts to break a coding agent found no stable onset length: a failure at 90K chars vanished on replay.

## Sources
- notes/items/arxiv-org-abs-2607-17937.md: sec. 5.1; n = 10 per cell, exploratory

## History
- 2026-11-16 b59: created from the context-rot white-box study
- 2026-11-18 f-assess: attached to measure-effective-context-length as evidence- (assessment item 2); no stable onset length was found on replay, so a single threshold length was not reproducible at n = 10; existing attachments kept, as the finding still bears on them
