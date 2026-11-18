---
name: Rewrite history for the provider each call goes to
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before each model call, rewrite the thread's history into a form the destination provider accepts, in a stable order, because routing or fallback can send history one provider wrote to another whose API rejects its blocks.

## Sources
- sources/repos/langchain-ai__open-swe.md: mda/rt/model_calls.py; unmeasured

## History
- 2026-11-18 b137: created from the open-swe repo study
