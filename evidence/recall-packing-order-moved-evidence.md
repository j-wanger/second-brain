---
name: Packing order and query expansion moved how much evidence recall kept
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
---
Packing the recall budget query-first made 9 of 11 page-evidence questions complete against 1 of 11, but lost a forced fact case; conditional query expansion kept complete evidence on 31 of 48 questions against 46 for the original query.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval/ATTENDANCE_RECALL_EVALUATION.md; synthetic development cases, keyword fallback; measures retained evidence, not answers

## History
- 2026-11-17 b126: created from the gbrain repo study
