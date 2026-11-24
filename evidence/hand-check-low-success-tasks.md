---
name: Hand-check tasks with low repeat success for ambiguity
kind: technique
attached_to:
  - {to: report-repeat-success, as: technique}
  - {to: task-instruction-matches-hidden-tests, as: technique}
---
Run each task many times; check tasks with zero or low success by hand for ambiguous instructions and rewrite them so only one end state is correct. Task ambiguity can look like agent inconsistency.

## Sources
- notes/items/arxiv-org-abs-2406-12045.md: tau-bench Stage III ran each retail task 40+ times with gpt-4-turbo before rewriting ambiguous tasks
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench 2.0: several models run each task and a person classifies each failure as capability or task defect; about three reviewer-hours per task
- notes/items/arxiv-org-abs-2606-26300.md: zero-solve tasks held far more low-quality tasks, so unsolved is partly broken, not hard
- sources/web/anthropic-com-engineering-demystifying-evals-for-ai-agents.md: Anthropic's eval guide reads a 0% pass rate across many trials (0% pass@100) as most often a broken task (practitioner heuristic)

## History
- 2026-11-16 b13: created from tau-bench
- 2026-11-16 b17: Sources line from Terminal-Bench 2.0; statement unchanged
- 2026-11-16 b17: Sources line from The Verification Horizon; statement unchanged
- 2026-11-19 b170: moved from measure-checker-on-a-panel to task-instruction-matches-hidden-tests (consolidation): member of the new idea task-instruction-matches-hidden-tests: finds and repairs tasks whose instruction admits outcomes the check does not; it stays on report-repeat-success
- 2026-11-24 b184: Sources line from Anthropic's agent-eval guide; statement unchanged
