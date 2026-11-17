---
name: A tool-output compressor saved on a small model and shifted cost on strong ones
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A 9-gate compressor cut a small model's tool tokens 54% (29,057 to 13,359) at lowest cost, but on stronger models added 22–52k cache-read tokens from extra exploration; a proxy raised cost 60% on negative controls.

## Sources
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: token accounting report, 1120 runs over 45 tasks; the small-model cost win did not reproduce on holdout; tool tokens are local-BPE estimates, no thinking tokens

## History
- 2026-11-17 b102: created from the PointFive context-optimization benchmark
