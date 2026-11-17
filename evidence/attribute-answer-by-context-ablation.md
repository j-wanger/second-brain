---
name: Attribute an answer to context sentences by ablating them
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Split the context into sentences, build 64 masked contexts keeping each with probability 0.5, score the fixed response's log-probability under each, and fit a sparse linear model on the masks; its coefficients say which sentences the answer used.

## Sources
- sources/repos/MadryLab__context-cite.md: ContextCite, LASSO alpha 0.01 on standardized masks; a response span is attributed by slicing its token positions; unmeasured in the repo

## History
- 2026-11-17 b98: created from the ContextCite repo study
