---
type: feature
name: "Concept Atlas (reading and sign-off)"
project: second-brain
status: built
implemented_in: ["site/template.html", "scripts/build.py"]
governed_by:
  - {concept: derived-knowledge-checkable-against-origin, status: met, how: "Every idea links to its source notes and their URLs.", check: "manual"}
  - {concept: write-provenance-gate, status: met, how: "Only the owner can write sign-off state (database rule write: owner).", check: "Artifact capabilities"}
  - {concept: knowledge-moves-between-layers, status: partial, how: "Ideas move up into sign-off; nothing moves back down when no longer needed.", check: "none"}
---
A graph page of hubs, ideas, evidence, sources and projects, where the owner reads and signs off ideas; sign-off lives in the page database.

## Gaps
- knowledge-moves-between-layers: Ideas move up into sign-off; nothing moves back down when no longer needed.

## History
- 2026-11-16 s2: created from the process audit
