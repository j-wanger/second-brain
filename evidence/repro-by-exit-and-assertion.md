---
name: Decide that a test reproduces by exit code and error type
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Count a generated reproduction test as reproducing the issue only by a code check: it exits non-zero and its stderr contains an assertion error.

## Sources
- notes/items/arxiv-org-abs-2408-02232.md: ReproResult.reproduced; string match may be brittle across languages (note's view)
- notes/items/gh-autocoderoversg-auto-code-rover.md: app/data_structures.py ReproResult.reproduced, the same rule in the released repo

## History
- 2026-11-16 b49: created from SpecRover
- 2026-11-16 b53: Sources line from the AutoCodeRover repo
