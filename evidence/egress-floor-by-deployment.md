---
name: Pick the sandbox's egress deny floor from where it runs
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Set the egress deny floor by deployment: locally, block cloud metadata and the host's loopback, a path to host services; on multi-tenant nodes also block internal ranges, set explicitly so the floor never silently weakens.

## Sources
- sources/repos/smol-machines__smolvm.md: crates/smolvm-network/src/egress.rs; the docs say metadata is blocked in every mode, but the code also has an off floor that blocks nothing (unmeasured)

## History
- 2026-11-18 b157: created from the smolvm repo study
