---
name: A judge panel agreed closely and still undercounted real issues
kind: finding
attached_to:
  - {to: measure-labeller-agreement, as: evidence+}
---
A cross-family three-judge review panel agreed at Fleiss' kappa median 0.94 (lowest 0.85) and matched a benchmark's own judge within one F2 point on three tools, yet hand checks found real issues among its judged false positives.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: blog_numbers.txt and docs/METHODOLOGY.md; calibration covers 3 tools; agreement between model judges is not ground truth; the false-positive audit covered 48 findings (see judged-false-positives-often-real)

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to label-independent-of-compared-systems (consolidation): judges agreed closely yet real issues absent from the golden set scored as false positives: incomplete labels, not judge noise
- 2026-11-19 f-b169: verifier b169 (log 22699): unclear settled by reading sources/repos/ironbee-ai__code-review-benchmarks.md: nothing shows the golden comments came from a compared reviewer (b37 recorded they did not); the arms are judge-to-judge agreement against a hand check, so moved from label-independent-of-compared-systems to measure-labeller-agreement (evidence+): judge agreement is not ground truth
