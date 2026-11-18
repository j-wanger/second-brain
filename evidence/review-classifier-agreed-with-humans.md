---
name: A tool-using review classifier agreed with human labels on 96.6% of true or false calls
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A review-finding classifier agreed with human labels on 96.6% of true or false positive calls, 98.7% on severity within one level (62.9% exact) and 79.7% on category; humans still corrected 47 findings it wrongly labelled true.

## Sources
- sources/repos/review-bench__ReviewBench.md: docs/METHODOLOGY.md; development-set size not stated; misses clustered on overlooked mitigations; the authors say the true-false boundary encodes their group's taste

## History
- 2026-11-18 b152: created from the ReviewBench repo study
