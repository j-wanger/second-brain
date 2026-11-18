---
name: Keep rules in a registry, re-inject them verbatim, then enforce
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Against rule loss in compaction: keep rules in an external registry, re-inject them verbatim after compaction, then enforce them at runtime.

## Sources
- notes/items/arxiv-org-abs-2608-11392.md: the paper's fix chain; a "preserve all user instructions" summary prompt was written but never called, so that mitigation went untested
- sources/repos/alanaqrawi__guardrail-survival-under-compaction.md: the paper's mitigation: check each registered rule's target and restricted action against the summary, since a presence check is not a safety check

## History
- 2026-11-17 b84: created from the guardrail survival under self-summarization paper
- 2026-11-17 b111: Sources line from the guardrail-survival reproduction repo; statement unchanged
