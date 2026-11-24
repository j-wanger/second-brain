---
name: In open-source agent frameworks and applications, prompts appeared in around 1% of tests
kind: finding
attached_to:
  - {to: assert-the-whole-assembled-prompt, as: evidence+}
---
Across 39 open-source agent frameworks and 439 agentic applications, prompts appeared in around 1% of all tests; deterministic tools and workflows took over 70% of testing effort and the model-based plan body under 5%.

## Sources
- sources/web/arxiv-2509-19185.md: mining study of open-source Python repositories; counts tests by component, not whether they catch faults, and does not compare whole-prompt with substring assertions; the authors say application developers must adopt prompt regression testing

## History
- 2026-11-24 b184: created; evidence+ on assert-the-whole-assembled-prompt: prompt assembly is almost never under test, so prompt changes pass unseen
