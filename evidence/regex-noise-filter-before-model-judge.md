---
name: "Drop known-noise findings by regex before any model filter, with a reason"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run pre-compiled regexes over each model finding's title and description to drop known-noise categories before any model filter, recording the stage and reason for each drop. Regex on free text can drop a real finding.

## Sources
- notes/items/gh-anthropics-claude-code-security-review.md: claude-code-security-review findings_filter.py HardExclusionRules (miss rate unmeasured)

## History
- 2026-11-16 b62: created, from the claude-code-security-review repo
