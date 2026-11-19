---
name: Compression savings varied by agent scenario, 21% to 57%
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
Across four synthetic agent scenarios, compression cut 178,024 tokens to 104,261 (41%), from 21% on code search to 57% on incident debugging.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: benchmarks/results/index_proof_table.txt; one seeded synthetic corpus; token counts only, no task accuracy

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
