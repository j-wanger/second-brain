---
name: Normalize every tool's output into one finding schema
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Convert every tool's output into one finding record (path, line range, severity, rule, source, suggested fixes), so findings from linters, tests and graders can be filtered, compared and counted the same way.

## Sources
- notes/items/gh-reviewdog-reviewdog.md: the tool's diagnostic format and parsers; read, not run

## History
- 2026-11-16 b14: created from reviewdog
