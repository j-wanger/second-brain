---
name: Revert a debugger edit if the whole generated suite passes less
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
The debugger sees one failing test; after each edit, run all generated tests and revert the edit if the pass rate on the whole set falls. Stop when all pass, under a round cap.

## Sources
- notes/items/arxiv-org-abs-2502-01619.md: UTDebug Algorithm 2, 3 rounds; the paper says an edit is kept only if the pass rate rises, but the code reverts only on a strict drop, so ties are kept; without a cap the loop can cycle on a wrong expected value (note's inference)
- sources/repos/archiki__UTGenDebug.md: mbpp_utdebug.py backtracks to the last round's code, without adding the feedback turn, when the generated-test pass rate falls below the tracked rate

## History
- 2026-11-16 b13: created from UTGen/UTDebug
- 2026-11-17 b114: Sources line from the UTGenDebug repo
