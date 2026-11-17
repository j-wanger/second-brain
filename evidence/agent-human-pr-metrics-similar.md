---
name: Size and complexity metrics barely separated agent and human pull requests
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence-}
---
Across 3,858 Python pull requests, lines of code, blank lines and cyclomatic complexity changed little differently for agent and human PRs; the largest gap was humans removing more multi-line strings (26.26 vs 8.47).

## Sources
- notes/items/arxiv-org-abs-2601-21276.md: AIDev, repos over 500 stars, Radon metrics before and after each changed file; single PRs, not iterations

## History
- 2026-11-17 b74: created from the agent PR redundancy study (2601.21276)
