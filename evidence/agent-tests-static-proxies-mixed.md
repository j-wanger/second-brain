---
status: dropped
name: Static proxies did not rank agent tests uniformly below human tests
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
In Python test files, strong assertions were 88.1% for humans against about 85.4-85.7% for agents, unparsed ones 1.5% against 10.9%; yet agents used more boundary literals (variety 0.61 against 0.32, zero input 27.7% against 11.2%).

## Sources
- notes/items/arxiv-org-abs-2607-12068.md: Tables II, III and V; Python only, pytest-style asserts unparsed, no significance tests, numbers differ between abstract, tables and text; never correlated with mutation score

## History
- 2026-11-17 b73: created from the agent-versus-human test quality paper
- 2026-11-17 f-b73: dropped (verifier b73, logs 11253, 11254): an agent-versus-human comparison of static proxies does not test whether a checker scored on one reference is overrated; no idea covers how agent-written tests compare with human ones (store_gap)
