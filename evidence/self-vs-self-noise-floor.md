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
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md, notes/items/arxiv-org-abs-2602-07150.md: proposed by the notes: rerun the unchanged champion on the same cells and compute per-cell entropy; cells that flip are noise, counted before the sign test; untested
- notes/items/arxiv-org-abs-2108-13264.md: proposed by the note: run the current system against itself over 5 repeats; if self-versus-self produces significant wins, the selection rule is selecting noise

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
- 2026-11-16 b9: Sources line from g-harness-evals
- 2026-11-16 b15: Sources line from Apple's flaky-test ranking paper
- 2026-11-16 b15: Sources line from Deep RL at the Edge of the Statistical Precipice
- 2026-11-16 b17: On Randomness in Agentic Evals added to the ICSE 2020 note's Sources line (body at cap); statement unchanged
