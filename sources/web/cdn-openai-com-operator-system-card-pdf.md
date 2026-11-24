---
url: https://cdn.openai.com/operator_system_card.pdf
title: "Operator System Card"
publisher: "OpenAI"
published: "January 23, 2025"
fetched: 2026-11-24
source_type: eval-report
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Operator System Card (OpenAI, January 23, 2025).

## Items

### 1. finding: Operator: actions were tiered by risk severity and ease of reversal; confirmations cut risk by approximately 90%, and on a 607-task set the mitigated model asked for confirmation with 92% average recall.
url: https://cdn.openai.com/operator_system_card.pdf
> We found 13 errors that caused some nuisance, although 8 of
> primarily through confirmations, which reduced the risk by approximately 90%.
> On an evaluation set of 607
> the post-mitigation model asks for confirmation with an average recall percentage of 92%, which
> In developing policy, we categorized tasks and actions by their risk severity, considering the potential for harm to the user or others, and the ease of reversing any negative outcomes.
limits: Vendor self-report; 100-prompt baseline is small; the 90% reduction method is not detailed; refusal recall (94%) is on a synthetic set; confirmation is decided by the model itself, so 8% of needed confirmations were missed.
decision: map/2 (supports): Tiers by severity and reversibility with confirmation for state-changing actions, measured; the 92% recall of model-decided confirmation supports classing level A by a rule outside the agent.
