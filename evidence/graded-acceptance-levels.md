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

## History
- 2026-11-16 b14: created from pi-subagents
- 2026-11-17 b121: Sources line from the Cyrus repo study
- 2026-11-18 b144: Sources line from the pi-subagents repo
- 2026-11-18 f-b144: nicobailon__pi-subagents line removed (verifier b144, log 19442): the gh-nicobailon-pi-subagents line already sources these acceptance gates; a paper and its own repo, or a second study of one repository, is not a second source
