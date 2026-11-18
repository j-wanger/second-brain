---
name: Diff persistent state before and after a run
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
aliases: [workspace diff, backup and restore per run]
---
Snapshot the files an agent can change, run it, then diff them, so every change to persistent state is recorded and can be checked or rolled back.

## Sources
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench backs up and restores the workspace per case and records changed files with diff_workspace
- notes/items/arxiv-org-abs-2604-03081.md: PoisonedSkills' oracle snapshots size and sha1 under home, workdir, /tmp, pip and cron paths, diffs them, matches signatures and checks honeytokens in the network log; signatures are coarse
- sources/repos/qyb156__PoisonedSkills.md: Baselines/oracle snapshots sha1 per file before and after, matches artifact signatures and looks for planted honeytokens; no model judge

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b3: overlap added to fork-state-per-stage (MemSecBench)
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to agent-writable-state-is-attack-surface (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b67: Sources line from PoisonedSkills
- 2026-11-18 b150: Sources line from the PoisonedSkills repo study; statement unchanged
