---
name: Searched agent designs beat hand designs on held-out tests, by little on knowledge sets
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With GPT-3.5, searched agent designs beat hand designs on held-out tests: DROP F1 79.4 vs 65.8, MGSM 53.4% vs 39.0%, ARC 13.7% vs 8.0%; gains on MMLU (69.6 vs 65.9) and GPQA (34.6 vs 31.6) were small.

## Sources
- notes/items/arxiv-org-abs-2408-08435.md: ADAS paper sections 4.1-4.2; ARC search used 20 validation questions and 25 iterations; later work questioned the gains (unverified in the note)
- sources/repos/ShengranHu__ADAS.md: results files; MGSM 53.4% vs 39.0% (LLM Debate) and GSM8K transfer 69.5% vs 34.9%; one search run per domain, best design at generation 4 of 30, later generations 6.8% to 47.4%

## History
- 2026-11-16 b41: created from the ADAS paper
- 2026-11-17 b105: Sources line from the ADAS repo study
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; searched against hand designs, with no archive ablation; it shows quality moving with the agent design while the model is fixed); attached to record-harness-version as evidence+
