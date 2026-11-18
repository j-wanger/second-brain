---
name: Grade a child agent's work at stated evidence levels the host decides
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Accept a child agent's work at a stated level: attested (a structured self-report), checked (host-side structural checks), or verified (the host runs commands). Command success the child reports never counts as verification.

## Sources
- notes/items/gh-nicobailon-pi-subagents.md: acceptance gates in one pi extension; read, not run
- sources/repos/cyrusagents__cyrus.md: orchestrator.md requires each child to return verification commands and expected outcomes; the parent runs them in the child's worktree before merging (unmeasured)
- sources/repos/nicobailon__pi-subagents.md: src/runs/shared/acceptance.ts; verified with no verify commands configured fails, and a failed or timed-out verify run rejects; a further reviewed level exists

## History
- 2026-11-16 b14: created from pi-subagents
- 2026-11-17 b121: Sources line from the Cyrus repo study
- 2026-11-18 b144: Sources line from the pi-subagents repo
