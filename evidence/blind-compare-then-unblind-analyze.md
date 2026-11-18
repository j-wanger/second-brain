---
name: "Judge two outputs blind, then unblind to explain the win"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Compare two skill versions in two stages: a comparator judges outputs A and B without knowing which skill made each, then an analyzer unblinds, reading both skills and transcripts to explain the win and improve the loser.

## Sources
- sources/repos/anthropics__skills.md: skill-creator agents/comparator.md and agents/analyzer.md (unmeasured)

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
