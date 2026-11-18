---
name: Feed surviving mutants back to the test generator each round
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
After each mutation run, give the test generator a deterministic list of surviving mutants (operator, line, mutated statement); add the new passing tests to the suite and rerun, for a fixed number of rounds.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen parsePITestReport.py and iterrun.sh, four rounds
- notes/items/arxiv-org-abs-2602-08146.md: AdverTest gives the tester one line per surviving mutant, code X mutated to Y went undetected, add a new test case; schedule T, M, T, M, T
- notes/items/testdouble-com-insights-keep-your-coding-agent-on-task-with-mutation-testing.md: the agent reads StrykerJS survivors on the changed files only, adds tests and reruns over several passes; unmeasured
- sources/repos/jmueducn__AdverTest.md: repo study, python_eval/enhance.py asks for one new test per surviving mutant and recomputes mutation score and coverage after every action

## History
- 2026-11-16 b50: created from MutGen
- 2026-11-16 f-b54: Sources line from Test Double's mutation-testing post, replacing diff-scoped-mutation-loop (verifier b54, log 8105)
- 2026-11-16 b55: Sources line added, from the AdverTest paper note
- 2026-11-17 b134: Sources line from the AdverTest repo study
