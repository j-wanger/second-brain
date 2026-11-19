---
name: One prompt-merge step helped one model and hurt another
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
In the original GEPA paper, its merge step helped gpt-4.1-mini (+1.14 pp aggregate) but hurt Qwen3-8B (-2.45 pp).

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: as cited in the diagnostic's intent; the original paper gave no reason

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; a merge step with and without, not search with and without an archive; it stays on select-changes-with-the-deployed-agent)
