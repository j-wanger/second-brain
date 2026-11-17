---
name: Carry review findings across pushes by a stable id
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Give each review finding an id hashed from file and content, keep the state on the change, feed earlier findings back tagged active, resolved or dismissed, and require still-valid ones repeated word for word so ids survive.

## Sources
- notes/items/gh-the-pr-agent-pr-agent.md: review_finding_state.py, 12-hex SHA-256 ids in a hidden PR comment; the note infers that a reworded finding resolves the old one and opens a new one, inflating fix counts

## History
- 2026-11-16 b54: created from PR-Agent
