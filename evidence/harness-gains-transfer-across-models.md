---
name: Harness improvements found with one model carried over to others
aliases: [scaffold transfer]
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence-}
---
Harness or prompt changes found with one model also raised others: Claude 3.7 Sonnet went from 19.0% to 59.5%; Qwen3-8B prompts gave GPT-4.1-mini +9%. Not every aid is tied to one model's weakness.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md: Darwin Godel Machine; discovered improvements included line-range viewing, strict str_replace editing, multiple attempts with a picker, use of earlier attempts
- notes/items/arxiv-org-abs-2507-19457.md: GEPA prompts optimized on Qwen3-8B transferred to GPT-4.1-mini
- conflicts with: harness-tuning-fails-to-transfer, dgm-best-agent-did-not-beat-start
- conflicts with: model-scaffold-interaction
- notes/items/arxiv-org-abs-2509-19349.md: ShinkaEvolve's AIME scaffold found on gpt-4.1-nano (3 generators, 3 reviewers, 1 synthesizer) transfers to bigger models
- notes/items/arxiv-org-abs-2505-07270.md: SpecFix descriptions repaired with one model gave +10.48% on other models
- conflicts with: searched-workflows-model-specific
- notes/items/arxiv-org-abs-2408-08435.md: ADAS designs found with GPT-3.5 raised Claude Sonnet on ARC (48.3% vs 39.3%) and transferred to GSM8K (69.5% vs 43.6%)
- conflicts with: harness-swap-moved-scores-secondhand

## History
- 2026-11-16 b6: created from Darwin Godel Machine
- 2026-11-16 b6: Sources line from GEPA; statement adds its prompt transfer
- 2026-11-16 f6: "on SWE-bench" removed and mechanisms no longer called the transferred ones (verifier b6: not in source); conflicts listed
- 2026-11-16 b7: conflict with model-scaffold-interaction listed (SWE-bench convergence audit)
- 2026-11-16 b16: Sources line from ShinkaEvolve; statement unchanged
- 2026-11-16 b26: Sources line from SpecFix; statement unchanged
- 2026-11-16 b29: conflict with searched-workflows-model-specific listed (AFlow); statement unchanged
- 2026-11-16 b41: Sources line from ADAS
- 2026-11-17 b103: conflicts-with line to harness-swap-moved-scores-secondhand, which reports harness rankings uncorrelated across models
