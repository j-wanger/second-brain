---
name: Bugs planted on instruction were easier than accidental ones
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence-}
---
A strong agent solved 63.5% of R2E-Gym bugs, 65.9% of SWE-Smith, 54.6% of instructed plants and 41.4% of bugs from feature work; GPT-5 also found feature-work bugs hardest (53.4%). Bigger diffs and vaguer issue text may explain part.

## Sources
- notes/items/arxiv-org-abs-2510-19898.md: BugPilot Table 1, Sonnet 4 in the R2E-Gym scaffold over 4 attempts; realism and diff size not separated
- notes/items/gh-microsoft-debug-gym.md: BugPilot blog on a debug-gym branch: Sonnet 4 solves 25% fewer feature-work bugs than SWE-smith bugs; unchecked

## History
- 2026-11-16 b26: created from BugPilot
- 2026-11-16 b28: Sources line added, from debug-gym's BugPilot write-up
