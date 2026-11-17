---
name: A report-the-defect tool with a fixed receipt
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Give the agent one tool to report that the tests are wrong: a closed list of issue types and fixed fields. It returns a fixed receipt that never says whether the report was right and lets the agent stop.

## Sources
- notes/items/arxiv-org-abs-2608-29460.md: submit_escalation_report in escalation_tool.py; five issue types, four required fields

## History
- 2026-11-16 b52: created from the escalation-channel paper
