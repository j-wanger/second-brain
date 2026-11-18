---
name: One line in a writable settings file turned off every guard hook
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Probed on one coding-agent CLI, disableAllHooks true in the workspace or user settings files turned off every hook, including ones passed on the command line; pinning it false in the command-line settings held against all three files.

## Sources
- sources/repos/enes-alatas__spool.md: Claude Code 2.1.288 (#529); managed policy settings still outrank command-line settings

## History
- 2026-11-17 b123: created from the spool repo study
