---
url: https://cursor.com/blog/tab-rl
title: "Improving Cursor Tab with online RL"
publisher: "Cursor (Anysphere)"
published: "2025-09-12"
fetched: 2026-11-24
source_type: engineering-blog
method: web wave 3 for the thinnest v2 decisions (review/lenses/web3/result.json); quotes re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Improving Cursor Tab with online RL (Cursor (Anysphere), 2025-09-12).

## Items

### 1. instance: Cursor rolls new Tab checkpoints out to users several times a day because its learning signal needs on-policy samples from deployed users; the loop takes 1.5 to 2 hours; result 21% fewer suggestions, 28% higher accept rate
url: https://cursor.com/blog/tab-rl
> rolling out new models to users frequently throughout the day
> However, this only works if the actions are sampled from the policy being optimized.
> To get fresh "on-policy" samples, we need to deploy the new model to users and see how it behaves.
> Currently, it takes us 1.5 to 2 hours to roll out a checkpoint and collect the data for the next step.
> makes 21% fewer suggestions than the previous model
> 28% higher accept rate for the suggestions it makes
limits: A model-weights change, not a harness change; the post does not describe guard metrics or rollback; the outcomes are the vendor's own numbers.
decision: improving-the-harness/7 (condition): Shadow gives no signal when the metric is the user's reaction to the candidate's own output (accept or reject), so such changes go live directly in small reversible steps.
