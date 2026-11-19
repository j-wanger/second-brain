---
name: A third-party rerun scored far below a published memory result
status: dropped
kind: finding
attached_to: []
---
A third party reproduced a memory system at 38.38% against its claimed 92.32%, on one conversation of 152 questions.

## Sources
- sources/repos/dial481__locomo-audit.md: one external report on one conversation; the maintainers say tests work on their end; status open

## History
- 2026-11-17 b121: created from the locomo-audit repo study
- 2026-11-17 f-b121: dropped (verifier b121, log 16936: an unresolved reproduction gap does not show a scoring instrument failing silently, and no idea says published scores need an independent rerun)
- 2026-11-19 b169: moved from check-the-scoring-instrument to own-benchmark-errors-flatter (consolidation): a self-published score far above a third-party reproduction
- 2026-11-19 f-b169: verifier b169 (log 22732): b169 re-attachment undone: the item stays dropped as f-b121 ruled (an open single-conversation reproduction dispute shows no error in the maintainers' benchmark)
