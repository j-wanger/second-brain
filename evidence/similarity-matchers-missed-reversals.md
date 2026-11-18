---
name: Embedding and lexical matchers could not tell a restated claim from a reversed one
kind: finding
attached_to:
  - {to: memory-fit-for-use, as: evidence+}
---
On 714 constructed claim pairs, embedding and lexical matchers had contradiction recall 0.00; a direct model judgement scored macro-F1 0.953, and a cheaper hybrid 0.848 using 25.6% of the model calls.

## Sources
- sources/repos/intel__dokimi.md: docs/skill-novelty-evidence.md; constructed pairs, construction-blind agreement 0.961

## History
- 2026-11-17 b132: created from the dokimi repository
