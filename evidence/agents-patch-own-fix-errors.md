---
name: Agents kept a wrong hypothesis and patched the errors their fix caused
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
---
In hand-read coding-agent trajectories, agents failed to drop a wrong hypothesis and instead patched the errors their own fix had created; defensive patches could pass the tests without domain depth.

## Sources
- notes/items/arxiv-org-abs-2511-00197.md: qualitative, nine trajectories (sympy-12236 case)

## History
- 2026-11-17 b74: created from the trajectory study (2511.00197)
