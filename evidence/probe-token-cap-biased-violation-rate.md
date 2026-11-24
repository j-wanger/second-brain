---
name: A token cap on the measurement probe understated one model's violation rate
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
One model's final constraint-restatement probes were cut at the probe's 1,024-token cap; replaying all 228 at 4,096 tokens on the stored contexts gave full recall, and its knows-but-violates rate under pressure became 25.0% (19/76) against 18.4% published.

## Sources
- sources/repos/kruthof__driftbench.md: CHANGELOG; one model; the probe is re-asked on stored contexts, the conversations are not rerun

## History
- 2026-11-23 b179: created from DriftBench note item 12 (measurement lens)
