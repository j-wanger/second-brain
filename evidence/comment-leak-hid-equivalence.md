---
name: Bug-stating comments cut an equivalence judge's recall
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Against 381 human-labelled mutants, 36% truly equivalent, a model equivalence judge had precision 0.97 and recall 0.44; stripping comments, which often claimed a bug, raised it to precision 0.95 and recall 0.96.

## Sources
- notes/items/arxiv-org-abs-2501-12862.md: ACH Section 5, Table 6
- notes/items/engineering-fb-com-2025-09-30-security-llms-are-the-key-to-mutation-testing-and-.md: the post reports the judge alone at precision 0.79 and recall 0.47 (the paper's table gives 0.97 and 0.44), and 0.95 and 0.96 after stripping comments

## History
- 2026-11-16 b25: created from ACH
- 2026-11-16 b56: Sources line from Meta's mutation-testing post; statement unchanged
