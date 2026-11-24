---
name: In 14 open non-reasoning models, errors framed as external were corrected but identical own errors were not; a "Wait" cue closed most of the gap
kind: finding
attached_to:
  - {to: independent-verifier, as: mixed}
---
Across 14 open-source non-reasoning models, under controlled error injection, models corrected errors presented as external but failed on identical errors of their own (a 64.5% blind spot); appending "Wait" reduced the blind spot by 89.3% with no training.

## Sources
- sources/web/arxiv-2507-02778.md: single author; controlled error injection, not agent runs; the author notes "Wait" works through a nearly independent pathway, so it is not the full mechanism

## History
- 2026-11-24 b185: created from the Self-Correction Blind Spot paper
