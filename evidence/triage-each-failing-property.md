---
name: "Triage each failing property test before reporting"
kind: technique
attached_to:
  - {to: revise-self-tests-or-code, as: technique}
---
After each failing test, triage reproducibility, input legitimacy (do callers validate first?), whether the property is claimed, and impact; a false alarm sends the agent back to refine the generator, and passing tests are checked as meaningful.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: hypo.md step 5
- notes/items/gh-mmaaz-git-agentic-pbt.md: step 5 rubric; a passing test is checked for trivial inputs or testing only a wrapper

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 b55: Sources line added, from the agentic-pbt repo note
