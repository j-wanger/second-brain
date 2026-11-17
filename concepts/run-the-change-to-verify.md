---
name: Verify a change by running it, not by reading it again
aliases: [runtime verification, execute before review, run the product]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: grade-by-world-evidence, type: overlaps, why: "shared: judge by what happens, not by what is said; differs: that one ranks evidence against an agent's report, this one says a reader of code cannot see runtime behaviour at all"}
  - {to: union-of-checkers-catches-more, type: supports, why: "running the product is a differently built checker; another static reader of the same kind adds little"}
---
Reading a change, by a person or a model, cannot show how it behaves when run. Spend extra verification on running the changed product on real input, not on another reader.

## Implementations
- notes/items/heal-dev-benchmark.md: replays 236 real PRs; a runtime hunter drives each product through UI, API and jobs and proves each defect with a failing test, against diff-reading reviewer bots
- notes/items/arxiv-org-abs-2604-19049.md: Refute-or-Promote's mandatory empirical gate: no candidate bug reaches disclosure without a running test or proof of concept

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark; no idea held that static reading cannot prove runtime behaviour
- 2026-11-16 b51: refined with Refute-or-Promote; one-executed-test-beat-unanimous-reviewers (evidence+) and proof-of-concept-measured-itself (evidence-) attached; statement unchanged
- 2026-11-16 b52: evidence attached from AgentSWE; statement unchanged
- 2026-11-16 b52: evidence attached from BOBA; statement unchanged
- notes/items/simonwillison-net-guides-agentic-engineering-patterns.md: agentic manual testing: since passing tests do not show code works as intended, the agent runs edge cases, curls a dev server or drives a browser, then pins each bug found with a red/green test (unmeasured)

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark; no idea held that static reading cannot prove runtime behaviour
- 2026-11-16 b54: refined with Willison's agentic engineering patterns; statement unchanged
