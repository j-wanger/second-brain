---
name: Undefined references dominated the correctness issues AI commits introduced
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Undefined variable or reference made up 23,856 of 28,931 correctness issues introduced by AI-attributed commits: code that is locally plausible but inconsistent with its context.

## Sources
- notes/items/arxiv-org-abs-2603-28592.md: Pylint, ESLint and Semgrep on changed lines

## History
- 2026-11-17 b74: created from the AI commit debt study (2603.28592)
