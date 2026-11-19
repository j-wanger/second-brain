---
name: Task difficulty was predictable from task text, coarsely off-benchmark
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: mixed}
---
Predicting held-out task difficulty on SWE-bench Verified reached AUC 0.841 against a 0.718 baseline and 0.945 oracle; on whole held-out benchmarks it fell to 0.67-0.74 against an oracle of about 0.91.

## Sources
- notes/items/arxiv-org-abs-2604-00594.md: Tables 2 and 5; SWE-bench Pro rose from 0.656 to 0.763; the authors call the held-out-benchmark result "a coarse first estimate"
- sources/repos/dariakryvosheieva__agent-psychometrics.md: repo README, combined embedding and judge features over four benchmarks: 0.7591-0.8419 against baselines of 0.6569-0.7335 and oracles of 0.9139-0.9447; 5-fold task-level CV over 20 fold seeds

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper
- 2026-11-17 b121: Sources line from the agent-psychometrics repo study
- 2026-11-18 x: attached both for and against match-compute-to-difficulty; now one mixed attachment (owner ruling: mixed type)
