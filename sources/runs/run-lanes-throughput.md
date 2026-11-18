---
type: run
id: run-lanes-throughput
preregistered: false
tests: [fan-out-only-for-separable-work, cap-parallel-agents-at-the-constraint]
feature: parallel-lanes
artifacts: [review/runs/throughput.json]
status: done
---
## Question
How much faster did ingest run in four parallel lanes per round than one batch at a time?

## Design
Git commit times, batch preregister to batch ingest, b7 to b22 (serial, one verifier) and b23 to b165 (four lanes per round plus a fix lane; two verifiers from b47; repo-study batches from b86). Active time counts gaps between consecutive commits only up to 60 minutes, so pauses (a usage limit, stops for repair) are excluded. Not preregistered.

## Results
- Serial: 16 batches, 447 active minutes, 27.9 active minutes per batch.
- Lanes: 143 batches, 1708 active minutes, 11.9 active minutes per batch.
- Mean time from a batch's preregister commit to its ingest commit: 24.5 minutes serial, 21.8 minutes in lanes.

## Limits
Not a controlled comparison: verifier count, batch size and source type changed over the period. Each batch took about as long in lanes as alone; the gain is from running four at once, bounded here by the 8-agent concurrency cap. Merge repair time is included in lanes' active time.

## For each idea
- fan-out-only-for-separable-work: supports: batches with disjoint sources ran four at once at about the same per-batch time, a 2.3x throughput gain.
- cap-parallel-agents-at-the-constraint: no decision: the concurrency cap was fixed, so the run cannot show where more lanes stop paying.
