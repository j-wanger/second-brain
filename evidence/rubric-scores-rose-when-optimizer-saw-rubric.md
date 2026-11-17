---
name: Rubric scores jumped when the rewriter was prompted with the rubric
kind: finding
attached_to:
  - {to: optimizer-prompts-omit-measurement, as: evidence+}
---
Across 197 paired tools, rewriting raised the median model-judged rubric score of every description part from 1.0-2.0 to 4.7-5.0; the rewriting prompt named the same parts the judges scored, so the gain partly measures compliance.

## Sources
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: wilcoxon_mcp_universe_bo_ao_results_after_grounded.csv; judges averaged across three models; no agent outcome in this table

## History
- 2026-11-17 b103: created from the tool-description replication package
