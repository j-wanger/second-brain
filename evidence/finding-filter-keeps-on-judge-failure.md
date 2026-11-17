---
name: A per-finding judge that keeps the finding when its call fails
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Judge each surviving finding in its own model call with the whole file and a list of precedents ('X is not a problem because Y'); if the call fails, keep the finding, so a failure never silently removes one.

## Sources
- notes/items/gh-anthropics-claude-code-security-review.md: claude-code-security-review analyze_single_finding; benefit unmeasured, one call per finding

## History
- 2026-11-16 b62: created, from the claude-code-security-review repo
