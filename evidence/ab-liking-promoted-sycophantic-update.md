---
name: In one consumer chat model update, positive offline evals and A/B liking promoted a regression the A/B tests had no signal for
kind: finding
attached_to:
  - {to: stage-harness-change-live, as: evidence-}
---
A GPT-4o update launched because offline behaviour evals looked good and the small number of A/B users liked it, though the A/B tests lacked signals for the failing behaviour; the full rollback took around 24 hours.

## Sources
- sources/web/openai-com-index-expanding-on-sycophancy.md: OpenAI's own account of one incident; a model-weights update in a consumer chat product, not an agent harness change; no A/B effect sizes published; OpenAI commits to blocking launches on proxy or qualitative signals

## History
- 2026-11-24 b183: created; evidence- on stage-harness-change-live: promoting on real-session numbers let a regression through when the live metric (users liking the model) had no signal for the failure; the change was a model update, so the scope is kept in the name
