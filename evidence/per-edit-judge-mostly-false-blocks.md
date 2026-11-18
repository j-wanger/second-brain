---
name: A model judge on every edit mostly blocks wrongly
aliases: [per-edit judge precision]
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
A small paid judge checking rules on each edit was right on 10 of 39 blocks (26%); on whole turns, 11 of 15 (73%). Violations did not rise with turn number. One author's 93 sessions, model-confirmed, self-reported.

## Sources
- notes/items/gh-coldteadotai-abide.md: Abide replay benchmark, 1,256 edits and 147 turns for 22 cents
- sources/repos/coldteadotai__abide.md: the repo's replay tables: 39 edits flagged and 10 confirmed, 15 turns and 11; one real miss among 20 near-threshold cleared hunks

## History
- 2026-11-16 b5: created from Abide
- 2026-11-17 b119: Sources line from the Abide repo study; statement unchanged
