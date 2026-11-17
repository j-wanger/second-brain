---
name: Two parallel spec changes silently lost a scenario at archive
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Under requirement-level replace semantics, two parallel changes to one requirement lost data: archiving the second silently dropped the scenario the first had added, with no warning; a base fingerprint check was proposed, not built.

## Sources
- sources/repos/Fission-AI__OpenSpec.md: one observed pair; the fix (store a base hash, abort archive on divergence) is a plan, absent from the archive code at this commit

## History
- 2026-11-17 b93: created from the OpenSpec repo study
