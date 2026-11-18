---
name: A done judge's reason becomes the agent's next instruction
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Have the completion judge return a structured verdict {ok, reason, impossible}; when the condition is unmet, its reason becomes the agent's next instruction, and an impossible verdict ends the goal as failed.

## Sources
- notes/items/code-claude-com-docs-en-goal.md: /goal evaluator; unmeasured
- notes/items/gh-trailofbits-claude-code-config.md: a Stop hook's fast model refuses the stop when the reply calls work pre-existing or out of scope or defers it; it may also punish honest scope reports (unmeasured)

## History
- 2026-11-16 b34: created from the /goal docs
- 2026-11-17 b73: Sources line from the Trail of Bits Claude Code config study
- 2026-11-18 b160: Sources line from the trailofbits claude-code-config repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21293): sources/repos/trailofbits__claude-code-config.md line moved to feedback-names-the-failure: a fast model reviewing the final reply for cop-outs and feeding back a reason has no structured {ok, reason, impossible} verdict or impossible exit, so it backs only part of this statement; statement unchanged
