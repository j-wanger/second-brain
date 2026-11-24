---
name: Operator's vendor-reported confirmations cut risk about 90%, and its model asked for needed confirmations with 92% recall
kind: finding
attached_to:
  - {to: controls-follow-cost-level, as: evidence+}
---
OpenAI's Operator system card tiers actions by harm severity and ease of reversal, and reports that confirmations reduced risk by approximately 90%; on a 607-task set the post-mitigation model asked for confirmation with 92% average recall.

## Sources
- sources/web/cdn-openai-com-operator-system-card-pdf.md: vendor self-report; the method behind the 90% reduction is not detailed; the model itself decides when to confirm, so it missed some confirmations the 607-task set needed

## History
- 2026-11-24 b183: created; evidence+ on controls-follow-cost-level: tiering by severity and reversibility with confirmations measurably cut risk, and a model deciding its own confirmations still missed some, which is why a rule outside the agent classes level A
