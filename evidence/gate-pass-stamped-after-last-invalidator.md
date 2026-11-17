---
name: A gate holds only if its passing run is stamped after the last invalidator
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
A gate counts only if its exit-0 run is stamped later than the last event that invalidates it. A latched 'ran once' condition never goes stale, so it keeps passing after the work changes.

## Sources
- notes/items/gh-eunomia-bpf-actplane.md: ActPlane's rule conditions: plain after latches, since goes stale, exits 0 needs a passing run

## History
- 2026-11-16 f-b45: created (verifier b45, log 6560): moved out of fresh-check-ledger-before-judge, whose judge and zero-test catch ActPlane lacks
