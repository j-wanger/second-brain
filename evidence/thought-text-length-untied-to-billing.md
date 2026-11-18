---
name: One model's returned thought text did not track its billed thinking
kind: finding
attached_to:
  - {to: returned-reasoning-may-not-be-the-chain, as: evidence+}
---
Three identical calls to one model returned thought text of 2080, 2960 and 2 characters while billing 1059, 1065 and 1196 thinking tokens; its characters per billed token spread P95/P5 4.1, against 1.8 for a model whose text tracked billing.

## Sources
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: TAXONOMY.md, gemini-3.1-pro against kimi-k3; 12 sampled calls for the visible-text baseline

## History
- 2026-11-17 b131: created from the agent-waste repo study
