---
name: Replace a judge only when it beats the incumbent on labelled anchors
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Swap an evaluator only when a challenger beats the incumbent on a fixed held-out set with ground-truth labels; the highest lower-bound score wins and ties keep the incumbent. The next selection also rewards rejecting what the displaced one accepted.

## Sources
- notes/items/arxiv-org-abs-2606-26294.md: Red Queen Gödel Machine, Sec. 3.2 and 4; the rejection pool gave a reviewer equally strict on AI and human papers, at some cost to raw accuracy
- sources/repos/DreamFallenFlowers__OpenRQGM.md: statistics.py best_belief (epsilon lower quantile of Beta(1+S, 1+F)) and strictly_better; ties keep the incumbent

## History
- 2026-11-16 b17: created from the Red Queen Gödel Machine
- 2026-11-17 b92: Sources line from the OpenRQGM repo study (code)
- 2026-11-17 b92: Sources line from the OpenRQGM repo study (run result)
- 2026-11-17 f-b92: run-result Sources line removed (verifier b92, log 13627): a measured result does not sit on a technique's Sources line; dropped rather than made a finding, since one seed shows the process ran, not its benefit
