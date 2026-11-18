---
name: Run each review check in its own worktree; its patch is the verdict
kind: technique
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: technique}
---
Run each review check as an agent in a temporary worktree mirroring the user's tree, with that state committed first, so the captured diff is only the agent's edits: no edits means pass, a patch means fail.

## Sources
- sources/repos/continuedev__continue.md: extensions/cli/src/commands/review; the diff in the prompt is cut at 50KB with a note to read only the changed files, and pre-existing issues are out of scope; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
