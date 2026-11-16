---
name: Byte-cap each always-paid harness component
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Split harness components into always-paid ones (system, guardrails, memory policy, tool guidance), each byte-capped with a combined cap of 2400 bytes, and ones that cost nothing until used (delegation, skills, scripts, post-tool hooks).

## Sources
- notes/items/gh-icyaaaww-dsh-soul.md: src/tree.js and src/gate.js; the eight-component split is credited to a paper the note could not find

## History
- 2026-11-16 b21: created from dsh-soul
