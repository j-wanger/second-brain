---
name: Attach each command record to the commit it produced
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Record each command the agent ran (command, exit code, stdout, stderr) as a git note on the commit it produced, so the run log stays keyed to the output it describes and cannot drift from it.

## Sources
- notes/items/gh-dagger-container-use.md: environment/note.go writes under refs/notes/container-use; the log covers only commands sent through its tools
- sources/repos/dagger__container-use.md: repo study: every command and file change is auto-committed to the environment's branch, even when the command fails; operation logs and container state go to two notes refs

## History
- 2026-11-16 b21: created from container-use
- 2026-11-17 b121: Sources line from the container-use repo study
