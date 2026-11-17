---
name: A fresh model judges a done condition held outside the conversation
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Decide completion with a fresh model rather than the one doing the work, after each turn, against a done condition the harness holds outside the conversation, so the condition survives resume and compaction.

## Sources
- notes/items/code-claude-com-docs-en-goal.md: /goal installs a session-scoped prompt Stop hook; a small fast model judges; unmeasured
- sources/repos/OthmanAdi__planning-with-files.md: a run-until-done command derives its condition from the plan file, so a judge that reads only the transcript ends the loop when the plan is done; unmeasured

## History
- 2026-11-16 b34: created from the /goal docs
- 2026-11-17 b101: Sources line from the planning-with-files repo study
