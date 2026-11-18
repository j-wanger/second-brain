---
name: A gate holds only if its passing run is stamped after the last invalidator
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
A gate counts only if its exit-0 run is stamped later than the last event that invalidates it. A latched 'ran once' condition never goes stale, so it keeps passing after the work changes.

## Sources
- notes/items/gh-eunomia-bpf-actplane.md: ActPlane's rule conditions: plain after latches, since goes stale, exits 0 needs a passing run
- sources/repos/eunomia-bpf__ActPlane.md: taint_engine.bpf.h satisfies 'after X since Y' iff the gate's epoch exceeds every invalidator's; test-before-commit blocks git commit after a write to src

## History
- 2026-11-16 f-b45: created (verifier b45, log 6560): moved out of fresh-check-ledger-before-judge, whose judge and zero-test catch ActPlane lacks
- 2026-11-17 b124: Sources line from the ActPlane repo study
