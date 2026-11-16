---
name: Harness improvements found with one model carried over to others
aliases: [scaffold transfer]
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence-}
---
Harness or prompt changes found with one model also raised others: Claude 3.7 Sonnet went from 19.0% to 59.5% on SWE-bench; Qwen3-8B prompts gave GPT-4.1-mini +9%. Not every aid is tied to one model's weakness.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md: Darwin Godel Machine; transferred gains were line-range viewing, strict str_replace editing, multiple attempts with a picker, use of earlier attempts
- notes/items/arxiv-org-abs-2507-19457.md: GEPA prompts optimized on Qwen3-8B transferred to GPT-4.1-mini

## History
- 2026-11-16 b6: created from Darwin Godel Machine
- 2026-11-16 b6: Sources line from GEPA; statement adds its prompt transfer
