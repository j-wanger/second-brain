---
name: Set the per-mutant timeout from a baseline run of the suite
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run the test suite once on unmutated code first, and set each mutant's timeout from that run, for example twice the baseline time.

## Sources
- notes/items/blog-trailofbits-com-2026-04-01-mutation-testing-for-the-agentic-era.md: mewt runner.rs; resume retests timeouts rather than treating them as final
- notes/items/gh-evalplus-evalplus.md: EvalPlus scales time limits to the reference's own runtime, default 4x
- notes/items/gh-facebookresearch-testgeneval.md: TestGenEval: per-mutant timeout max(10, 1.5 x measured suite time), a 3600 s cap on the run, timeouts logged as MutationTimeout

## History
- 2026-11-16 b27: created from the Trail of Bits mutation testing post
- 2026-11-16 b27: Sources line from EvalPlus
- 2026-11-16 b27: Sources line from the TestGenEval repo
