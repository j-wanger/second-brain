---
name: Random per-step switching of two models beat each alone
kind: finding
attached_to:
  - {to: alternate-comparable-models-per-step, as: evidence+}
  - {to: mix-models-only-of-comparable-quality, as: evidence+}
---
On 50 benchmark instances, switching at random between GPT-5 and Sonnet 4 at every step solved 39, against 33 and 32 alone; alternating them on the full set solved 333 (66.6%). Pairs far apart in strength landed in between.

## Sources
- sources/repos/OpenAgentEval__SWE-ABS.md: vendored mini-swe-agent roulette post; an easier-than-average 50-instance draw, single runs implied

## History
- 2026-11-17 b100: created from the SWE-ABS repo study
- 2026-11-24 b187: also attached as evidence+ to mix-models-only-of-comparable-quality (comparable pair beat each alone, far-apart pairs landed between); kept on alternate-comparable-models-per-step
