---
name: Per-row model calls hit a fixed rate quota
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A per-row model categorization engine was throttled by a non-adjustable 20 requests per minute quota and was replaced by one that skips rows settled by the user's history and calls the model once per distinct description.

## Sources
- sources/repos/AlexITC__expense-tracker.md: StatementSuggestionsService.scala and JevStatementSuggestionsService.scala; an operational observation on one model and inference profile; no load figures or comparison given

## History
- 2026-11-17 b87: created from the expense-tracker repo note
