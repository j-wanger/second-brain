---
name: Score a crash in the candidate's own code as its failure
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a rollout's exception traceback passes through a file under the candidate's own directory, score it 0 as the candidate's failure rather than drop it as infrastructure error; dropping would hide about 0.056 of regression.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/trials.py; the figure is for a candidate crashing on 10% of tasks the incumbent passes; contrasts with crash-means-undefined; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
