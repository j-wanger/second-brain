---
name: Reduce a runtime failure to one line per frame in the test
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
For a repair prompt, reduce each runtime failure to one line per stack frame inside the generated test class (test name, line number, exception), so the prompt carries locations instead of full stack traces.

## Sources
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: AbstractRunner.java; unmeasured

## History
- 2026-11-17 b109: created from the chatunitest-core repo study
