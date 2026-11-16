---
name: Divide spend by verified correct results, not attempts
aliases: [effectiveness-aware cost]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
  - {to: cost-beside-accuracy, as: technique}
---
Report cost as total spend divided by correct fixes, not by attempts or by passes, so cheap wrong passes do not make a system look efficient.

## Sources
- notes/items/arxiv-org-abs-2410-06992.md: SWE-Bench+ Section 5; the paper's own cost text and table disagree

## History
- 2026-11-16 b9: created from SWE-Bench+
- 2026-11-16 b9: also attached to cost-beside-accuracy (created from AI Agents That Matter)
