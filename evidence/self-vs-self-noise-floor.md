---
name: Run the current system against itself for a noise floor
aliases: [A/A control, champion vs champion]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Before trusting a paired test of a variant, run the current system against itself on the same split and count discordant cells. That count is the noise floor a variant must beat.

## Sources
- notes/items/gh-controllablemodel-swe-skills-bench.md: proposed by the note's author after counting discordant cells in SWE-Skills-Bench, which has no such repeat; not run
- notes/items/gh-garrytan-g-harness-evals.md: a search loop keeps a change only if it beats a noise floor from re-running the unchanged candidate, counts broken tasks apart from fixed, and re-confirms the top three on fresh tasks

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
- 2026-11-16 b9: Sources line from g-harness-evals
