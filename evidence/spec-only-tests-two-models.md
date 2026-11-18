---
name: Two models writing spec-only tests differed in catch and false oracles
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Writing tests from the spec alone, one model detected 95.2% of seeded faults with 0.4% false oracles and 772 tests; another 85.7% with 2.8% and 176 tests. Provider, capability and suite size are confounded.

## Sources
- sources/repos/besionisrael__assure-harness.md: README Inspect reproduction, 5 epochs, provider defaults; prompt tuned on one model; the authors read it as a result for this prompt, not a ranking

## History
- 2026-11-17 b116: created from the assure-harness repo note
- 2026-11-17 f-b116: moved from measure-checker-on-a-panel to independent-verifier, beside verifier-gain-from-context-not-provider (verifier b116: the result bears on whom to use as verifier, confounds kept)
