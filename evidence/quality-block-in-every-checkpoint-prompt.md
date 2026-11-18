---
name: Append the quality block to every checkpoint prompt
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
To keep a quality constraint in force over a multi-step build, append the quality block to each checkpoint's prompt, each checkpoint run in a fresh headless context, rather than giving it only with the first checkpoint.

## Sources
- sources/repos/godagoo__slopcheck-deslop.md: experiment/prompts.ts qualityBlock by arm; read, not run

## History
- 2026-11-17 b128: created from the slopcheck repo study
