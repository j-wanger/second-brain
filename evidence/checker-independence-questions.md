---
name: Ask what the checker knows that the producer did not make
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Judge a check's independence by asking what it knows that the producer did not make, and whether it has separate authority, a separate failure domain and an action on failure; if everything is shared, the check is circular.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: references/verification-and-trust.md; unmeasured
- notes/items/arxiv-org-abs-2609-28216.md: Agile-V's independence classes I0-I4; a second AI call is context- or role-separated, not authority-separated (design paper)
- sources/repos/MrZoyo__deslop-GPT.md: repo study; the README asks whether the verifier can fail independently of the producer or shares its information and failure domain

## History
- 2026-11-16 b37: created from deslop
- 2026-11-17 b71: Sources line from the Agile-V paper
- 2026-11-17 b99: Sources line from the deslop repo study
