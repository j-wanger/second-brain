---
name: Count shell commands that write code files as edits
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Parse shell commands that write code files, such as redirections, tee and sed -i, as edits, keeping their order within the command, so an agent cannot dodge an edit-tool gate by editing through the shell.

## Sources
- sources/repos/BekirEfeoglu__proof-of-green.md: CHANGELOG.md; before the change an agent could edit with sed -i and stop without a test; other shell writes remain known limits

## History
- 2026-11-17 b89: created from the proof-of-green repo note
