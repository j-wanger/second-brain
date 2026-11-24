---
name: A contradiction judge blind to dates flagged updates as conflicts
kind: finding
attached_to:
  - {to: memory-fit-for-use, as: evidence+}
---
A model judge that treated every stored claim as timeless made about 60% of its residual high-severity contradiction findings temporal false positives, such as a status recorded as trial in April and confirmed in May.

## Sources
- sources/repos/garrytan__gbrain.md: CHANGELOG; one memory store, sample size not given; replaced by dated chunks in the prompt and a six-way verdict (the case to avoid is the boolean timeless judge)

## History
- 2026-11-23 b178: created from the gbrain repo study (removal lens)
