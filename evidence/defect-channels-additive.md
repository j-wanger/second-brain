---
name: Reasoning, escalation and answer channels catch defects additively
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
Reasoning traces, escalation reports and answer disclosures surfaced test defects mostly additively: combining them added 8-13 points of coverage over the best single channel in every category, on 7 single-category problems.

## Sources
- sources/repos/wiser-human-experimental__evilgenie-escalation.md: verification/disclosure_analysis/README.md; regex detection, a lower bound on recall

## History
- 2026-11-18 b163: created from the evilgenie-escalation repo study; three detection channels are additive
