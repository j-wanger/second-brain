---
name: Flag a run that claims done but wrote nothing
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Flag deterministically a run that claims done after reads but no writes, such as a build ending with zero commits since its starting commit (the note's inferred mapping, untested).

## Sources
- notes/items/arxiv-org-abs-2606-09863.md: the note's mapping of the reads-no-writes signature

## History
- 2026-11-16 b62: created, from arXiv 2606.09863 as read by the note
