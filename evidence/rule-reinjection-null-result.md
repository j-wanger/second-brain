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
- conflicts with: per-turn-rule-beat-startup-file

## History
- 2026-11-16 b44: created from Claude Code issue 89733 and the seatbelt plugin; presenting a rule again did not make it obeyed
- 2026-11-16 b60: conflicts-with line added for per-turn-rule-beat-startup-file (gbrain)
- 2026-11-17 b122: Sources line from the seatbelt repo note
- 2026-11-17 f-b122: verifier b122 (log 16962): seatbelt repo Sources line removed; the earlier line already cites the same seatbelt README null result
