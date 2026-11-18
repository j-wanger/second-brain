---
name: Pick a deliverable without knowing which variant made it
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
When choosing among deliverables from several variants, give the selector the deliverables without saying which variant produced each, and check delivery, shape, fidelity, consistency and fitness in order.

## Sources
- notes/items/arxiv-org-abs-2610-14224.md: harness2/core/selection.py, used for k above 1
- sources/repos/anthropics__claude-plugins-official.md: skill-creator's comparator judges outputs labelled A and B without knowing which skill produced which
- sources/repos/google-research__harness2.md: later study of selection.py: anonymous ids from a seeded shuffle, stable across reruns; failed or empty outputs dropped and recorded

## History
- 2026-11-16 b30: created from Harness^2
- 2026-11-17 b113: Sources line from the official Claude Code plugins repository; statement unchanged
- 2026-11-17 b129: Sources line from the Harness2 repo study; statement unchanged
