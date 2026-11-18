---
name: In a self-scheduling agent probe the operator's instruments misled more than the agents
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A 2.5-day probe of two self-scheduling agents (63 cycles, 13 merged pull requests, 18 issues) found zero fabrications; the operator's instruments gave more false signals, and an operator-written trigger misdirected an agent for 8 cycles.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-perpetual-agent.md; two agents, one operator, stopped deliberately

## History
- 2026-11-18 b135: created from the KiroCrew repo study
