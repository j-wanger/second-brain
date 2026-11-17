---
name: Test a lesson by replaying its task with and without it
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
Replay a past failure in two throwaway clones, one at the state before the fix and one with only the fix cherry-picked, with the same neutral prompt and several headless runs each.

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: section 4.3; the released replay script labels each run failed, ok or declined

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures
