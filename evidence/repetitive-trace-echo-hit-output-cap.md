---
name: A classifier echoed repetitive traces until it hit its output cap
kind: finding
attached_to:
  - {to: vary-repeated-context, as: evidence+}
---
10 of 2,292 classifier requests (0.44%) hit gpt-4o's 16,384-token output ceiling through degenerate repetition echoed from repetitive input traces; a retry-only addendum capping quotes at 5 of 300 characters fixed them.

## Sources
- sources/repos/wiser-human-experimental__evilgenie-escalation.md: verification/monitoring_classifier/pass1_prompt.py; one batch run

## History
- 2026-11-18 b163: created from the evilgenie-escalation repo study; repetitive input drove degenerate output
