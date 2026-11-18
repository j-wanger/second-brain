---
name: "On failure, keep the raw output and leave a one-line pointer to it"
kind: technique
attached_to:
  - {to: knowledge-moves-between-layers, as: technique}
---
When a command fails, save its raw output to a store and append one line to the condensed view naming how to fetch it, so the agent can recall the full text on request.

## Sources
- notes/items/gh-rtk-ai-rtk.md: one CLI's tee and recall store; read, not run
- sources/repos/rtk-ai__rtk.md: tee.rs stores failed commands' output of at least 500 bytes in a content-addressed store with a one-line recall hint; unmeasured

## History
- 2026-11-16 b14: created from rtk
- 2026-11-18 b153: Sources line from the rtk repo study; statement unchanged
