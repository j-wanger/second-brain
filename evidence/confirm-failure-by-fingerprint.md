---
name: "Confirm a test failure by a masked fingerprint across reruns"
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Hash the sorted failed test ids, failure kind and excerpt with checkout paths masked, and count a failure only if two reruns give the same hash; a rerun red with a different hash is a second failure.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: confirmation proves stability; it is not a retry to green

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
