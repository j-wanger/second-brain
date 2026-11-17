---
name: Simple harnesses beat hand-built multi-stage diagnosis agents
kind: finding
attached_to:
  - {to: dont-prescribe-the-investigation, as: evidence+}
---
On root cause analysis, a coding agent CLI reached 77% PR@1, a SQL agent 73%, one-shot 65%, the best published agent 53% and the best non-LLM method 39%; the simple harnesses won on every model run, by bootstrap test.

## Sources
- notes/items/arxiv-org-abs-2610-35767.md: Table 3; three of five baselines reimplemented; mechanism evidence is one case

## History
- 2026-11-16 b61: created from arXiv 2610.35767
