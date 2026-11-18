---
name: Find where a failed attempt first left a correct one
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Merge several attempts at one task into a prefix trie of trajectory segments and locate each attempt's first divergence from a correct reference attempt.

## Sources
- sources/repos/open-compass__AgentCompass.md: the trajectory-divergence analyzer (unmeasured)

## History
- 2026-11-18 b145: created from the AgentCompass repo study
