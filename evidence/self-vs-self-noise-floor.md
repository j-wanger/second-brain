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

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
