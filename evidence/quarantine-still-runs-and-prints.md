---
name: Quarantined tests still run and are counted in the output
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Run quarantined tests and print them with counts ("2 of 5 failures under quarantine"). Only explicit commands write the checked-in flaky and quarantine lists; a detected fail-then-pass is reported, not added.

## Sources
- notes/items/gh-rwx-research-captain.md: run.go and the local flakes.yaml and quarantines.yaml; a suite-wide quarantine flag still forces exit 0

## History
- 2026-11-16 b38: created from Captain
