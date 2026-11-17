---
name: No compaction strategy beat self-summary; a cheaper summarizer hurt most
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
  - {to: small-model-for-narrow-helpers, as: evidence-}
---
No compaction strategy beat the agent's own summary: clearing old reasoning cut one model on PaperBench from 0.59 to 0.43, and summaries from a cheaper model cut another from 0.38 to 0.18; a third model was unaffected.

## Sources
- notes/items/arxiv-org-abs-2610-31778.md: results sections; the cheaper summarizer was the most damaging change for two of three models; few tasks, one scaffold
- conflicts with: rule-compaction-beat-llm-summarizer

## History
- 2026-11-16 b63: created from the compaction-friendly benchmarks paper
- 2026-11-17 b81: conflicts-with line added for rule-compaction-beat-llm-summarizer (CliffCompaction), where a rule-based compaction beat an LLM summary
