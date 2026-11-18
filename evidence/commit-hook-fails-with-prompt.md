---
name: A commit hook scans the diff and fails with a prompt saying what to do instead
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A pre-commit hook scans the diff for a forbidden pattern, such as direct calls that bypass a required library; on a match it fails the commit with output written as a prompt telling the agent what to use instead.

## Sources
- notes/items/simonwillison-net-2026-oct-13-geoffrey-huntley.md: Huntley's diagnostics-library hook
- sources/repos/codescene-oss__codescene-mcp-server.md: the health-gate pre-commit hook lists degraded files and names the tool and skill the agent should run next

## History
- 2026-11-16 b61: created from Willison's quote of Geoffrey Huntley
- 2026-11-17 b119: Sources line from the codescene-mcp-server repo study; statement unchanged
