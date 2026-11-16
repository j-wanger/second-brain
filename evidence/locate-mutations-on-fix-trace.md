---
name: Plant mutations where the failing tests run
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: planted-ground-truth, as: evidence+}
---
Limit mutation to files the reference fix touched, laying the fail-to-pass test trace on the call graph. In an ablation, 15% of mutants tripped a fail-to-pass test without this step and 69% with it.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation Locate, sec 3.1.2 and App. D.1
- notes/items/arxiv-org-abs-2605-22175.md: SWE-Mutation sec 3.1.2, App. D.1 (the 15% to 69% ablation)
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md: final PDF, App. D.1

## History
- 2026-11-16 b25: created from SWE-Mutation
- 2026-11-16 m-b23: merged fix-region-mutants-reach-tests into this item (same SWE-Mutation Locate ablation (15% to 69%), created in parallel by b26 from the arXiv note of the same paper); its Sources line and attachment moved here; statement unchanged
- 2026-11-16 b29: Sources line from the SWE-Mutation final PDF note; statement unchanged
