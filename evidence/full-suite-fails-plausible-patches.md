---
name: Running all developer tests failed some passing patches
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Running every developer test, not only the pull request's, made 7.8% of plausible coding-agent patches fail, cutting resolution rates by 3.8 to 5.2 points per tool.

## Sources
- notes/items/arxiv-org-abs-2503-15223.md: PatchDiff study RQ1; failing tests rerun 20 times to drop flakes

## History
- 2026-11-16 b25: created from the PatchDiff study
