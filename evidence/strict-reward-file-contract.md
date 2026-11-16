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
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench 2.0 runs on Harbor, whose verifier deletes stale reward files and rejects empty or non-finite values
- notes/items/gh-harbor-framework-terminal-bench-2.md: every verifier writes 1 or 0 to reward.txt beside a CTRF test report

## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 b17: Sources line from Terminal-Bench 2.0; statement unchanged
- 2026-11-16 b21: Sources line from Terminal-Bench 2.0; statement unchanged
