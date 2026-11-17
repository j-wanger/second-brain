---
name: A per-repo context controller cut cost with pass rate held
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
Across 277 coding tasks and 5 agent-model settings, a controller that learned per repo which facts, tools and turn budget to give cut cost 18.4-30.9% with Pass@1 within about 1 point (up in 4 of 5).

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: Table 1; no seeds, variance or significance tests in the excerpt read; the controller's own model cost not reported
- notes/items/gh-microsoft-tokeneconomizer.md: README restates 18-31% lower mean cost on 277 SWE-Bench tasks across five agent and model pairs, Pass@1 up in 4 of 5; not checked against the paper

## History
- 2026-11-16 b30: created from TokenEconomizer
- 2026-11-16 b53: Sources line from the TokenEconomizer repo
