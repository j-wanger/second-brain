---
name: "Agents add tests more often but modify and delete them less"
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Within repositories, coding agents add tests more often than people but modify or delete existing ones less, most in cleanup-only changes, though repositories vary more than this gap. Report which existing tests exercise a change and whether it updated them.

## Sources
- notes/items/arxiv-org-abs-2610-35297.md: within-repository comparison of agent-supported and human Java PRs; it measures whether a PR adds, modifies or deletes tests, not suite growth; the reporting advice is the paper's section 6.4
- sources/repos/perplexityai__SPACE.md: SPACE's test-economy rules say zero new tests is right when no coverage gap exists, and a review round revises the existing regression test instead of adding one per round (unmeasured)

## History
- 2026-11-18 c: demoted from idea agents-skip-test-cleanup: 'add tests more often... but modify or delete existing ones less' is a measured pattern; the decision it informs (track what a pass rate hides beside it) is decided by 'a pass rate hides it. Track structure... beside the pass rate'.
