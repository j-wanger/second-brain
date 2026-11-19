---
name: Show the raw output whenever the condensed view would be larger
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
A filter guard prints the raw output instead of the filtered text whenever the filtered text would be larger, by a byte-based token estimate.

## Sources
- notes/items/gh-rtk-ai-rtk.md: one CLI's guard; read, not run

## History
- 2026-11-16 b14: created from rtk
- 2026-11-18 b153: Sources line from the rtk repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20412): a second study of one repository is not a second source (verifier precedent, f-b144); the same guard is already cited; rtk-ai__rtk line removed; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
