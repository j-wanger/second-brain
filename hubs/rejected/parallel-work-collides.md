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

## Verifier b33 (2026-11-16)

Rejected: missing-information already covers single-writer-agents by its own placement rationale, so only one proposed idea (parallel-tasks-collide-in-shared-files) lacks a hub sentence, short of the two the rule needs; the sentence also builds in "the merged result is something no single agent checked". Keep parallel-tasks-collide-in-shared-files in its closest hub with the store_gap until a second uncovered idea arrives. If re-proposed, drop the built-in consequence: "When several agents change one task or repository at once, their changes conflict or overwrite each other."

## Decision (2026-11-16 f-b33)

Rejected on the verifier's finding; parallel-tasks-collide-in-shared-files stays under missing-information.
