---
name: Excerpt large tool output by format, saving the full text
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
For large tool output, a judge names the producing tool and a per-format parser keeps the exact failing and diagnostic lines, nothing paraphrased; the full output goes to a file named in the excerpt. Only the newest result changes.

## Sources
- sources/repos/DevMortimer__pi-warden.md: src/excerpt.ts; changing only the newest entry keeps the prompt cache prefix

## History
- 2026-11-17 b91: created from the pi-warden repository
