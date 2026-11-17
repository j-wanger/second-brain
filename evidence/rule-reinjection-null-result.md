---
name: Re-injecting rule files did not measurably improve adherence
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A plugin that re-injects the project's rule file on compaction, resume and deep context reports a null result on whether re-injection improves adherence.

## Sources
- notes/items/gh-anthropics-claude-code-issues-89733.md: seatbelt README; method not given in the note
- conflicts with: rule-placement-compliance

## History
- 2026-11-16 b44: created from Claude Code issue 89733 and the seatbelt plugin; presenting a rule again did not make it obeyed
