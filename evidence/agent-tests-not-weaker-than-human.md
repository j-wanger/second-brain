---
name: Tests an agent wrote while building a project were not weaker than human tests
status: dropped
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence-}
---
Tests Claude wrote while building a project caught 96.6% of historical reverts, against 97.7% and 95.4% for two human projects; per-commit mutant kill rates were 53.2%, 48.0% and 45.0%. A non-inferiority result.

## Sources
- notes/items/arxiv-org-abs-2608-15188.md: Leith 2026; one author, the AI corpus is his own project, Python and Claude only, small base rates; human tests are also written by the code's authors

## History
- 2026-11-16 b26: created from the Claude-authored tests study
- 2026-11-16 f-b26: marked dropped (verifier b26, log 3374): human project tests are also written by the code's authors, so the comparison is maker against maker and cannot limit independent-verifier; no other idea's statement is tested by it
