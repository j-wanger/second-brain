---
name: The missing information was often already in the workspace
aliases: [in reach but unused]
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
  - {to: separate-retrieval-from-use, as: evidence+}
---
In 120 of 200 judged test-writing failures, the information the agent lacked was already in its own workspace.

## Sources
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench Sec. 5.4; judged by a model or a person on small samples; directional only

## History
- 2026-11-16 b9: created from Req2Test-Bench
