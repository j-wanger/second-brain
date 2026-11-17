---
name: A tool-output compressor's small-model saving did not hold on holdout
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In characterization runs a 9-gate compressor cut a small model's tool tokens 54% (29,057 to 13,359), but that cost win did not reproduce on holdout; on stronger models extra exploration added 22–52k cache-read tokens; a proxy raised negative-control cost 60%.

## Sources
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: token accounting report, 1120 runs over 45 tasks; the small-model cost win did not reproduce on holdout; tool tokens are local-BPE estimates, no thinking tokens

## History
- 2026-11-17 b102: created from the PointFive context-optimization benchmark
- 2026-11-17 f-b102: restated (verifier b102, log 14665): the small-model cost win came from characterization runs and did not reproduce on holdout; name and statement no longer assert it as settled
- 2026-11-17 f-fix-b103: restated (verifier fix-b103, log 15275): the holdout failure belongs to the cost win, not the 54% token cut; the 'from extra exploration' cause restored
