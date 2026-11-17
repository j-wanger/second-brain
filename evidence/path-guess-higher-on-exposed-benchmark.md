---
name: Models named the buggy file from the issue alone far more often on an exposed benchmark
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
Given only the repository name and issue text, models named the buggy file with 60-76% accuracy on SWE-bench Verified but under 53% on outside repositories, for every vendor and after dropping issues that name a path.

## Sources
- notes/items/arxiv-org-abs-2506-12286.md: sets differ in issue length and repo size and some are small; memorization is inferred, not proven

## History
- 2026-11-16 b67: created from The SWE-Bench Illusion
