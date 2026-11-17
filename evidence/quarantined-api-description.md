---
name: "Show a coding agent only a formatted API description of third-party code"
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
A quarantined model turns third-party docs or code into a strictly formatted API description, such as method names capped at 30 characters; the coding agent sees only that. The utility cost is significant: it loses prose and examples.

## Sources
- notes/items/arxiv-org-abs-2506-08837.md: Section 4.10

## History
- 2026-11-16 b55: created, from the injection design-patterns paper note
