---
name: Commit each file snapshot to one Merkle root
status: dropped
kind: technique
attached_to:
  - {to: snapshot-before-destructive-action, as: technique}
---
Commit each filesystem snapshot to a Merkle root over path-bound file hashes, so any change to a path or its content changes the root, giving tamper-evidence of what an agent modified alongside restore.

## Sources
- sources/repos/nolabs-ai__nono.md: crates/nono/src/undo/merkle.rs; signing the root with a hardware key is described as future work (unmeasured)

## History
- 2026-11-18 b144: created from the nono repo
- 2026-11-18 f-fix-b147: dropped (verifier fix-b147, log 19513): verifier fix-b147 missed item, applying verify-b144 log 19513 (wrong in all runs), which the f-b144 fix neither applied nor logged: the nono note line on snapshot-before-destructive-action already holds its Merkle-tree snapshots, and tamper-evidence is not undo
