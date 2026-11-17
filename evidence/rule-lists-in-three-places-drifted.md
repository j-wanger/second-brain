---
name: Exclusion rules kept in three places had already drifted apart
kind: finding
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: evidence+}
---
A security-review tool kept its exclusion rules in three places (scan prompt, regexes, filter prompt); they had already drifted, with categories in the regex list missing from the scan prompt.

## Sources
- notes/items/gh-anthropics-claude-code-security-review.md: claude-code-security-review: open redirect and SSRF-in-HTML in the regexes, not the scan prompt

## History
- 2026-11-16 b62: created, from the claude-code-security-review repo
