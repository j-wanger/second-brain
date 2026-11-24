---
id: improving-the-harness/7
theme: improving-the-harness
question: When to retire an aid
status: proposed
ideas:
- scaffolding-expires-with-the-model
---
**Default:** Record the failure and model each aid addresses, and remove it per model once that failure stops [[scaffolding-expires-with-the-model]]. A one-line "compensates for" note beside each guard makes the removal test cheap when the model changes [[compensates-for-line-per-guard]].
**Why:** An aid added for one model's weakness can constrain a stronger one [[scaffolding-expires-with-the-model]]. One model wrapped up early as it neared what it believed was its context limit; the next version largely stopped, so the resets added for it were dropped [[context-anxiety-changed-by-model]].
**Changes when:** the aid's gain transfers across models, so it is not tied to one model's weakness [[harness-gains-transfer-across-models]]; or the removal was judged on easy tasks only: prompt cuts that looked free there took an agent from 60% to 0% on harder ones [[prompt-cuts-reverse-on-hard-tasks]].

## History
- 2026-11-23: extracted verbatim from themes/improving-the-harness.md section 7; ideas placed by the principles dry run (review/principles/)
