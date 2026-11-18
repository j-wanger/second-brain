---
name: New correction rules fell off after two months of use
status: dropped
dropped_why: "verifier b109 (log 15491): a one-user fall in new-rule creation, read by its author as the library covering past corrections, does not compare enforced checks with advice held in memory"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
One author's correction-rule library grew to about 280 rules in two months of daily use, then new-rule creation fell by 97%; 88% of rules were right on the first write and never revised.

## Sources
- sources/repos/YujunZhou__tellonce.md: README; one user, self-reported, no control; the author reads the fall as the library covering past corrections

## History
- 2026-11-17 b109: created from the tellonce repo study
- 2026-11-17 f-b109: dropped (verifier b109, log 15491): the source reads the fall as the library covering past corrections, which says nothing about where advice is checked; one user, no control
