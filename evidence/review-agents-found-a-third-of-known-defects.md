---
name: Review agents found about a third of known defects; useful-looking comments did not mean detection
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On pull requests each holding one known defect, the best review agents found it in about 33% of instances; a commercial reviewer had 78% useful comments but an 8.1% known-defect detection rate.

## Sources
- notes/items/arxiv-org-abs-2611-02566.md: Python only, 11 repositories, one known defect per instance, so another real bug counts as a suggestion; SWE-Bench code likely in training data

## History
- 2026-11-16 b43: created from CR-Bench-v2
