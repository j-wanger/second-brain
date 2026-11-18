---
name: Each tool output line names the one next action
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
End every output line of a tool the agent polls with one named next action (wait, fix, approval, enqueue, merge, re-arm, done), so the agent need not remember the protocol.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: next= field from next_action in pr-settle.py; unmeasured
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: cues in tool results restate the next step when an agent spawns, queues or settles, such as do not poll, merge then cleanup
- sources/repos/Fission-AI__OpenSpec.md: change-status-policy.ts builds one next action as both a sentence and a bare command, so the two surfaces cannot disagree, with the allowed edit root; unmeasured
- sources/repos/PramodBasavarajMenasi__siftwise.md: every tool result carries an imperative next_step, and triage verdicts are ordered work-first so flaky failures are re-run, not fixed; unmeasured
- sources/repos/yongjip__mergetrain.md: status carries a structured next_action (code, command, requires_approval, target job), and every failing --json command emits one error envelope keyed on a stable code (unmeasured)

## History
- 2026-11-16 b38: created from shepherd-pr
- 2026-11-16 b45: Sources line from the pi-cowboy study
- 2026-11-17 b93: Sources line added from the OpenSpec repo study
- 2026-11-17 b102: Sources line from the siftwise repo study
- 2026-11-17 b122: Sources line from the pi-cowboy repo note
- 2026-11-17 f-b122: verifier b122 (log 17014): pi-cowboy repo Sources line removed; the earlier pi-cowboy line already cites the spawn and queue cues such as do not poll
- 2026-11-18 b164: Sources line from the mergetrain repo study
