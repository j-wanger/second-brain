---
name: A mostly correct gate still hurt the bundle
status: dropped
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A gate blocking writes to records not read first was right on 70 of 90 fires (78%), yet the audit marks it harmful in the bundle: removing it raised success.

## Sources
- sources/repos/cvikasreddy__reason-less-verify-more-code.md: results/gate_precision_report.md; pooled across airline configs; the removal effect's unit is not stated

## History
- 2026-11-17 b120: created from the Reason Less, Verify More code repo
- 2026-11-17 f-b120: dropped (verifier b120, log 16836: one-gate-carried-the-bundle from the same audit already states that removing any of the other gates raised success)
