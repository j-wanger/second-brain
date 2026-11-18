---
name: "A host's cap on injected context depends on the channel"
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
One host can cut injected context in one channel and pass it whole in another. Check how much arrives through the channel you use rather than assume one cap for all injected text.

## Sources
- sources/repos/aerovato__operator-memory.md: the injection guide lists a 10,000-character cap on hook context and plain stdout, replaced past it by a file path and a 2,000-character preview, and no documented cap on prompt sections (documented limits)

## History
- 2026-11-18 c: demoted from idea injection-cap-depends-on-channel: Its support is one host's documented caps ('one host can cut injected context in one channel and pass it whole in another'), and its rule 'check how much arrives' is the case of 'check a setting by the behaviour it changes'.
