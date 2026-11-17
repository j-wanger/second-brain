---
name: Write invariants from the spec before reading the code
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Have the agent write natural-language invariants from the specification first, then read the implementation and turn each invariant into a property test, so the spec, not the code, decides what is checked.

## Sources
- notes/items/neurips-cc-virtual-2026-171477.md: Spec-Driven PBT method, from the abstract only

## History
- 2026-11-16 b57: created from Spec-Driven PBT
