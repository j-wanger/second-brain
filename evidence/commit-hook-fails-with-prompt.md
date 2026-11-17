---
name: A commit hook scans the diff and fails with a prompt saying what to do instead
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A pre-commit hook scans the diff for a forbidden pattern, such as direct calls that bypass a required library; on a match it fails the commit with output written as a prompt telling the agent what to use instead.

## Sources
- notes/items/simonwillison-net-2026-oct-13-geoffrey-huntley.md: Huntley's diagnostics-library hook

## History
- 2026-11-16 b61: created from Willison's quote of Geoffrey Huntley
