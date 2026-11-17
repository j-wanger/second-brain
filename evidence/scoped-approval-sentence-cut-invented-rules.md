---
name: Scoping one approval sentence cut invented restrictions
kind: finding
attached_to:
  - {to: scope-permission-wording, as: evidence+}
---
Replacing a vague system-prompt line about approval with a scoped one cut unsupported restrictions in summaries from 5.0% to 1.8% (development) and 1.8% to 0.3% (held-out); requests for approvals really needed barely moved.

## Sources
- notes/items/arxiv-org-abs-2611-06545.md: pre-specified; synthetic tool tasks
- sources/repos/Chuw1__handoff-audit.md: the repo's development-split result, 960 episodes per model and arm, McNemar p < 1e-10; no replay

## History
- 2026-11-16 b43: created from When Do Summaries Become Instructions?
- 2026-11-17 b90: Sources line from the handoff-audit repo
