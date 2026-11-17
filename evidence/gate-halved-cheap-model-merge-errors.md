---
name: A deterministic gate cut a cheap model's wrong merges
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Behind a deterministic merge-verification gate, a cheap model's merges were wrong 9.5% of the time, against 22.0% without the gate.

## Sources
- notes/items/gh-ataraxy-labs-weave.md: a comment in crates/weave-cli/src/land.rs; self-reported, method unstated, unverified
- sources/repos/Ataraxy-Labs__weave.md: land.rs comment, blind evaluation; model, sample size and trials not stated; one rule added after the evaluation

## History
- 2026-11-17 b82: created from the weave repo study
- 2026-11-17 b88: Sources line from the weave repo copy; statement unchanged
