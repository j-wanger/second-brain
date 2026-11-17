---
name: A trajectory summary as monitor input lowered its recall
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
Adding a global trajectory summary to a failure monitor's input, beside the recent raw steps, made its recall worse.

## Sources
- notes/items/arxiv-org-abs-2608-03222.md: Fail-Fast, Restart-Smart Table 5; the claim that text summaries anchor a retry is stated, not ablated

## History
- 2026-11-16 b51: created from Fail-Fast, Restart-Smart
