---
name: Give a tool call and its result one compression decision
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When cutting context, give a tool call and its tool result the same compression decision; a call whose result was handled differently makes the provider reject the replay.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: safety.rs

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to model-history-changed-only-where-content-enters (consolidation): the proposed idea keep-edited-history-a-valid-transcript failed admission part 2 (a narrower rule on how history the model saw may be changed, all unmeasured): technique on that idea, keeping a necessary history edit a valid record
- 2026-11-19 f-b169: verifier b169 (log 22570): restored to keep-loaded-context-small (technique): a rule for compacting accumulated history, which that idea's scope keeps; model-history-changed-only-where-content-enters forbids trimming seen history, so this does not carry it out
