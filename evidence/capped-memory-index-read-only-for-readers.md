---
name: Load a capped memory index; agents without write tools get it read-only
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Give each agent a memory index file, of which the first 200 lines enter its system prompt, linking separate detail files. An agent without write or edit tools gets the memory read-only, so memory cannot widen its tools.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/memory.ts and README.md; lines after 200 are truncated (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
