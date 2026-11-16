---
name: Harvest bugs an agent introduces while adding a feature
aliases: [FeatAdd]
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Have an agent implement a new feature while preserving existing functionality, run the existing tests, and keep runs where at least one fails; the bug is the agent's diff plus the failing tests.

## Sources
- notes/items/arxiv-org-abs-2510-19898.md: BugPilot Section 3.2, SWE-Agent with Claude Sonnet 4 in 128 SWE-Smith images; the agents were told to preserve existing functionality and still broke tests (rate not reported)
- notes/items/arxiv-org-abs-2510-19898.md: FeatAdd diffs average 4,376 tokens, 4.2 files and 416 net lines, about half docs and half new files
- notes/items/arxiv-org-abs-2510-19898.md: a Qwen3-32B trained with FeatAdd data reached 54.6% on SWE-Bench Verified
- notes/items/arxiv-org-abs-2510-19898.md: when no test fails the agent is told to keep changing code until one does; this pushes bugs back toward deliberate breakage and hides the natural yield (inferred)
- notes/items/gh-microsoft-debug-gym.md: BugPilot blog on the debug-gym branch: FeatAdd bugs are larger and harder than SWE-smith bugs; the authors' claims, unchecked

## History
- 2026-11-16 b26: created from BugPilot
- 2026-11-16 f-b28: Sources line from debug-gym (BugPilot blog, unchecked), moved from planted-ground-truth's counted line (verifier b28, log 3608)
