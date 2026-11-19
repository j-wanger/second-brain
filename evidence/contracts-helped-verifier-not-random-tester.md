---
name: "Contracts helped a symbolic verifier find real bugs, not a random tester"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: mixed}
---
On 31 real bugs, a symbolic verifier with contracts found 14 against 3-5 with postconditions only; a random/search tester gained nothing (7-8 against 6-9), spending its budget satisfying preconditions.

## Sources
- notes/items/arxiv-org-abs-2510-12702.md: Table 3, Python-by-Contract; Python only

## History
- 2026-11-16 b55: created, from the NL2Contract paper note
- 2026-11-18 x: attached both for and against checker-sees-intent-not-code; now one mixed attachment (owner ruling: mixed type)
