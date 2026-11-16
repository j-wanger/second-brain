---
name: A mechanical checker declares its profile and abstains outside it
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Give each mechanical checker a declared profile and have it raise Unsupported on anything outside it (rebinding, shadowing, dynamic attribute access, eval, wildcard imports) instead of guessing.

## Sources
- notes/items/arxiv-org-abs-2610-33389.md: analysis/shield.py

## History
- 2026-11-16 b34: created from OneCodeReviewBench
