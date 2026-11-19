---
name: Many re-run green CI jobs had silently failed; in public issues, the top causes were artifacts, caches and ignored exit codes
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: no-silent-failure, as: evidence+}
---
Of 100 sampled green CI jobs rerun at the same commit, 58% were confirmed or likely silent failures; in 92 public issues, the top causes were artifact errors (26), caching (21) and ignored non-zero exit codes (17).

## Sources
- notes/items/arxiv-org-abs-2509-14347.md: a model judge gave first labels and the first author checked all 100; most fixes are GitLab Runner specific

## History
- 2026-11-16 b41: created from the silent CI failures study
- 2026-11-16 f-b41: renamed (verifier b41, log 5664): the causes come from 92 public issues, not the 100 sampled jobs
- 2026-11-19 b173: attached to no-silent-failure as evidence+ (owner cost-of-error decision); existing attachments kept
