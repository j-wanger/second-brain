---
name: A guard stage that throws or runs over its work budget denies
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Run a command guard as fixed ordered stages (input validation, policy-file, git-metadata and secret protection, command analysis); an exception in any stage becomes a deny, and analysis over its work cap denies with "simplify or split it".

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: src/gate/pipeline.ts (failedClosedEvaluation) and src/core/budget.ts; read in code, not run

## History
- 2026-11-16 b37: created from CC Safety Net
