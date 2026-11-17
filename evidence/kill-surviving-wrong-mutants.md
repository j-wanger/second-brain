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
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: PROBE (property tests) asks for up to 3 minimally changed wrong versions per round, the planner adds a property failing each survivor and passing the real code, at most 3 rounds; no loosening step

## History
- 2026-11-16 b13: created from SWE-ABS
- 2026-11-16 b26: Sources line from PROBE; statement unchanged
- 2026-11-16 b58: Sources line from PROBE (property-based testing); statement unchanged
