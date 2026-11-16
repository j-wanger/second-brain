---
name: Grader writes one number to a file, validated strictly
aliases: [reward-file contract]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
The grader's whole interface is a script writing a number to a file. Delete stale reward files before grading, then reject empty, non-numeric and non-finite values instead of reading them as a score.

## Sources
- notes/items/gh-harbor-framework-harbor.md: Harbor's reward.txt or reward.json contract, parsed by the verifier

## History
- 2026-11-16 b8: created from Harbor
