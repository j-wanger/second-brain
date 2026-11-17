---
name: A trained stop monitor barely beat step count and caught few failures
kind: finding
attached_to:
  - {to: spend-before-the-run, as: evidence+}
---
A trained failure monitor reached AUC 0.56-0.62 against 0.47-0.53 for step count; on one model it cut cost per retained solve 4.5% while keeping 99.0% of successes, catching only 5% of failures.

## Sources
- notes/items/arxiv-org-abs-2610-25525.md: Table 1; offline replay on SWE-bench Verified with GPT-5.6 Luna

## History
- 2026-11-16 b67: created from StopLoss
