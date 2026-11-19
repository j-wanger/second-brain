---
name: Rewrite history for the provider each call goes to
status: dropped
kind: technique
attached_to: []
---
Before each model call, rewrite the thread's history into a form the destination provider accepts, in a stable order, because routing or fallback can send history one provider wrote to another whose API rejects its blocks.

## Sources
- sources/repos/langchain-ai__open-swe.md: mda/rt/model_calls.py; unmeasured

## History
- 2026-11-18 b137: created from the open-swe repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to model-history-changed-only-where-content-enters (consolidation): the proposed idea keep-edited-history-a-valid-transcript failed admission part 2 (a narrower rule on how history the model saw may be changed, all unmeasured): technique on that idea, keeping a necessary history edit a valid record
- 2026-11-19 f-b169: verifier b169 (log 22571): dropped as an evidence item: rewriting the history the model saw into another provider's form is the re-rendering model-history-changed-only-where-content-enters says not to do, and no idea where history editing is the claim holds it (keep-edited-history-a-valid-transcript failed admission); held (store_gap): no idea says how a history edit stays a valid transcript, and a case-to-avoid line on model-history-changed-only-where-content-enters does not fit its 250-word body cap
- 2026-11-19 f-owner: owner ruling 2026-11-19 (case-to-avoid lines do not count toward the word cap): the f-b169 hold released; the open-swe source recorded as a case-to-avoid Implementations line on model-history-changed-only-where-content-enters; this item stays dropped
