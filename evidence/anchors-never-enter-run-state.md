---
name: Keep private anchors out of everything the search persists
kind: technique
attached_to:
  - {to: judge-grader-on-anchor-not-downstream, as: technique}
---
Load private anchor examples only at run time, never into workspace files, prompts, configs, checkpoints or history; persist only their id, version and fingerprint, show proposers a view without validation caches, and fail an audit if examples were serialized.

## Sources
- sources/repos/DreamFallenFlowers__OpenRQGM.md: docs/architecture.md, engine.py _workspace_view and audit_run.py; read, not run

## History
- 2026-11-17 b92: created from the OpenRQGM repo study
