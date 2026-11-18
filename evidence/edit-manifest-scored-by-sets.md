---
name: Each self-edit names the tasks it should fix and risks, scored by set operations
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Each automatic harness edit ships its failure evidence, root cause, predicted fixes and tasks at risk; next round, intersect those sets with the tasks that flipped or regressed to label the edit effective, mixed or harmful, with no judge.

## Sources
- notes/items/arxiv-org-abs-2604-25850.md: Agentic Harness Engineering change_manifest.json and evaluate_changes(); unattributed regressions are listed too
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: evaluate_changes() in evolve.py; the report goes to the next editor, which decides rollbacks itself
- sources/repos/THU-Agent__continual-harness-evolution.md: the vendored evolve.py labels each change EFFECTIVE, PARTIALLY_EFFECTIVE, MIXED, INEFFECTIVE or HARMFUL from predicted fixes and realized risks
- sources/repos/china-qijizhifeng__agentic-harness-engineering.md: the deeper repo study: evolve_prompt.md requires failure evidence, root cause, targeted fix and predicted impact before any change; evolve.py tells the editor to roll back HARMFUL and INEFFECTIVE changes first

## History
- 2026-11-16 b17: created from Agentic Harness Engineering
- 2026-11-16 b21: Sources line from the AHE repo; statement unchanged
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
- 2026-11-17 b118: Sources line from the AHE repo study; statement unchanged
