---
name: On a synthetic execution task, models erred more once their own earlier errors were in context
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
  - {to: success-decays-with-horizon, as: evidence+}
---
On a synthetic execution task with plan and knowledge supplied, per-step accuracy degraded as steps increased, partly from self-conditioning: models made more mistakes once context held their own prior errors; larger models did not reduce this, thinking mitigated it.

## Sources
- sources/web/arxiv-2509-09677.md: isolates execution, not planning; effect sizes not in the abstract

## History
- 2026-11-24 b185: created from the long-horizon execution paper (The Illusion of Diminishing Returns)
