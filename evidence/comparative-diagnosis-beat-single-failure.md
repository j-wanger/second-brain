---
name: Diagnosing from comparisons beat diagnosing from one failure
kind: finding
attached_to:
  - {to: mutation-reads-the-population, as: evidence+}
---
At about equal wall-clock, comparative diagnosis beat single-failure diagnosis: 78.3 against 73.3 on a 60-task SWE-bench Verified subset, 93.2 against 77.9 on Polyglot-60, and 26.7 against 13.3 on transfer to SWE-bench Pro. Single runs, no intervals.

## Sources
- notes/items/arxiv-org-abs-2608-07645.md: Mendel Godel Machine Table 1, Qwen3.6-35B-A3B, 200 evaluations; the Verified gap is 3 tasks
- notes/items/arxiv-org-abs-2608-07645.md: the claim that comparisons shrink the candidate defect set is shown only in surrogate simulations on binary genotypes, not on real agents

## History
- 2026-11-16 b26: created from the Mendel Godel Machine
