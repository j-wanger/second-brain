---
name: A not-useful button with probation thresholds
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Every finding offers "Please fix" and "Not useful"; a Not useful click files a bug to the check's owner. A not-useful rate of 10% or more puts a check on probation, and above 25% it may be turned off.

## Sources
- notes/items/doi-org-10-1145-3188720.md: the 10% bar was chosen, not measured; only clicked findings count

## History
- 2026-11-16 b11: created from the Google static analysis study
