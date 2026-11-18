---
name: Only a check reading app state caught UI-versus-state desync
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
On six visually broken but DOM-present UI bugs, three tools tied 6/6; on UI-versus-store desync, only the tool reading the app's internal state caught 2/2, the others 0/2.

## Sources
- sources/repos/reticlehq__reticle.md: bench/UI-BUG-BENCH.md; scripted probes, not a model choosing; two desync cases; the other tools needed hand-written probe code for the visual bugs

## History
- 2026-11-18 b152: created from the Reticle repo study
