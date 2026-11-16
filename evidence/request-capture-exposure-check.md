---
name: Check each arm's exposure from captured request bodies
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Put a recording proxy between harness and model provider and assert from the request bodies that each context element was exposed as declared: absent from every request, present in the first, or first seen after its trigger.

## Sources
- notes/items/gh-balanov-uncut.md: proposed by the note after bench/proof.py, which records every request to a scripted fake provider; not built

## History
- 2026-11-16 b20: created from UNCUT
