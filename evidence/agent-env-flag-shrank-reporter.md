---
name: An agent environment flag shrank a test reporter at the source
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Setting AI_AGENT=1 in the agent's shell cut one test runner's default reporter output from 5,336 to 2,134 characters while keeping the failure details.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/09-test-log-admission.en.md; Vitest 4.1.9 only, characters not task performance; the order is free rules, then silencing the runner, then the judge

## History
- 2026-11-18 b151: created from the mu repo study
