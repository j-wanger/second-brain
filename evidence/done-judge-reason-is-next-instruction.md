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
- sources/repos/trailofbits__claude-code-config.md: README only, not in the shipped settings: a fast model reviews the final reply for cop-outs and its reason forces continuation; without a raw-JSON instruction the hook silently breaks (unmeasured)

## History
- 2026-11-16 b34: created from the /goal docs
- 2026-11-17 b73: Sources line from the Trail of Bits Claude Code config study
- 2026-11-18 b160: Sources line from the trailofbits claude-code-config repo study; statement unchanged
