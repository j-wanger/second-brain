---
name: Check a model's cited facts against the tracker before applying them
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Before applying a model-written entry, check its claims against outside records: a cited issue must be one the pull request references, and every platform tag must be backed by a label on the tracker; otherwise reject it.

## Sources
- sources/repos/giampaolo__psutil.md: .github/workflows/changelog_bot.py; unmeasured

## History
- 2026-11-17 b127: created from the psutil repo study
