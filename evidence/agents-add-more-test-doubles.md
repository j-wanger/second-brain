---
name: "Agent commits add test doubles more often, mostly generic mocks"
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Coding agents add tests, and test doubles in them, more often than other committers, mostly as generic mocks; within one repository the gap is small. Harm is unmeasured, so count doubles in agent tests rather than cut by density.

## Sources
- notes/items/arxiv-org-abs-2602-00409.md: Hora and Robbes mine 2,168 repositories with agent config files and compare agent commits with other commits on tests and doubles
- sources/repos/vitest-dev__vitest.md: the testing guide says AI tools tend to over-mock and default to happy paths, so give them the implementation and existing tests and state what not to do, such as mock no modules (unmeasured)

## History
- 2026-11-18 c: demoted from idea agents-add-more-test-doubles: 'add tests, and test doubles in them, more often... harm is unmeasured' is an observed rate, not a decision; it is one way 'agent code can pass its tests while' weak checking hides behind 'a pass rate'.
