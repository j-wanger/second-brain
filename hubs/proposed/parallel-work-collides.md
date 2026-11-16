---
type: problem
name: parallel work collides
---
When several agents change the same work or repository at once, their changes conflict or silently overwrite each other, and the merged result is something no single agent checked.

## Ideas that would sit under it
- single-writer-agents (several agents on one task: parallel writers conflict on unstated choices)
- parallel-tasks-collide-in-shared-files (separate tasks on one repository: conflicts at merge, mostly in shared bookkeeping files)

## Checked against
Closest existing hub, missing-information: "When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking." A merge conflict between two correct, fully informed changes is not a guessed answer; the failure is concurrent writes to shared state, which no hub sentence names.
