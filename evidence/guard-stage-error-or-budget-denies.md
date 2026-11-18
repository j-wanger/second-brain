---
name: A guard stage that throws or runs over its work budget denies
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Run a command guard as fixed ordered stages (input validation, policy-file, git-metadata and secret protection, command analysis); an exception in any stage becomes a deny, and analysis over its work cap denies with "simplify or split it".

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: src/gate/pipeline.ts (failedClosedEvaluation) and src/core/budget.ts; read in code, not run
- sources/repos/kenryu42__cc-safety-net.md: budget.ts caps recursion depth at 10, wrapper peeling at 20 and derived tokens at 16,384; an over-budget or unexpected analyzer error denies with a message saying the command is not at fault

## History
- 2026-11-16 b37: created from CC Safety Net
- 2026-11-18 b135: Sources line from the cc-safety-net repo study; statement unchanged
