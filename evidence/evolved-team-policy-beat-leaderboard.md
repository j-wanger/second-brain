---
name: An evolved agent team's code policy beat a robotics leaderboard
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
An evolved agent team replaced a VLA policy with code calling the same frozen VLA and, at runtime, an LLM, raising a leaderboard score from 11.4 to 62.1 on held-out seeds, above the best entry (55.3); seed count unstated.

## Sources
- sources/repos/caoshiyi__EAT.md: README RoboDojo result; the repo gives no seed or run counts

## History
- 2026-11-17 b117: created from the EAT repo study
