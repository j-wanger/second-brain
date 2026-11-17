---
name: List by name what a clipped context left out
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a diff exceeds the budget, drop extra context lines and delete-only hunks, pack files largest-first, and list by name the files that did not fit, so the model knows what it did not see.

## Sources
- notes/items/gh-the-pr-agent-pr-agent.md: get_pr_diff and pr_generate_compressed_diff; omitted files listed as additional added, modified or deleted files; unmeasured

## History
- 2026-11-16 b54: created from PR-Agent
