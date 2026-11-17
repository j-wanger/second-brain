---
name: Carry working state across a compaction or reset in fixed fields
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Carry working state across every compaction or session reset as a handoff with fixed fields, such as objective, status, blockers, decisions, what worked and failed, next action and the files or identifiers in play.

## Sources
- notes/items/gh-hkuds-nanobot.md: consolidator template; triggered by token pressure, idle timeout or a command; unmeasured
- notes/items/gh-parcadei-continuous-claude.md: handoff YAML with fixed keys goal, now, test, done_this_session, blockers, questions, decisions, worked, failed, next, files; unmeasured

## History
- 2026-11-16 b60: created from the nanobot repo study
- 2026-11-16 b60: statement widened to fixed handoff fields in general (written this batch); Sources line from Continuous Claude
