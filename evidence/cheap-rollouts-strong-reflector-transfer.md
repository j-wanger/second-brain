---
name: Prompt edits ranked by a cheap model transferred to a stronger one
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence-}
---
Optimizing a prompt with cheapest-model rollouts and a strong reflector, then deploying on a stronger model, scored 59.4% against 50.4% without this recipe on HotpotQA at about 14x less cost; pooled gain over 48 setups: +2.8%.

## Sources
- sources/repos/gepa-ai__gepa.md: optimize-cheap-deploy-strong post; 95% CI [+1.3, +4.4], positive in 36 of 48 setups; n=3 per family, so the ordering is a trend; tied on Claude/HotpotQA and only matched on prompt-insensitive tasks

## History
- 2026-11-17 b127: created from the GEPA repo study; limits select-changes-with-the-deployed-agent, whose changes were here ranked by a cheaper model's runs; rewording proposed
