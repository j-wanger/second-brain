---
name: Model-written unit tests beat a random generator on coverage
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On 25 npm packages (1,684 functions), model-written tests reached median 70.2% statement and 52.8% branch coverage against a feedback-directed random generator's 51.3% and 25.6%; a median 48% of generated tests passed.

## Sources
- notes/items/arxiv-org-abs-2302-06527.md: RQ1-RQ4, gpt-3.5-turbo against Nessie; fault detection never measured; failures mainly timeouts from a missing done() (22.7%), type errors (20.0%) and assertion errors (19.2%); a median 61.4% had non-trivial assertions

## History
- 2026-11-16 b54: created from TestPilot
- 2026-11-16 b57: Sources line from the TestPilot repo study
- 2026-11-16 f-b57: TestPilot repo Sources line removed (verifier b57, log 8694): the repo note gives no generator baseline, so it does not support the comparison; already held via arxiv-org-abs-2302-06527
