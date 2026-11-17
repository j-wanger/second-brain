---
name: Each review round's fixes made most of the next round's findings
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Across long multi-agent review campaigns of 12, 9, 8 and 5+ rounds, most correctness findings in each round were defects introduced by the previous round's fixes.

## Sources
- notes/items/gh-anthropics-claude-code-issues-78346.md: self-reported by one maintainer, no control

## History
- 2026-11-16 b44: created from Claude Code issue 78346 and its author's memory repo; a review loop feeds itself, so its stop must come from outside
