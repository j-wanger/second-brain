---
name: Pin each session to resolved revisions of its skills and memory
kind: technique
attached_to:
  - {to: pin-installed-agent-tooling, as: technique}
---
Store managed skills and memory as immutable revisions, and have each session record the resolved revision ID and content digest, never a moving channel such as latest, so restores are reproducible and later edits do not change a running session.

## Sources
- sources/repos/open-inspect__background-agents.md: docs/plans/managed-skills.md and docs/MEMORY.md; directives and catalog entries keep pinned revisions through sandbox restarts and restores (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
