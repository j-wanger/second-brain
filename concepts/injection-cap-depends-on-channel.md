---
name: A host's cap on injected context depends on the channel
aliases: [per-channel injection limits]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: check-a-setting-by-its-effect, type: borrows_from, why: "checks what actually arrives rather than trusting documented behaviour"}
---
One host can cut injected context in one channel and pass it whole in another. Check how much arrives through the channel you use rather than assume one cap for all injected text.

## Implementations
- sources/repos/aerovato__operator-memory.md: the injection guide lists a 10,000-character cap on hook context and plain stdout, replaced past it by a file path and a 2,000-character preview, and no documented cap on prompt sections (documented limits)

## History
- 2026-11-17 f-fix-b111: created (verifier fix-b111, missed item; verifier b110, log 15631): the 36,009-character prompt-section result was removed from overflow-context-to-file-preview and filed nowhere; no idea held per-channel injection caps, so the outcome is new
- 2026-11-18 b156: tool-descriptions-truncated-on-delivery (evidence+) attached from the cap-evolve repo study; statement unchanged
