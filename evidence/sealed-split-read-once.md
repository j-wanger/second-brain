---
name: Assign splits by hash and score the sealed split only at start and end
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Assign train, gate and sealed splits once, by a seeded hash; check disjointness. Score the sealed split only at the start and once at the end, enforced in code where possible, and keep it out of mutation feedback.

## Sources
- notes/items/gh-simple-agent-lab-rsihub.md: RSIHub's splits.py and its genesis and final anchor rows; unmeasured
- notes/items/gh-skillberry-ai-cap-evolve.md: seeded splits written once to splits.json; consume_test() raises on a second read, so the test number is produced once
- notes/items/arxiv-org-abs-2610-15964.md: TeSearch searches against 60 mutants and scores the delivered suite once on about 800 held-out mutants split by function and operator family
- sources/repos/ccsnow127__TeSearch.md: repo config: 60 search mutants, 800 held-out mutants used only once on the delivered suite
- sources/repos/rsi-gear__gear.md: held-out protection is checked only by the final gate, and its task IDs are absent from algorithm and optimizer inputs; unmeasured
- sources/repos/skillberry-ai__cap-evolve.md: splits.py raises on a second test scoring

## History
- 2026-11-16 b23: created from RSIHub
- 2026-11-16 b23: Sources line from cap-evolve; own-batch statement adjusted to name enforcement in code
- 2026-11-16 b56: Sources line from TeSearch; statement unchanged
- 2026-11-17 b118: Sources line from the TeSearch repo; statement unchanged
- 2026-11-18 b153: Sources line from the Gear repo study; statement unchanged
- 2026-11-18 b156: Sources line from the cap-evolve repo study
