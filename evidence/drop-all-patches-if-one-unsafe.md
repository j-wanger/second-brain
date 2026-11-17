---
name: Drop every proposed patch if any one is unsafe
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Wrap the proposing agent in a static rule check: if any proposed patch edits the evaluation script, references test-label or leak files, or hard-codes a perfect metric, drop the whole patch set.

## Sources
- sources/repos/Yonas650__RewardHackingAgents.md: spec_checker_hf.py; unmeasured in the repo

## History
- 2026-11-17 b109: created from the RewardHackingAgents repo study
