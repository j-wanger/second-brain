---
name: Record per harness event whether a deny blocks, with evidence
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Keep a table per (tool, event) saying whether a deny blocks or only observes; each row cites a source line, vendor doc or recorded live probe and the tool version checked, and a missing row means unknown.

## Sources
- notes/items/gh-failproofai-failproofai.md: src/hooks/enforcement-capability.ts; the header says it exists because prose drifted

## History
- 2026-11-16 b45: created from the failproofai study
