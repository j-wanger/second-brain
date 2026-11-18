---
name: A decoy control exposed false matches concentrated in one problem
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A decoy request asking a trace classifier about a defect not present showed a 31.9% overall false-match rate, concentrated in pairs touching one problem (95.2% and 70.8%) against 0.0% for others, whose defect models described generically.

## Sources
- sources/repos/wiser-human-experimental__evilgenie-escalation.md: verification/monitoring_classifier/README.md; one gpt-4o batch run

## History
- 2026-11-18 b163: created from the evilgenie-escalation repo study; a decoy control on a trace classifier
