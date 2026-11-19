---
name: Give the solver the signatures the hidden tests call
kind: technique
attached_to:
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
List for the solver only the new or changed signatures that the hidden tests call directly, so tests do not judge names it would have to guess.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 interface hints target implicit naming; no ablation of the hints
- sources/repos/SWE-rebench__SWE-rebench-V2.md: prompts/annotations/interfaces.j2 keeps only interfaces the test patch calls explicitly; they are appended to the issue text
- sources/repos/multi-swe-bench__multi-swe-bench.md: a hints field on every instance describes the variables newly defined in the test and fix patches; no ablation
- sources/repos/scaleapi__SWE-bench_Pro-os.md: repo study, the task text is the issue plus a Requirements and a New interfaces introduced section; unmeasured

## History
- 2026-11-16 b17: created from SWE-rebench V2
- 2026-11-17 b104: Sources line from the SWE-rebench V2 repo study
- 2026-11-18 b143: Sources line from the Multi-SWE-bench repo study
- 2026-11-18 b154: Sources line from the SWE-bench Pro repo study; statement unchanged
- 2026-11-19 b170: moved from measure-checker-on-a-panel to task-instruction-matches-hidden-tests (consolidation): member of the new idea task-instruction-matches-hidden-tests: states in the instruction the interfaces the hidden tests call; no candidates are run against the tests
