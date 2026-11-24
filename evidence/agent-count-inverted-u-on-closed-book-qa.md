---
name: On closed-book QA with up to 8 agents, multi-agent accuracy followed an inverted U in agent count, driven by coordination overhead
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: mixed}
---
Multi-agent performance did not scale monotonically with agent count: it rose with diminishing returns, then fell, an inverted U; the authors find the degradation causally driven by coordination overhead rather than long-context failure.

## Sources
- sources/web/arxiv-2606-00655.md: closed-book QA benchmarks, which the authors say may not capture collaborative benefit; tested only up to 8 agents; frameworks driven by one model

## History
- 2026-11-24 b184: created; mixed on fan-out-only-for-separable-work: on unseparable QA some extra agents helped before coordination overhead made more of them hurt
