---
name: A replay difference may be a regression, noise or a changed world
aliases: [world drift in replay]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
A replay difference may reflect a regression, noise, a scoring change, a changed world or several. A noisy control does not clear the candidate by itself, and drift can still reveal a real product failure.

## Implementations
- notes/items/gh-lloydjf-ratchet.md: Ratchet replays each contested pair once more with the unchanged parent skill to catch noise, and runs a web search for whether a world fact moved before a difference counts (unmeasured)
- notes/items/arxiv-org-abs-2607-09996.md: Who&When Pro replays a run's recorded prefix from a content-addressed tool cache, since re-running from scratch drifts before the point of interest and adds label noise (authors' statement, unmeasured)
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: LivePlan's inspection guide sorts each run the advisor broke into misleading guidance, run randomness, guidance not acted on, or a vanilla pass by chance (unmeasured)
- sources/repos/openai__openai-agents-python.md: a runtime-probe skill requires at least one known-good control case, such as the main branch or the same request without the suspected option, for a suspected regression (unmeasured)

## History
- 2026-11-17 f-b68: created (verifier b68, missed items at log 10598): b68's store_gap said no idea covers separating a regression from a changed world fact when replaying recorded runs, which makes the outcome new
- 2026-11-17 b79: refined with Who&When Pro; statement unchanged
- 2026-11-17 b96: refined with the LivePlan repo; statement unchanged
- 2026-11-17 b133: refusal-shaped-failure-not-drift (technique) attached from the config-drift-checker repo study; statement unchanged
- 2026-11-18 f-b146: Implementations line from the OpenAI Agents SDK repo study, the known-good control of extraction item 35 (verifier b146, missed); statement unchanged
- 2026-11-18 b156: no-regression-veto-blocked-noise (evidence+) attached from the cap-evolve repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
