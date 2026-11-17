---
name: A trained monitor ensemble's first-check AUC sat above its untuned base
status: dropped
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
---
At tool step 5, an outcome-trained 7B monitor ensemble reached AUC 0.642 and 0.645 on two benchmarks, against 0.494 and 0.450 for the untuned base model; the AUC pools runs across tasks.

## Sources
- sources/repos/TIGER-AI-Lab__StopLoss.md: homepage; one observation per run reaching step 5; 5 seeds, one executor; the gain mixes training and seed ensembling

## History
- 2026-11-17 b106: created from the StopLoss repo
- 2026-11-17 f-b106: renamed so the gain is not credited to training alone, and dropped from judge-run-monitors-within-task (verifier b106, log 15151): a pooled cross-task AUC is the measurement that idea says mostly reflects task difficulty; no idea takes it uncontested
