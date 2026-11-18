---
name: First-come scheduling nearly matched elaborate policies in replay
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Replaying eleven weeks of 1,286 work items over 22 pools, age-only first-come scheduling gave 6.84 hours of priority-weighted flow time and three elaborate policies 6.70, below a 15 percent promotion bar fixed beforehand, so none shipped.

## Sources
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: replay of one fleet's recorded traffic, not a live deployment

## History
- 2026-11-18 b155: created from the engineering-reliable-coding-agents repo study
