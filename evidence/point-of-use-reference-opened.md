---
name: Agents opened references named at the point of use; a front-loading host defeated late reads
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: mixed}
---
Over 44 scored runs on five skills and three harnesses, no run failed to open a reference named where needed; but a host reading every reference at load made a late-read safety path unreachable (Claude 0/1; Codex 1/1, Grok 1/1).

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: the front-loading host read 15 reference files before acting, losing the context saving the split exists for; front-loading result is one run per host

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study; evidence- because a host that loads every reference at once removes the saving and the late-read path
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
