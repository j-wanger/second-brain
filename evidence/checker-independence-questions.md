---
name: Ask what the checker knows that the producer did not make
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Judge a check's independence by asking what it knows that the producer did not make, and whether it has separate authority, a separate failure domain and an action on failure; if everything is shared, the check is circular.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: references/verification-and-trust.md; unmeasured

## History
- 2026-11-16 b37: created from deslop
