---
name: A fast presubmit gate predicted most later test results
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Gating submits on only fast, reliable tests, a presubmit pass predicted a 95%+ pass on the remaining tests, with an average submit wait of about 11 minutes.

## Sources
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: Google SWE book ch. 23; Google-scale data; teams accept some lost coverage and rollbacks

## History
- 2026-11-16 b32: created from the Google SWE book ch. 23
