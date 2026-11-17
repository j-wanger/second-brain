---
name: A deterministic behaviour monitor beat an agent checker on precision, time and cost
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: check-properties-over-the-trace, as: evidence+}
---
A deterministic temporal-logic monitor reached 88.7% precision (274 of 309 reports confirmed); an agentic checker reached 57.2%, took about 558 minutes per site against 30, and cost $2.04 per site against zero.

## Sources
- notes/items/arxiv-org-abs-2609-17959.md: Section 6; precision only, recall not measured; the 31 test sites were model-generated and two authors labelled the reports

## History
- 2026-11-17 b73: created from the accessibility temporal-monitor paper
