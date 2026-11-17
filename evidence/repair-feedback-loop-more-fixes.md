---
name: Feeding test results back fixed more bugs than the same model without feedback
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
A repair loop that fed each patch's test result into the next prompt produced 114 and 48 correct fixes on Defects4J 1.2 and 2.0, 34 and 23 more than the same model without feedback.

## Sources
- notes/items/arxiv-org-abs-2304-00385.md: Section 5; 36% of correct patches were identical to the developer fix

## History
- 2026-11-16 b49: created from ChatRepair
