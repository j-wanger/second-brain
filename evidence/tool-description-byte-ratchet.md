---
name: "Budget tool-description bytes as a ratchet"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap each tool description at 2000 bytes and the total at a recorded figure plus slack; force a re-pin when the total falls 256 bytes below it, so freed bytes are banked. Per-flag detail goes to guides read on demand.

## Sources
- sources/repos/fallow-rs__fallow.md: crates/mcp/src/server/tests/tool_descriptions.rs; recorded total 55571 plus 1024 slack (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
