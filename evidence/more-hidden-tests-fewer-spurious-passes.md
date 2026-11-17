---
name: More hidden failing tests left fewer spurious passes
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Tasks with more than one hidden fail-to-pass test resolved less often at the same difficulty mix: more constraints leave fewer chances for a spurious pass.

## Sources
- notes/items/arxiv-org-abs-2506-08311.md: Section 5 t-test; shown for patches, not test suites
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: T7, 50.2% against 30.6% on the Claude 3.5 backbone; this table stratifies by test count only, without the difficulty control

## History
- 2026-11-16 b16: created from the program-repair agent trajectory study
- 2026-11-17 b86: Sources line from the study's supplementary repo
