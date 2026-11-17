---
name: Judge an excerpt by how often the agent fetches the full text
kind: technique
attached_to:
  - {to: shortened-context-keeps-next-action, as: technique}
---
Count how often the agent goes back for saved full output, whole-file or scoped: a recall means the excerpt was not enough, a whole-file recall undoes the saving, and above about 10% the cut is too aggressive.

## Sources
- sources/repos/DevMortimer__pi-warden.md: src/saver.ts, deterministic, no requests

## History
- 2026-11-17 b91: created from the pi-warden repository
