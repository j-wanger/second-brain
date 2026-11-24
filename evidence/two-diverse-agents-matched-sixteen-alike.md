---
name: For 7B-8B open models on seven benchmarks, adding alike agents saturated, while two fully diverse agents could match or beat sixteen alike ones
kind: finding
attached_to:
  - {to: same-model-swarms-fail-together, as: evidence+}
  - {to: mix-models-only-of-comparable-quality, as: evidence+}
---
Scaling homogeneous agents showed strong diminishing returns and in several cases performance degraded as N grew; 2 diverse agents could match or exceed 16 homogeneous ones, which the authors attribute to strongly correlated outputs among alike agents.

## Sources
- sources/web/arxiv-2602-03794.md: vote and debate reasoning systems, not parallel writers on one change; 7B-8B open-weight models only; diversity varied models, prompts and tools together, so the gain is not credited to the model alone; the theory relies on idealized assumptions

## History
- 2026-11-24 b184: created; evidence+ on same-model-swarms-fail-together: copies of one setup gave correlated outputs and added little
- 2026-11-24 f-b184: verifier b184: name keeps the source's hedge (can match or exceed), not a claim that it held
- 2026-11-24 b187: also attached as evidence+ to mix-models-only-of-comparable-quality (among comparable 7B-8B models, diverse agents matched or beat many alike); kept on same-model-swarms-fail-together
