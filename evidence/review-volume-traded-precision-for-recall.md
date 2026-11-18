---
name: Reviewers that raised more findings had higher recall and lower precision
kind: finding
attached_to:
  - {to: more-findings-dilute-each, as: evidence+}
---
Across 52 single-call review configurations on 50 PRs, those averaging under 3.5 findings per PR had mean precision 49.7 and recall 43.1; those over 6.5 had precision 27.9 and recall 70.0.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: reports/full-r123/blog_numbers.txt; correlational across configurations; precision is a lower bound since the golden list is incomplete

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
