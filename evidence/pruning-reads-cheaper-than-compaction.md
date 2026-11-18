---
name: Pruning old reads cost far less than compaction at equal accuracy
kind: finding
attached_to:
  - {to: cut-refetchable-context-first, as: evidence+}
---
Compaction cut about 7% of tokens (107,547 to 99,842) at 5/6 accuracy, while pruning old reads peaked at 9.6k/5.8k tokens with 6/6; 150k irrelevant history kept accuracy but cost 16-31x.

## Sources
- sources/repos/intel__dokimi.md: research record X021; 421 runs, n=3-5 per cell, directional; the experiment is marked inconclusive

## History
- 2026-11-17 b132: created from the dokimi repository
