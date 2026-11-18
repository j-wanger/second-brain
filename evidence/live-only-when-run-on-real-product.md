---
name: Mark a test scenario live only when it ran against the real product
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Mark a test scenario live only when it ran against the real product; otherwise report it as untested, with a reason, rather than as passed.

## Sources
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes TestScenario.Live
- sources/repos/ucr-riple__NITR.md: the agent adapter's README says credential-free CI validates its contract but does not substitute for a live check against a real CLI version
- sources/repos/ulab-uiuc__LLMRouter.md: a router eval's results page says its numbers come from mock fixtures and check wiring and metric math, not model quality

## History
- 2026-11-16 b62: created, from the no-mistakes repo
- 2026-11-18 b161: Sources line from the NITR repo note
- 2026-11-18 b161: Sources line from the LLMRouter repo note
