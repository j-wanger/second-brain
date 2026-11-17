---
name: An unscoped review-fix loop mostly flagged code older than the change
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
One change ran more than fifty overnight review-fix rounds; blame showed about 59% of flagged code predated the reviewer's first pass, so the reviewer was mostly finding old bugs.

## Sources
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: internal, unaudited figures

## History
- 2026-11-16 b43: created from the Claude Code team's code review post
