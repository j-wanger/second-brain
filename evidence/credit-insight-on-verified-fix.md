---
name: Credit a note as an insight only after its predicted fixes are verified
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Have each generation's note predict which failures its change fixes; once those fixes are verified, credit the note as an insight in append-only records, so credit accumulates across the lineage and later mutators can consult and cite it.

## Sources
- sources/repos/simple-agent-lab__RSIHub.md: library/reflect/credit.py; folding op lines by id gives current state; it never rewrites the playbook (unmeasured)

## History
- 2026-11-18 b155: created from the RSIHub repo study
