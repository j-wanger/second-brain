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
- notes/items/gh-sourcefrog-cargo-mutants.md: cargo-mutants runs a baseline cargo test first; default timeout 5x the baseline test time, 20 s floor, a timeout its own outcome
- sources/repos/evalplus__evalplus.md: repo study; time limit max(4 s, 4x reference runtime) per test, 4GB memory cap; timeouts fail
- sources/repos/facebookresearch__testgeneval.md: context_manager.py sets timeout=max(10, 1.5 * test_time) and logs a 95% confidence range on the estimated survival rate

## History
- 2026-11-16 b27: created from the Trail of Bits mutation testing post
- 2026-11-16 b27: Sources line from EvalPlus
- 2026-11-16 b27: Sources line from the TestGenEval repo
- 2026-11-17 b71: Sources line from cargo-mutants
- 2026-11-17 b124: Sources line from the EvalPlus repo study
- 2026-11-17 b125: Sources line added from the TestGenEval repo study
