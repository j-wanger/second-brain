---
name: Deterministic pseudonyms left prompt caching working
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
  - {to: keep-private-values-out-of-context, as: evidence+}
---
With deterministic pseudonyms replacing personal data in every request, two agent loops kept 88% and 82% prompt-cache hits over 10 and 6 requests, with 0 real values leaked.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: docs/RESEARCH.md; one scenario, one model, read-only and sandboxed, 16 requests in all

## History
- 2026-11-18 b138: created from the veil repo study
- 2026-11-18 f-b138: also attached evidence+ to keep-private-values-out-of-context (verifier b138, log 18875): it is the measured cost and leak count of pseudonymize-private-values-in-requests, a technique of that idea
