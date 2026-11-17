---
name: Validate a stopping rule in shadow mode
kind: technique
attached_to:
  - {to: stop-repeats-on-the-decision, as: technique}
---
Run every planned trial while the stopping rule only records where it would have stopped, then compare the truncated result with the full one before letting the rule stop anything.

## Sources
- notes/items/arxiv-org-abs-2608-14425.md: Section 3 runs all 2,000 trials and records the stop point; the note proposes replaying a rule over past full runs and counting flipped selection verdicts
- notes/items/icml-cc-virtual-2026-74528.md: workshop poster; the note proposes replaying recorded full runs to ask where a stop rule would fire and whether selection would change
- sources/repos/UKGovernmentBEIS__optstop.md: optstop README recommends a shadow_mode run first to see potential savings before stopping is enacted

## History
- 2026-11-17 b77: created from the Bayesian optimal-stopping paper
- 2026-11-17 b77: Sources line from the ICML workshop poster note on the same paper
- 2026-11-17 b107: Sources line from the optstop repo
