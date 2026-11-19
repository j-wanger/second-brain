---
name: A workflow search beat hand-built workflows without a significance test
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Searching workflows as code for 20 rounds averaged 80.3 over six benchmarks, against 76.0 for the best hand-built workflow and 67.2 for an earlier search. Children were kept on a better mean of 5 runs, untested for significance.

## Sources
- notes/items/arxiv-org-abs-2410-10762.md: AFlow paper, small executor model with a stronger optimizer model; 20% validation split

## History
- 2026-11-16 b29: created from AFlow
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; searched against hand-built workflows, with no archive ablation; it shows quality moving with the workflow while the executor model is fixed); attached to record-harness-version as evidence+
