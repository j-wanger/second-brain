---
name: Write each behaviour property as trigger, expected outcome and needed observations
kind: technique
attached_to:
  - {to: check-properties-over-the-trace, as: technique}
---
For each failure to check, name the triggering interaction, the expected outcome after it, and the observations needed to decide, then encode it as a temporal formula over the recorded states.

## Sources
- notes/items/arxiv-org-abs-2609-17959.md: Section 4.3.1 and Appendix E, which also lists failures they could not formalize

## History
- 2026-11-17 b73: created from the accessibility temporal-monitor paper
