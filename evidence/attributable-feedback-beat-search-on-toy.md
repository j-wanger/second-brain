---
name: Attributable feedback mattered more than the search method on a toy task
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
  - {to: search-from-an-archive, as: mixed}
---
On a 625-combination task scored only by modules correct, iterative refinement solved 1/3 trials and evolution 3/3 (52.3 iterations on average); given feedback naming each module, iterative refinement solved 3/3 in 3 iterations.

## Sources
- sources/repos/algorithmicsuperintelligence__openevolve.md: k-module example; 3 trials per method, one model, evolution config tuned to the task; random search found it in 16%

## History
- 2026-11-17 b111: created from the OpenEvolve repo study
- 2026-11-17 f-b111: also attached as evidence- to search-from-an-archive (verifier b111, log 15827): with named feedback, greedy refinement solved it in 3 iterations against evolution's 52.3, so attribution, not archive search, was the main factor
- 2026-11-18 x: attached both for and against search-from-an-archive; now one mixed attachment (owner ruling: mixed type)
