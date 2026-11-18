---
name: Show the raw output whenever the condensed view would be larger
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A filter guard prints the raw output instead of the filtered text whenever the filtered text would be larger, by a byte-based token estimate.

## Sources
- notes/items/gh-rtk-ai-rtk.md: one CLI's guard; read, not run
- sources/repos/rtk-ai__rtk.md: guard.rs never_worse, required of every filter by CONTRIBUTING.md; unmeasured

## History
- 2026-11-16 b14: created from rtk
- 2026-11-18 b153: Sources line from the rtk repo study; statement unchanged
