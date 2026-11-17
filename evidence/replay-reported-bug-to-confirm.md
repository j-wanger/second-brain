---
name: A second agent replays each reported bug and keeps only confirmed ones
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
After a testing agent reports bugs, start a second agent that replays each bug's reproduction steps and marks it confirmed or rejected; only confirmed bugs survive.

## Sources
- notes/items/arxiv-org-abs-2609-00081.md: CATJudge enable_bug_confirm in free_explore/judge.py; an optional flag, effect unmeasured

## History
- 2026-11-17 b79: created from the CAT web-app testing benchmark
