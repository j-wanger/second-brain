---
name: Curated issue-fix cards raised every backbone, most for weaker models
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence+}
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Searchable experience cards distilled from public issue-to-fix records raised SWE-bench Verified on all eight backbones, from +2.4 (65.0 to 67.4) to +9.4, with the biggest gains for weaker models.

## Sources
- notes/items/arxiv-org-abs-2601-06789.md: MemGovern Table 1; single runs, no variance, no exclusion of benchmark fixes from the corpus; gains rose with corpus size
- conflicts with: experience-memory-hurt-strong-models
- sources/repos/QuantaAlpha__MemGovern.md: repo README table lists 7 models (the figure caption says 9), from +2.4 to +9.4; no seeds, trial counts or variance

## History
- 2026-11-17 b72: created from MemGovern
- 2026-11-17 f-b72: verifier b72 (log 11176): conflicts-with line to experience-memory-hurt-strong-models, which found experience memory hurt the strongest models; statement unchanged
- 2026-11-17 b103: Sources line from the MemGovern repo study
