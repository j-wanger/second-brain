---
name: Every expected test name appears exactly once, or the run fails
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Grade from machine-readable test output, not regex over logs, and check that every expected test name appears exactly once; a missing or extra name fails the run loudly instead of counting as a pass.

## Sources
- notes/items/arxiv-org-abs-2506-09289.md: the note's recommendation from the paper's parser finding (unmeasured)
- notes/items/arxiv-org-abs-2511-18397.md: proposed against early-exit hacks: require a test-count manifest from the runner (expected N ran, N reported), not exit code alone (unmeasured)
- notes/items/gh-cuhk-shenzhen-se-utboost.md: proposed from the repo study: assert parsed test names equal the runner's reported set (untested)
- notes/items/gh-rwx-research-captain.md: Captain reads framework result files into one schema, never stdout, and requires every retried test to appear in the retry output or flags the retry command misconfigured
- notes/items/arxiv-org-abs-2509-14347.md: proposed: missing copy-out is a run error; grade only when test count matches

## History
- 2026-11-16 b16: created from UTBoost
- 2026-11-16 b16: Sources line from the reward-hacking generalization paper; statement unchanged
- 2026-11-16 b21: Sources line from the UTBoost repo; statement unchanged
- 2026-11-16 b38: Sources line from Captain
- 2026-11-16 b41: Sources line from the silent CI failures study
