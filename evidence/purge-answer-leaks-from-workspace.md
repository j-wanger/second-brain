---
name: Delete patch backups and hint comments from the agent's workspace
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before the run, delete files that leak the answer from the agent's workspace, such as patch backups (.orig, .rej) holding the pre-bug source, and hint-bearing comments and docstrings in existing tests matched by a keyword regex.

## Sources
- sources/repos/ElliotXinqiWang__PBTbench.md: eval/run_pbt.py; added after .orig leaks forced reruns

## History
- 2026-11-17 b92: created from the PBT-Bench repo study
