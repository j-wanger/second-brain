---
name: Bind each mutant to one requirement clause and to the test that must kill it
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Write mutants of the reference that each break exactly one requirement clause, recording a trigger and the wrong behaviour; require a test bound to that clause to kill it, giving a test-to-requirement score.

## Sources
- notes/items/arxiv-org-abs-2611-02440.md: Sec. 3.4, up to 5 mutants per task; the test writer never sees the mutants; LLM-built pipeline, no public code
- notes/items/arxiv-org-abs-2610-13065.md: sections 2.1-2.3; 73% of mutants are killed by exactly one reference test; each mutant costs an agent call
- notes/items/arxiv-org-abs-2609-04167.md: constraint mutants keep the main behaviour but break one engineering rule (warn once, missing vs empty, idempotence, argument order)

## History
- 2026-11-16 b27: created from SessionFarmer
- 2026-11-16 b34: Sources line from the TestSuiteBench paper
- 2026-11-16 b42: source added from the review-constraint test paper
