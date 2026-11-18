---
name: Gate a score as a ratchet against the base, not a threshold
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Gate each commit as a ratchet against the base: fail when any file's score drops below its base score, rather than when it falls under a fixed threshold.

## Sources
- notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md: hooks/pre-commit and src/delta.rs compute_verdict
- sources/repos/codescene-oss__codescene-mcp-server.md: src/delta.rs counts a new file or a lower score as degraded and fails the gate on any degraded file; guidance says refactor, don't declare done

## History
- 2026-11-16 b34: created from the CodeScene refactoring case
- 2026-11-17 b119: Sources line from the codescene-mcp-server repo study; statement unchanged
