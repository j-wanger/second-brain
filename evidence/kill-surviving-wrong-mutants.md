---
name: Generate plausible wrong patches and kill the survivors
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
An agent writes a subtly wrong patch that still passes the tests. A surviving wrong mutant gets a new test that kills it and that the reference passes; an equivalent mutant that fails a test gets that test loosened.

## Sources
- notes/items/arxiv-org-abs-2603-00520.md: SWE-ABS Stage II, two mutants per instance, up to three tries per killing test; ablation: initial tests strengthened 190 of 500 instances, coverage added 8, mutation 53; about $2.50 and 18.5 minutes per instance
- notes/items/arxiv-org-abs-2604-01518.md: PROBE gives the model the reference fix and one survivor, asks for a behaviour analysis and test plan, then tests through public APIs
- sources/repos/OpenAgentEval__SWE-ABS.md: mutation prompt asks for a behaviour-changing, issue-related patch passing the test patch; a judge votes 3 times by majority; a second agent works on gold and mutant checkouts

## History
- 2026-11-16 b13: created from SWE-ABS
- 2026-11-16 b26: Sources line from PROBE; statement unchanged
- 2026-11-16 b58: Sources line from PROBE (property-based testing); statement unchanged
- 2026-11-16 f-b58: PROBE Sources line removed (verifier b58, log 8798): PROBE has no loosening step, so it backs only part of the statement; left out
- 2026-11-17 b100: Sources line from the SWE-ABS repo study
- 2026-11-17 b105: Sources line from the PROBE repo study
- 2026-11-17 f-b105: PROBE repo Sources line removed (verifier b105, log 15106): PROBE has no loosening step, the ground f-b58 already ruled on; its adversary loop's effect is adversary-raised-property-mutation-score
