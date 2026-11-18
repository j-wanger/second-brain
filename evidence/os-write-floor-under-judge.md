---
name: An OS write floor under the approval judge
kind: technique
attached_to:
  - {to: judgment-only-narrows-the-guard, as: technique}
---
Under any approval judge, let agent commands write only to the project, temp folders and package caches, with git hooks and config read-only, enforced by the OS sandbox, since a judge approving a test command never reads its script.

## Sources
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/confine/floor.ts and kyrn/docs/13-local-write-sandbox.md; Seatbelt on macOS, bubblewrap on Linux; the model is told when the sandbox refused a write (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
