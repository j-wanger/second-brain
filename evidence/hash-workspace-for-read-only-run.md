---
name: Hash every workspace file to prove a run stayed read-only
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
To check that a run left its workspace untouched, record a SHA-256 of every file before and after it, since git status shows nothing when an untracked file is edited in place.

## Sources
- sources/repos/MrZoyo__deslop-GPT.md: scripts/run_agent_skill_eval.py (unmeasured)

## History
- 2026-11-17 b99: created from the deslop repo study
