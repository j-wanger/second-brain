---
name: Retrieval recall tracked success loosely, and extra context cost reasoning
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Across models, recall of gold context correlated with Pass@1, models favoured recall over precision, and extra context cost reasoning. The note judges the link loose, and separately says the gold set is not minimal.

## Sources
- notes/items/arxiv-org-abs-2602-05892.md: ContextBench results; the loose link is the note's reading

## History
- 2026-11-17 b80: created from ContextBench
- 2026-11-17 f-b80: statement reworded (verifier b80, log 12255): the source lists the loose link and the non-minimal gold set as separate points, not cause and effect
- 2026-11-19 b169: moved from keep-loaded-context-small to separate-retrieval-from-use (consolidation): retrieval recall tracked pass only loosely; already on separate-retrieval-from-use
