---
name: Agents passed their task but missed defects nobody named
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Across 11 models, mean resolve rate was 60.7% but only 14.8% also passed a later fix's held-out tests (range 6.1-24.5%); silent defects were avoided less than loud ones, 12.5% against 18.5%.

## Sources
- notes/items/arxiv-org-abs-2611-01181.md: Foresight-SWE Table 1, 212 instances; only defects humans later found count

## History
- 2026-11-16 b52: created from Foresight-SWE
