---
name: "Test only properties the code explicitly claims"
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
When an agent mines properties to test, it tests only what the code explicitly claims in a docstring, comment or caller, and nothing else, to keep invented contracts out of bug reports.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: hypo.md step 3
- notes/items/gh-mmaaz-git-agentic-pbt.md: hypo.md evidence rule; if no property is claimed the agent exits with a fixed sentence

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 b55: Sources line added, from the agentic-pbt repo note
