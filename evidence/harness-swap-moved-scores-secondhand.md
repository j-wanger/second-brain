---
name: Harness swaps with fixed weights moved scores widely, by secondhand report
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
A compilation of outside reports: with model weights fixed, a harness change took ARC-AGI-3 from about 30% to 95.5% and SWE-bench Pro from 23% to 52% pass@1; harness rankings correlated about -0.05 across models.

## Sources
- sources/repos/RyanAlberts__best-of-Agent-Harnesses.md: comparisons/why-the-harness-matters.md, citing a paper, a practitioner post and Harness-Bench; no trial counts or setups given
- conflicts with: harness-gains-transfer-across-models

## History
- 2026-11-17 b103: created from the best-of-Agent-Harnesses repo study
