---
name: "On failure, keep the raw output and leave a one-line pointer to it"
kind: technique
attached_to:
  - {to: knowledge-moves-between-layers, as: technique}
---
When a command fails, save its raw output to a store and append one line to the condensed view naming how to fetch it, so the agent can recall the full text on request.

## Sources
- notes/items/gh-rtk-ai-rtk.md: one CLI's tee and recall store; read, not run

## History
- 2026-11-16 b14: created from rtk
- 2026-11-18 b153: Sources line from the rtk repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20413): a second study of one repository is not a second source (verifier precedent, f-b144); the same tee and recall store is already cited; rtk-ai__rtk line removed; statement unchanged
