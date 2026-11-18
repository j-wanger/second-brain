---
name: Prompt wording moved scores more than output format did
kind: finding
attached_to:
  - {to: vary-noise-sources-across-repeats, as: evidence+}
---
One constrained JSON setup scored 0.15 against prose 0.70 over one set of prompts, but 0.63 against 0.71 with another team's wording; across 9 wordings the spread reached 22.9 points.

## Sources
- notes/items/arxiv-org-abs-2408-02442.md: the authors' updates.md reply to the dottxt rerun; Table 1 spread
- sources/repos/appier-research__structure-gen.md: updates.md table for last letter, 0-shot CoT; the authors say the T3 and T4 rows average only 3 format descriptions and are not comparable with the 9-prompt rows

## History
- 2026-11-16 b32: created from "Let Me Speak Freely?"
- 2026-11-17 b114: Sources line from the structure-gen repo
