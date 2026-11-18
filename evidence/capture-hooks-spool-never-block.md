---
name: Capture hooks spool to disk instead of blocking the agent
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Capture hooks never block the agent: each posts its event with a 0.2 s timeout, spools it to disk on timeout, throttling or server error, and drains the spool after a later success.

## Sources
- sources/repos/akitaonrails__ai-memory.md: ai-memory hook library (unmeasured)

## History
- 2026-11-17 b111: created from the ai-memory repo study
