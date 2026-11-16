---
name: Refining against real acceptance tests broke other behaviour
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Refining against the real acceptance tests raised Claude resolves only from 229 to 243; 5.8% (Claude) and 11.3% (GPT-4o) of gold-passing patches then broke regression tests the loop did not see.

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: Table 3

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study
