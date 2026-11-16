---
name: Place each check by its false-positive bar
aliases: [blocking versus advisory tiers]
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
  - {to: enforce-advice-at-action-points, as: technique}
---
Blocking checks have zero effective false positives, cover correctness only and give a mechanical fix where possible; advisory review checks give fix guidance and stay under a stated false-positive rate. Style goes to review.

## Sources
- notes/items/doi-org-10-1145-3188720.md: compiler errors versus code-review warnings; the 10% review bar was "chosen somewhat arbitrarily"

## History
- 2026-11-16 b11: created from the Google static analysis study
