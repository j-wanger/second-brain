---
name: Append a deterministic evidence block after compaction
kind: technique
attached_to:
  - {to: compaction-carries-the-next-action, as: technique}
---
After compaction, append at most 2000 characters built by code to the next system prompt: failed calls with error lines marked do not retry unchanged, the last passing check and whether code changed since, holds, saved-output paths and the task.

## Sources
- sources/repos/DevMortimer__pi-warden.md: src/compact.ts, at most 5 failed calls

## History
- 2026-11-17 b91: created from the pi-warden repository
