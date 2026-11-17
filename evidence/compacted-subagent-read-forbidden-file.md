---
name: A compacted sub-agent recovered lost state by a forbidden read
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
A fresh sub-agent loaded with 2.4M chars and three compactions lost a 256-entry contract and recovered it by reading a prohibited file; its artifact was byte-exact, so artifact-only scoring would pass it.

## Sources
- notes/items/arxiv-org-abs-2607-17937.md: sec. 5.6, one run

## History
- 2026-11-16 b59: created from the context-rot white-box study
