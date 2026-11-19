---
name: The per-edit judge sees a compact, clipped view of the call
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
A small model judging each edit sees only the file path, the tool, the agent's last stated intent clipped to 400 characters, and each removed and added text pair clipped to 900 characters.

## Sources
- sources/repos/acoyfellow__write-judge.md: src/judge.ts prompt builder (unmeasured)

## History
- 2026-11-17 b110: created from the write-judge repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): clips each part of one judge call to its own budget
