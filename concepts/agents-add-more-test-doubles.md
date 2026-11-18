---
name: Agent commits add test doubles more often, mostly generic mocks
aliases: [over-mocking, agent test doubles, mock density]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: passing-code-still-erodes, type: supports, why: "a test that mocks its collaborators can pass without exercising them, one way a pass rate can hide weak checking"}
  - {to: passing-code-still-erodes, type: overlaps, why: "shared: agent changes add tests more often than other changes; differs: there the doubles inside new tests, here modifying and deleting existing tests"}
status: dropped
demoted_to: agents-add-more-test-doubles
---
Coding agents add tests, and test doubles in them, more often than other committers, mostly as generic mocks; within one repository the gap is small. Harm is unmeasured, so count doubles in agent tests rather than cut by density.

## Implementations
- notes/items/arxiv-org-abs-2602-00409.md: Hora and Robbes mine 2,168 repositories with agent config files and compare agent commits with other commits on tests and doubles
- sources/repos/vitest-dev__vitest.md: the testing guide says AI tools tend to over-mock and default to happy paths, so give them the implementation and existing tests and state what not to do, such as mock no modules (unmeasured)

## History
- 2026-11-17 b79: created from the over-mocking study; no idea covered how often agents use test doubles
- 2026-11-17 f-fix-b79: overlaps relation to the new agents-skip-test-cleanup; statement unchanged
- 2026-11-18 b162: refined with the Vitest repo study; statement unchanged
- 2026-11-18 c: demoted to finding agents-add-more-test-doubles on passing-code-still-erodes: 'add tests, and test doubles in them, more often... harm is unmeasured' is an observed rate, not a decision; it is one way 'agent code can pass its tests while' weak checking hides behind 'a pass rate'.
