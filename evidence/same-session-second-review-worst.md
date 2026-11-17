---
name: A second review pass in the same session did worst
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On 150 planted errors, review F1 was 32.3 for a cross-model reviewer, 28.6 for a fresh same-model session, 27.1 for self-review and 21.7 for a second pass in the same session; only that pass differed significantly from the fresh session.

## Sources
- notes/items/arxiv-org-abs-2610-01471.md: Table 2; single author, not peer reviewed; the matcher credits location-only hits; family confounded with capability
- sources/repos/SongT-50__ccr.md: the author's repo README still cites the pre-audit 28.6 vs 24.6 (p=0.008), which the paper's audit cut to a non-significant 1.5pp gap

## History
- 2026-11-16 b65: created from the cross-model review paper
- 2026-11-17 f-b105: Sources line from the ccr repo study, in place of the dropped fresh-context-review-beat-same-context (verifier b105, log 15077)
