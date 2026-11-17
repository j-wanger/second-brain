---
status: dropped
dropped_why: "verifier b79, log 12106: the drop is confounded with complexity and the note gives no leaked-versus-decontaminated comparison, so it does not support benchmark-contamination; kept as an Implementations line there"
name: Test generation scored far lower on complex, decontaminated functions
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
On high-complexity functions filtered for leaked tests, 12 open models scored Pass@1 12.69% and BCov@5 30.22%, against 57.74% and 82.04% on TestEval. Complexity and decontamination changed together, so contamination's share is not separated.

## Sources
- notes/items/arxiv-org-abs-2508-00408.md: ULT paper tables, 7B to 33B models, greedy decoding; the README claims 41.32% accuracy, so text and tables disagree

## History
- 2026-11-17 b79: created from the ULT benchmark paper
- 2026-11-17 f-b79: dropped (verifier b79, log 12106: the drop is confounded with complexity and the note gives no leaked-versus-decontaminated comparison, so it does not support benchmark-contamination; kept as an Implementations line there)
