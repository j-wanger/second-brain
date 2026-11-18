---
name: Mark only tasks on different files with no open dependencies as parallel
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Emit tasks in a fixed line format where a [P] marker flags a task safe to run in parallel only if it touches different files and depends on no unfinished task, grouped by user story so each is independently testable.

## Sources
- sources/repos/github__spec-kit.md: templates/commands/tasks.md; a prompt rule, not checked in code

## History
- 2026-11-17 b128: created from the Spec Kit repo study
