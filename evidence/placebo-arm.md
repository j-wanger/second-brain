---
name: Run a placebo arm whose children copy their parent
aliases: [null mutation arm, noise-floor loop]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Run the same search schedule with each child an exact copy of its parent. Its best score shows how far selection on noise alone climbs; a variant that does not beat that is not a gain.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: mode == 'placebo' in attempt(); the expected maximum of that many draws, 69%, matched the placebo best scores

## History
- 2026-11-16 b6: created from the textbook-baselines study
