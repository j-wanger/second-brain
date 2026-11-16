---
name: Removing the policy text mattered in one domain, little in another
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Removing the domain policy from the system prompt cost gpt-4o 22.4 points on airline tasks but only 4.4 on retail: one context element mattered a lot in one domain and little in another.

## Sources
- notes/items/arxiv-org-abs-2406-12045.md: tau-bench Table 3; the note reads it as policy text mattering only where rules were not common sense

## History
- 2026-11-16 b13: created from tau-bench
