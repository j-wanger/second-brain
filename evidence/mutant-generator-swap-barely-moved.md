---
name: Swapping the mutant generator barely moved the scores
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence-}
---
Swapping the model that generates mutants for two others moved the detection metric under 1.5 points, with rank correlation 0.93-0.96.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation App. D.2; covers the generator only, not the self-play filter that selects mutants with one model's suites
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md: final PDF, App. D.2; every confidence interval covers zero; shows stable rankings, not unbiased absolute difficulty
- sources/repos/Sunny4Coding__SWE-Mutation.md: acl.tex, test repair on Claude Code, 500 instances; stronger generators made slightly harder mutants

## History
- 2026-11-16 b25: created from SWE-Mutation
- 2026-11-16 b29: Sources line from the SWE-Mutation final PDF note; statement unchanged
- 2026-11-17 b105: Sources line from the SWE-Mutation repo study
