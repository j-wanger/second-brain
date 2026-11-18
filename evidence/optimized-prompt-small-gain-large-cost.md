---
name: An optimized prompt edged zero-shot at far greater length and rollouts
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On an exact-match benchmark, a GEPA-optimized prompt scored 0.412 (n=30) and 0.4288 (n=100) against zero-shot's 0.392 and 0.4209, using 62 rollouts and 8103 characters against none and 906.

## Sources
- sources/repos/lanshi17__APC.md: experiments/apcbench/real_hle.json; one seed per batch, model not named, no significance test, the n=30 batch is the pre-registered verdict

## History
- 2026-11-18 b138: created from the APC repo study
