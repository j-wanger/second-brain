---
name: Put a rollout id in the cache key to resample cached calls
kind: technique
attached_to:
  - {to: vary-noise-sources-across-repeats, as: technique}
---
To draw fresh samples of a call behind a response cache, add a rollout id to the cache key, strip it before the provider call and set temperature non-zero; at temperature 0 the id changes nothing, so warn.

## Sources
- sources/repos/stanfordnlp__dspy.md: dspy/clients/lm.py and execution.py; the reflective optimizer copies its model with rollout_id and temperature 1.0 (unmeasured)

## History
- 2026-11-18 b157: created from the DSPy repo study
