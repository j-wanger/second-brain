---
name: An unneeded agent-built tool passed every AI review
kind: finding
attached_to:
  - {to: review-checks-correctness-not-need, as: evidence+}
  - {to: passing-code-still-erodes, as: evidence+}
---
A deleted agent-built tool held 13,671 lines, 40% of them tests, including about 490 lines of duplicate tests. AI reviewers and complexity gates passed every PR; none asked whether it should exist. Its replacement was about 200 lines.

## Sources
- notes/items/matthiasnehlsen-substack-com-p-13671-lines-deleted.md: one maintainer's case, line counts checked against the deletion PR; no cost measured but his time

## History
- 2026-11-16 b12: created from the 13,671-lines-deleted post
