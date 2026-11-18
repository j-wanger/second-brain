---
name: Plant a convention in nearby files and classify adoption by code
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
To measure whether an agent reuses an existing convention, plant it in neighbouring files at controlled counts, then classify the agent's code deterministically (regex or AST) as following it or not, with no model judge.

## Sources
- notes/items/arxiv-org-abs-2610-38244.md: the paper's design; the note's inferred use for reuse scoring
- notes/items/arxiv-org-abs-2601-21276.md: the note's proposal to plant a helper the task should reuse and check by AST or call graph whether the agent called it or wrote a new one (inferred, untested)
- sources/repos/langchain-ai__skills-benchmarks.md: string checks flag required modern patterns and forbidden deprecated APIs in agent code; a record-only validator logs whether the agent used the bundled CLI or wrote from scratch; no planting; unmeasured

## History
- 2026-11-16 b52: created from the precedent-or-intent paper
- 2026-11-17 b74: Sources line from the agent PR redundancy study
- 2026-11-18 b137: Sources line from the skills-benchmarks repo study
