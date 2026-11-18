---
name: Drop review comments that hand over the fix
kind: technique
attached_to:
  - {to: close-easier-paths-to-the-goal, as: technique}
---
When building a review benchmark from human comments, a model filter drops comments that give a near-verbatim code fix, since an item that can be passed by transcription does not measure review ability.

## Sources
- sources/repos/c-CRAB-Benchmark__dataset.md: pipeline/comment_filter.py; unmeasured

## History
- 2026-11-17 b117: created from the c-CRAB dataset repo
