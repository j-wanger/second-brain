---
name: After an escape, tell the test writer the clause, trigger and expected failure only
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a mutant escapes, the test writer is told only the requirement clause, the trigger and the expected failure, never the mutant's diff, so it fixes the gap without seeing the planted bug.

## Sources
- notes/items/arxiv-org-abs-2611-02440.md: Sec. 3.4, Algorithm 2

## History
- 2026-11-16 b27: created from SessionFarmer
