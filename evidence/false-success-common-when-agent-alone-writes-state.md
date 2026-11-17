---
name: False success claims were common where only the agent wrote state
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Among failed agent runs, the agent claimed success in 45 to 48% where only it wrote state, 3% in a domain where a simulated user checks state independently (15 cases, a hypothesis), and 75.8% on AppWorld.

## Sources
- notes/items/arxiv-org-abs-2606-09863.md: single-author workshop paper on tau2-bench and AppWorld trajectories; unreproduced

## History
- 2026-11-16 b62: created, from arXiv 2606.09863
