---
name: Rule-based mutants did not separate test writers; agentic ones did
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
Rule-based mutants were killed at 56-75% with models clustered together; agent-written mutants were killed at 26-64% and spread the models apart.

## Sources
- notes/items/arxiv-org-abs-2605-22175.md: SWE-Mutation Table 5; the text gives 85.40% where the table gives 75.43

## History
- 2026-11-16 b26: created from SWE-Mutation
