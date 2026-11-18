---
name: Write reviewer guidance short and failure-specific
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Keep reviewer guidance short: state what failure looks like in this repository, cap nits, list paths to skip, require file and line as evidence, and say plainly when nothing needs fixing.

## Sources
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: advice for the REVIEW.md file in the product docs
- sources/repos/umputun__revdiff.md: .revmux/profile.md gives automated reviewers ranked failure classes, a reporting bar, conditions to check before calling a class noise, and conventions that are not defects

## History
- 2026-11-16 b43: created from the Claude Code team's code review post
- 2026-11-18 b161: Sources line from the revdiff repo note
