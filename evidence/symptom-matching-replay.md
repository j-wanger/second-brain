---
name: Matching abstracted failure symptoms called flakes with high precision and saved most re-run time
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Replayed over 13,168 failures from empty memory, symptom matching had precision at least 0.958 and recall 0.42 to 0.76; abstraction raised recall from 0.50 to 0.76, and matching saved 58% of re-run machine time.

## Sources
- notes/items/arxiv-org-abs-2310-06298.md: six months of SAP HANA failures; recall needs recurrence, a flake seen once never matches; the arXiv v2 says 62% saved

## History
- 2026-11-16 b41: created from the SAP HANA flaky-symptom matching paper
