---
name: Mark validation boundaries so defensive checks flag only core logic
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
A boundary comment inside a function body marks it as an input-validation boundary and hides defensive-pattern findings there, so validation is allowed at the edges but still flagged in core logic.

## Sources
- sources/repos/gabeorlanski__scb-check.md: README.md and tree_walking/directives.py; unmeasured

## History
- 2026-11-17 b126: created from the scb-check repo study
