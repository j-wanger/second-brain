---
name: On judge context overflow, send one reduced prompt with a receipt
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Send the judge the full prompt first. On an overflow error, send one reduced prompt: repeated values become references, binary and non-deliverable files become path, size and hash markers. Record a receipt; still too large stays an infrastructure error.

## Sources
- sources/repos/VectorSpaceLab__AgentSWE.md: run_eval.py and docs/ENV.md; the overflow test uses a token estimate that counts typical prompts 2 to 4 times high

## History
- 2026-11-17 b108: created from the AgentSWE repo
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): reduces parts of one judge prompt on overflow
