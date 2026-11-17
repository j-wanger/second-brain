---
name: Divide a diff-similarity reward by the larger file count
kind: technique
attached_to:
  - {to: flag-unrequested-changes, as: technique}
---
In a repair reward built from per-file similarity to the reference diff, divide the sum by the larger of the reference's and the generated diff's file counts, so touching extra files, or too few, lowers the reward.

## Sources
- sources/repos/ASSERT-KTH__agentic-evals-lab.md: src/rewards/diff.py, per-file SequenceMatcher similarity; the comment names it a guard against reward hacking

## History
- 2026-11-17 b86: created from agentic-evals-lab
