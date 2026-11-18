---
type: feature
name: "Brain layer free of project content"
project: second-brain
status: built
implemented_in: ["scripts/lint.py", "scripts/store.py", "PROCESS.md"]
governed_by:
  - {concept: lesson-states-the-class-not-the-case, status: partial, how: "Statements must hold for anyone building agents; how an idea applies to one project goes to applies.md. Lint catches names only; case-specific wording is caught by the verifier's layer kind.", check: "./sb lint"}
  - {concept: deterministic-baseline-first, status: met, how: "Project and person names and we/our/us in statements fail lint in concepts, evidence and hubs.", check: "./sb lint"}
---
Generalizable ideas and project-specific content live in separate layers; lint fails project or person names in the brain layer, and project uses go to consumption/projects.

## Gaps
- lesson-states-the-class-not-the-case: code checks names, not whether a statement is stated for its class.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: governed by lesson-states-the-class-not-the-case and deterministic-baseline-first
