---
name: Rewrite history for the provider each call goes to
kind: technique
attached_to:
  - {to: model-history-changed-only-where-content-enters, as: technique}
---
Before each model call, rewrite the thread's history into a form the destination provider accepts, in a stable order, because routing or fallback can send history one provider wrote to another whose API rejects its blocks.

## Sources
- sources/repos/langchain-ai__open-swe.md: mda/rt/model_calls.py; unmeasured

## History
- 2026-11-18 b137: created from the open-swe repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to model-history-changed-only-where-content-enters (consolidation): the proposed idea keep-edited-history-a-valid-transcript failed admission part 2 (a narrower rule on how history the model saw may be changed, all unmeasured): technique on that idea, keeping a necessary history edit a valid record
