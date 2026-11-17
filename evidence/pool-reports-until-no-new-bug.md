---
name: Grow ground truth by pooling several models' confirmed reports
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
---
Run several strong models as testers, confirm or reject every new report, add the confirmed ones to the ground truth, and stop when no new non-duplicate bug appears.

## Sources
- notes/items/arxiv-org-abs-2609-00081.md: CATTest tool-competition pooling; ambiguous bugs were deleted and specs rewritten until annotators agreed, which tunes the set to them

## History
- 2026-11-17 b79: created from the CAT web-app testing benchmark; pooling many systems is a way to keep labels from favouring one
