---
name: Tag each score with the judges that made it; invalidate only those on a change
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Every score record carries the set of evaluator versions that affected it. When one changes, invalidate every record that depended on it, keep the rest, and re-score the invalidated ones lazily from cached outputs.

## Sources
- notes/items/arxiv-org-abs-2606-26294.md: Red Queen Gödel Machine selective erasure; OpenRQGM Archive.invalidate_slot marks records valid=False with the checkpoint and a reason

## History
- 2026-11-16 b17: created from the Red Queen Gödel Machine
