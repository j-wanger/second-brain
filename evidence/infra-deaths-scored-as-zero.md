---
name: Harness deaths score as plausible zeros
aliases: [fake zeros, turn-0 death]
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one skills benchmark, an audit found 63 runs where the harness died at turn 0 yet scored a plausible 0 instead of being flagged as infrastructure failures.

## Sources
- notes/items/gh-controllablemodel-swe-skills-bench.md: SWE-Skills-Bench reads the head of each trajectory log because a turn-0 death scores as a plausible 0
- notes/items/arxiv-org-abs-2603-15401.md: the paper: an audit found 63 fake zeros from failed slash commands

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
- 2026-11-16 b30: Sources line from the SWE-Skills-Bench paper; statement unchanged
