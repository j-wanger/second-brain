---
name: Ask for alternative fixes once a patch passes
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Once a patch passes all tests, prompt again with the list of passing patches and ask for an alternative fix, since passing the tests does not make a patch correct.

## Sources
- notes/items/arxiv-org-abs-2304-00385.md: Section 3.3; needs many cheap single-line tries
Sources
History

## History
- 2026-11-16 b49: created from ChatRepair
- sources/repos/Aric3__an-implementation-of-chatrepair.md: each alternative is a fresh single-turn prompt listing all plausible patches so far; validated duplicates are counted and not kept
- 2026-11-17 b88: Sources line from a ChatRepair reimplementation repo; statement unchanged
