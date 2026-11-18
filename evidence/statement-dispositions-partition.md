---
name: "Every statement of a model-written test gets exactly one disposition"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Parse model-written tests in code and tag every statement with exactly one disposition (admitted, unresolved call, dropped for unknown names, assertion lifted, kept or dropped), so the logged counts form a partition; drop seeds that raise or time out.

## Sources
- sources/repos/se2p__pynguin.md: Pynguin large_language_model/parsing/AGENTS.md and llmosalgorithm.py; unmeasured

## History
- 2026-11-18 b154: created from the Pynguin repo study
