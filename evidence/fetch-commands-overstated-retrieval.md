---
name: Counting fetch commands overstated retrieval about twofold
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
On one repository's corpus, 27 of 57 agent doc-fetch attempts returned only navigation chrome, page titles or Page Not Found, so counting attempts as retrievals overstated retrieval by about 2x.

## Sources
- sources/repos/dangtruong01__swe-cc-arxiv.md: retrieval.py code comment; one corpus, 57 attempts, a development-time measurement

## History
- 2026-11-17 b121: created from the SWE-CC repo study
