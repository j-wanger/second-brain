---
name: Further harness evolution on another task erased earlier gains
aliases: [harness forgetting]
kind: finding
attached_to:
  - {to: rescore-earlier-tasks-after-evolving, as: evidence+}
---
Evolving a SWE-bench harness further on SWT-bench dropped its SWE score 100% under one evolver and 98% under another; further evolution on FeatureBench dropped it 29% and 66%. Related task types forgot less.

## Sources
- notes/items/arxiv-org-abs-2611-03219.md: Fig. 3; 50 SWE-bench Verified, 50 SWT-bench, 30 FeatureBench tasks, two rollouts at temperature 0, one model, one seed harness, two-stage sequences only; longer sequences asserted, not tested
- sources/repos/THU-Agent__continual-harness-evolution.md: the repo README states forgetting is smaller between source-code tasks and much larger whenever test generation is involved; per-direction numbers only in a figure

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
