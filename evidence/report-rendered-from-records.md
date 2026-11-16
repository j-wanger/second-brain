---
name: Render report regions from the records and fail if hand-edited
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Render the report's regions from the JSON finding records, and have verification fail when a rendered region was edited by hand, so the report cannot drift from the records behind it.

## Sources
- notes/items/gh-kyy-logs-code-review-gate-skill.md: verify-report and gate-pass re-check the report against the JSON

## History
- 2026-11-16 b37: created from code-review-gate-skill
