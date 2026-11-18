---
name: A failing gate command turns the agent into a failed agent
status: dropped
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Attach a shell gate, such as the test command, to a workflow agent; a non-zero exit makes it a failed agent whose error is the command output, so the result is verified by running, not claimed by a model.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/workflow/runtime.ts and docs/workflows.md; no new state or entry type, existing failure handling reads it (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
- 2026-11-18 f-b160: dropped (verifier b160, log 21264): gate-in-worktree-before-cleanup already rests on this repository's workflow gate on the same idea; a second study of one repository is not a second source
