---
name: Unforced, a planning skill's resume advantage shrank and a plain plan beat it
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
On an unforced variant of a killed-run resume test, a state-file planning skill took 7.2 turns, a plain plan skill 6.8 and a keep-state-in-files approach 8.2; the skill's earlier 5.0 came from a since-replaced recovery not re-run.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: docs/evals.md; author-run, harness-authored tasks, Claude Code only, raw runs not tracked
- conflicts with: state-files-cut-resume-turns

## History
- 2026-11-17 f-b101: created (verifier b101, log 14606): moved off the state-files-cut-resume-turns Sources line; it limits that finding's 5.0 against 8.3 gap
