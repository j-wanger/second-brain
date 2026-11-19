---
name: Behaviour on examples, not prompt text, predicted which merges were kept
kind: finding
attached_to:
  - {to: merge-variants-by-behaviour, as: evidence+}
---
Sixteen prompt-only features predicted merge acceptance at ROC-AUC 0.58 or below, while behavioural features from subsample results reached 0.987.

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: section 5
- sources/repos/ChongZZZZ__GEPA_MERGE.md: forensics_v3, 213 accepted vs 52 recovered rejected merges; a model judge rated rejected merges slightly clearer (d = -0.46)

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic
- 2026-11-17 b90: Sources line from the GEPA merge repo
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; it compares merge predictors, not search with and without an archive; it bears on the behaviour-based merge technique); attached to merge-variants-by-behaviour as evidence+
