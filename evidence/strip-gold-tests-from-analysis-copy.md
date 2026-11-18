---
name: Remove gold test files from the analyser's workspace copy
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Give the step that analyses past runs a workspace copy with the files holding the gold test patch removed, so it cannot read the answers.

## Sources
- notes/items/arxiv-org-abs-2610-36660.md: rsync copy with eval.sh excluded (SYNC_EXCLUDES, purge_excluded)
- sources/repos/YanShuo1992__PCE.md: the distill workspace has eval.sh files deleted because they embed the gold test patch; unmeasured

## History
- 2026-11-16 b19: created from PCE
- 2026-11-17 f-b108: Sources line from the PCE repo (verifier b108, log 15450), split off its line on bound-eval-sandbox-by-information
