---
name: A missing API key read as a model failure
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one benchmark regrade, 10/10 runs of one model configuration failed identically with a model-not-found error because the API key was never set in the container. One task, one configuration, reported in a script comment.

## Sources
- sources/repos/aisa-group__compaction.md: run script comment on a regrade; looked like a models or auth-plugin issue but was not

## History
- 2026-11-17 b111: created from the aisa-group compaction fork repo study
