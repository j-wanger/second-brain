---
name: An agent environment flag shrank a test reporter at the source
kind: finding
attached_to:
  - {to: runner-shrinks-output-when-agent-detected, as: evidence+}
---
Setting AI_AGENT=1 in the agent's shell cut one test runner's default reporter output from 5,336 to 2,134 characters while keeping the failure details.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/09-test-log-admission.en.md; Vitest 4.1.9 only, characters not task performance; the order is free rules, then silencing the runner, then the judge

## History
- 2026-11-18 b151: created from the mu repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): agent-targeted vs default output of one tool
- 2026-11-19 f-b169: verifier b169 (log 22782): moved from tool-interface-is-context to the technique runner-shrinks-output-when-agent-detected (evidence+): it measures one such agent-detected reporter, as that technique's Sources line says
