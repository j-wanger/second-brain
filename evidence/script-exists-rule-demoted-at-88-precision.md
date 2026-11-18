---
name: A corpus audit demoted a gating config rule whose regex matched prose
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Re-deriving every finding of a config checker's decidable rules over 3,837 re-cloned repositories measured 88.7% precision for its script-exists rule, whose regex matched prose; the rule was demoted from gating to advisory and refuted classes became regression fixtures.

## Sources
- sources/repos/redhat-community-ai-tools__harness-eval.md: CHANGELOG calibration release; other rules' precision not stated, corpus method in a separate repository

## History
- 2026-11-18 b152: created from the harness-eval repo study
