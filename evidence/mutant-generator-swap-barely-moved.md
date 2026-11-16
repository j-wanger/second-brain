---
name: Swapping the mutant generator barely moved the scores
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence-}
---
Swapping the model that generates mutants for two others moved the detection metric under 1.5 points, with rank correlation 0.93-0.96.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation App. D.2; covers the generator only, not the self-play filter that selects mutants with one model's suites

## History
- 2026-11-16 b25: created from SWE-Mutation
