---
name: Agent-written mutants separated test writers that rule mutants did not
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
Model-written test suites detected a mean 71.04% of rule-based mutants but 39.81% of agent-written mutants; the agent-written set spread models apart, while the rule-based set did not.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation Table 5; numbers loose (text 85.40% where the table says 75.43; 2,636 mutants against 3,934 released records)
- notes/items/arxiv-org-abs-2605-22175.md: SWE-Mutation Table 5 read from the arXiv note: rule-based kills 56-75% with models clustered, agentic 26-64% spread apart
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md: final PDF, Table 5; the best model's generated tests kill 63.70%
- sources/repos/Sunny4Coding__SWE-Mutation.md: README table, Python test generation on Mini-SWE-Agent

## History
- 2026-11-16 b25: created from SWE-Mutation
- 2026-11-16 m-b23: merged agentic-mutants-spread-test-writers into this item (same SWE-Mutation Table 5 finding, created in parallel by b26 from the arXiv note of the same paper); its Sources line moved here; statement unchanged
- 2026-11-16 b29: Sources line from the SWE-Mutation final PDF note; statement unchanged
- 2026-11-17 b105: Sources line from the SWE-Mutation repo study
