---
name: Agent rule text grew add-only, and a per-file cap only moved it
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
One repository's agent instruction file grew from 916 to 3,543 words in 14 days; a size cap moved rules into skills, total rule text grew 3.5x, a hand pass cut 32%, then it grew 27% again in 21 days.

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: single case, one personal repository edited by three agent runtimes
- sources/repos/avtak__divan.md: the repo's write-up gives total rule text from 4,921 to 17,366 words at peak; lint check 17 now warns over a total budget

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures
- 2026-11-17 b115: Sources line from the divan repo study; statement unchanged
