---
name: Veto a final answer after code edits with no fresh verification
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At stop, veto the agent's final answer when the turn edited code without fresh verification evidence; skip prose-only edits and stop nudging after two attempts.

## Sources
- notes/items/arxiv-org-abs-2609-00006.md: Hermes agent/verification_stop.py, read by the note; default off; a targeted pass satisfies it, so tests outside the change are not forced
- notes/items/gh-primefoldtools-andon.md: Andon's opt-in tool mode: a done-claim needs a passing allowlisted test run in the harness transcript with no edit after it
- notes/items/gh-qybaihe-mu.md: mu's turn.completion decides mostly from harness facts: files edited and whether a command ran after the last edit
- notes/items/gh-bekirefeoglu-proof-of-green.md: blocks turn end when code was edited and no passing test ran after the last edit, judged from recorded commands and real exit codes, never the agent's text
- sources/repos/BekirEfeoglu__proof-of-green.md: core/policy.cjs; blocks once, naming up to 5 files, with an honest-exit clause

## History
- 2026-11-16 b33: created from the Harness Engineering source study
- 2026-11-16 b38: Sources line from Andon
- 2026-11-16 b38: Sources line from mu
- 2026-11-16 b44: Sources line added from proof-of-green
- 2026-11-17 b89: Sources line from the proof-of-green repo note
