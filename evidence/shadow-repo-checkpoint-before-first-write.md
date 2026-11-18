---
name: Snapshot into a shadow git repository before the first write of a turn
kind: technique
attached_to:
  - {to: snapshot-before-destructive-action, as: technique}
---
Snapshot rewind checkpoints into a separate shadow git repository per project before a turn's first file-changing tool call, dropping every inherited GIT_ variable first so a snapshot can never write the user's real index.

## Sources
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/checkpoint/git.ts and kyrn/docs/features/checkpoints.md; read-only turns take no snapshot, and a misclassified call only adds one (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
