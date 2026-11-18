---
name: Naming the failing tests repaired far more than a bare failure bit
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Naming the failing tests once repaired 44.5% and 37.1% of misses for two models, against 16.8% and 12.6% for a bare failure bit; four rounds of insisting did not reach the named round.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: test-name and insist arms
- conflicts with: bare-rounds-catch-up-to-named-feedback

## History
- 2026-11-16 b52: created from BOBA
- 2026-11-17 b113: conflicts line added; the BOBA-bench repository reports bare rounds catching up with one named round after 3 to 4 rounds
