---
name: A timeout set from a stale latency reading silently switched a model check off
kind: finding
attached_to:
  - {to: thresholds-need-provenance, as: evidence+}
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A model-check timeout of 1500 ms, set from a sandbox latency reading that no longer reproduced, silently aborted 8.4% of answered calls; 3000 ms cut that to 0.28% over 1,449 calls, with p50 flat from 2 to 24 questions.

## Sources
- sources/repos/FailproofAI__failproofai.md: one provider and model, five sessions; aborted calls fell back to the regex verdict, so on a fresh install the model tier was effectively off; no circuit breaker

## History
- 2026-11-17 b93: created from the failproofai repo study
