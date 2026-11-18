---
name: A names-only index with on-demand search did no worse than a full index
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: memory-index-retrieve-read, as: evidence+}
  - {to: precompute-before-the-question, as: evidence-}
---
A resolver given a 405-word index of idea names, searching for statements on demand, reached a mean 19.5 of 21 expected outcomes against 16.5 with a 7,124-word index of every statement, at 7% fewer tokens; two runs per arm.

## Sources
- sources/runs/exp-index-size.md: own run, preregistered; two runs per arm, one labeller, one model; the difference is within the spread between runs of one arm; tokens did not fall run by run

## History
- 2026-11-18 b166: created from own run exp-index-size
