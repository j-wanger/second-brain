---
name: Run mutation testing on changed files and let the agent kill survivors
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
After the agent writes tests and sees them fail first, run mutation testing scoped to the changed and untracked source files; the agent reads surviving mutants, adds tests and reruns over several passes.

## Sources
- notes/items/testdouble-com-insights-keep-your-coding-agent-on-task-with-mutation-testing.md: StrykerJS with -m fed by an npm script; one sample module with 19 mutants, unmeasured; a person judges whether remaining survivors are testable; the note warns the loop grows the suite

## History
- 2026-11-16 b54: created from Test Double's mutation-testing post
