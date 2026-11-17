---
name: Accept a task only on a verify record matching the current tree
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Each verify run records command, exit and a fingerprint of HEAD, diff and untracked files, recomputed after the runs; a verify that changed the tree voids the batch. A task passes only on exit 0, same command, current fingerprint.

## Sources
- notes/items/gh-mictx-spec-harness.md: scripts/spec_verify.py and runs.jsonl; the agent can edit the runs file, so the note rates CI on the tip stronger
- sources/repos/MicTx__spec-harness.md: repo study of spec_verify.py; stale evidence when command or fingerprint changed, and a verify that changed the tree is an error

## History
- 2026-11-16 b37: created from spec-harness
- 2026-11-17 b99: Sources line from the spec-harness repo study
