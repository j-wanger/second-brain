---
name: Read every isolation setting back in a probe
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Keep every isolation setting of a run, such as network off or read-only mounts, in a probe that reads the resulting state back, not only in the launch command that set it.

## Sources
- notes/items/gh-actions-runner-images-issues-14326.md: the note author's proposal after a setter reported success while changing nothing
- notes/items/gh-anthropics-sandbox-runtime.md: on Windows, start-up runs probe connects as the sandbox account and refuses to start if any gets out

## History
- 2026-11-16 b11: created from runner-images issue 14326
- 2026-11-16 b20: Sources line from sandbox-runtime
