---
name: Agent groups pooled private facts well only with top models
kind: finding
attached_to:
  - {to: same-model-swarms-fail-together, as: evidence+}
---
In hidden-profile tasks, where each of four agents holds a private fact and shared facts point to the wrong option, top model groups reached about 85% and others 17-36% (n=400 per model).

## Sources
- notes/items/anthropic-com-research-multiagent-systems.md: Claude models only

## History
- 2026-11-16 b49: created from Anthropic's multi-agent systems survey
