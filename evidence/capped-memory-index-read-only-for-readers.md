---
name: Load a capped memory index; agents without write tools get it read-only
status: dropped
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Give each agent a memory index file, of which the first 200 lines enter its system prompt, linking separate detail files. An agent without write or edit tools gets the memory read-only, so memory cannot widen its tools.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/memory.ts and README.md; lines after 200 are truncated (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
- 2026-11-18 f-b160: dropped (verifier b160, log 21270): keep-loaded-context-small already holds this repository's 200-line memory cap from notes/items/gh-tintinweb-pi-subagents.md; a second study of one repository is not a second source
