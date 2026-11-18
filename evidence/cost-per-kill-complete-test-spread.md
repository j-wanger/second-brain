---
name: Cost per adequate test spread far wider than cost per run
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Across eight agent configurations, dollars per kill-complete test ranged from 0.15 to 3.92; Claude Code with Sonnet cost 0.680 per generation but 1.99 per kill-complete test.

## Sources
- sources/repos/code-philia__Req2Test-Bench.md: docs/agents.md; list prices from recorded token counts, runs without runtime packs

## History
- 2026-11-17 b119: created from the Req2Test-Bench repo
