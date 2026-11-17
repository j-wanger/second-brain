---
name: Agent commits add test doubles more often, mostly generic mocks
aliases: [over-mocking, agent test doubles, mock density]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: passing-code-still-erodes, type: supports, why: "a test that mocks its collaborators can pass without exercising them, one way a pass rate can hide weak checking"}
  - {to: agents-skip-test-cleanup, type: overlaps, why: "shared: agent changes add tests more often than other changes; differs: there the doubles inside new tests, here modifying and deleting existing tests"}
---
Coding agents add tests, and test doubles in them, more often than other committers, mostly as generic mocks; within one repository the gap is small. Harm is unmeasured, so count doubles in agent tests rather than cut by density.

## Implementations
- notes/items/arxiv-org-abs-2602-00409.md: Hora and Robbes mine 2,168 repositories with agent config files and compare agent commits with other commits on tests and doubles

## History
- 2026-11-17 b79: created from the over-mocking study; no idea covered how often agents use test doubles
- 2026-11-17 f-fix-b79: overlaps relation to the new agents-skip-test-cleanup; statement unchanged
