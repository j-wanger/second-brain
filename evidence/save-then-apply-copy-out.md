---
name: Save the sandbox's work before applying it to the host
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Copy work out of a sandbox in two phases: first save every artifact (commits as patches, uncommitted diffs, untracked files) to a timestamped folder, then apply. On failure, keep the folder and print recovery commands.

## Sources
- notes/items/gh-mattpocock-sandcastle.md: Sandcastle's syncOut; unmeasured

## History
- 2026-11-16 b22: created from Sandcastle
