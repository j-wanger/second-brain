---
name: Telling the reviewer what changed shrank retry rounds
kind: finding
attached_to:
  - {to: review-delta-carry-findings, as: evidence+}
---
Telling a commit reviewer which staged paths changed since its last audit made retry rounds fall from 94k to 36k to 29k tokens; context pulled in is re-read on each cold turn, about 117k against 40k warm.

## Sources
- sources/repos/rladr-org__reviewer-agent.md: a code comment citing a maintainer-local cost plan not in the tree; sample size, model and measurement method not stated

## History
- 2026-11-18 b153: created from the reviewer-agent repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to review-delta-carry-findings (consolidation): a measured result of delta-only re-review
