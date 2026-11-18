---
name: Test a lesson by replaying its task with and without it
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
Replay a past failure in two throwaway clones, one at the state before the fix and one with only the fix cherry-picked, with the same neutral prompt and several headless runs each.

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: section 4.3; the released replay script labels each run failed, ok or declined
- sources/repos/avtak__divan.md: scripts/replay.py; web, subagent, ssh, curl and push tools denied; a lesson whose failure no longer happens without it is a retirement candidate the owner decides on

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures
- 2026-11-17 b115: Sources line from the divan repo study; statement unchanged
