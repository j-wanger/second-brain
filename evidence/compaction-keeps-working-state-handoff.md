---
name: Carry working state across a compaction or reset in fixed fields
status: dropped
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Carry working state across every compaction or session reset as a handoff with fixed fields, such as objective, status, blockers, decisions, what worked and failed, next action and the files or identifiers in play.

## Sources
- notes/items/gh-hkuds-nanobot.md: consolidator template; triggered by token pressure, idle timeout or a command; unmeasured
- notes/items/gh-parcadei-continuous-claude.md: handoff YAML with fixed keys goal, now, test, done_this_session, blockers, questions, decisions, worked, failed, next, files; unmeasured
- sources/repos/parcadei__Continuous-Claude-v3.md: create_handoff skill: YAML handoff whose exact goal and now fields a status line parses, file:line references over code snippets; about 400 against 2000 tokens for markdown is claimed, not measured

## History
- 2026-11-16 b60: created from the nanobot repo study
- 2026-11-16 b60: statement widened to fixed handoff fields in general (written this batch); Sources line from Continuous Claude
- 2026-11-16 f-b60: dropped (verifier b60, logs 9231, 9301): the widened statement was the general case of compaction-summary-fixed-headings, a rival node; both Sources lines moved there and its statement widened minimally
- 2026-11-18 b148: Sources line from the Continuous-Claude-v3 repo study
