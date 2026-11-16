---
name: Keep a planted bug only if a specification test kills it
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Each planted bug must be killed by at least one reference test that uses only the public interface and asserts specified behaviour; a bug no such test can kill is dropped or rewritten.

## Sources
- notes/items/arxiv-org-abs-2102-11378.md: proposed by the note from the paper's equivalent and unproductive-killable classes; unmeasured

## History
- 2026-11-16 b25: created from Practical Mutation Testing at Scale
