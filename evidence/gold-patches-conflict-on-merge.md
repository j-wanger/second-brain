---
name: Correct patches for features from one change conflicted
status: dropped
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Gold patches for two features carved from one pull request conflicted under plain git merge in 499 of 652 pairs (76.5%), though each passed its own tests.

## Sources
- sources/repos/cooperbench__CooperBench.md: dataset/gold_conflict_report.json; one sweep of gold patches, not agent patches

## History
- 2026-11-17 b120: created from the CooperBench repo study
- 2026-11-17 f-b120: dropped (verifier b120, log 16813: the pairs were chosen from one pull request to edit the same files, so the 76.5% says nothing about how often separate tasks collide)
