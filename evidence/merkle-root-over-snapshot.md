---
name: Commit each file snapshot to one Merkle root
kind: technique
attached_to:
  - {to: snapshot-before-destructive-action, as: technique}
---
Commit each filesystem snapshot to a Merkle root over path-bound file hashes, so any change to a path or its content changes the root, giving tamper-evidence of what an agent modified alongside restore.

## Sources
- sources/repos/nolabs-ai__nono.md: crates/nono/src/undo/merkle.rs; signing the root with a hardware key is described as future work (unmeasured)

## History
- 2026-11-18 b144: created from the nono repo
