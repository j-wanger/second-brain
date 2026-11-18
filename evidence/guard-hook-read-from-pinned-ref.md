---
name: Run a repository's guard hook from a pinned ref, not the working tree
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Run a repository's guard hook from the agent's user settings, reading the script and its data files from the clone's origin/main with git show, so edits the agent makes in its working tree do not change what guards it.

## Sources
- sources/repos/enes-alatas__spool.md: gh-body-guard.sh

## History
- 2026-11-17 b123: created from the spool repo study
