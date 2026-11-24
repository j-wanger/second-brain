---
name: Carry budget standing in the newly appended prompt, not the leading instructions
kind: technique
attached_to:
  - {to: state-budget-standing-each-cycle, as: technique}
---
Carry current token-budget usage in each newly appended goal prompt instead of rewriting the leading system instructions, and keep mutable token, iteration and elapsed-time counters out of the persisted goal contract.

## Sources
- sources/repos/narumiruna__pi-extensions.md: packages/pi-goal/README.md; unmeasured

## History
- 2026-11-24 b182: created from the pi-extensions repo study, item 29
