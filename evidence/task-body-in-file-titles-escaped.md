---
name: Put the task body in a file and escape untrusted titles in prompt commands
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Write the task's untrusted body to a file in the worktree and have the prompt only point to it; any untrusted title interpolated into a shell command in the prompt is collapsed to one line and escaped.

## Sources
- sources/repos/jonwiggins__optio.md: prompt-template.ts TASK_FILE_PATH and shellSafeTitle (unmeasured)

## History
- 2026-11-17 b134: created from the Optio repo study
