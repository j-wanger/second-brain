---
name: Tell the agent which failures predate its work
aliases: [pre-work test status]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: missing-information, role: primary}
relations: []
---
An agent that starts without knowing whether the tests were already failing cannot tell its own breakage from pre-existing failures. Tell it the pre-work state before it changes anything.

## Implementations
- notes/items/gh-antoga-agents-contract.md: the author names an agent starting work without knowing whether the tests were already red as a problem to solve; the note infers the fix mostly keeps it from chasing pre-existing failures (unmeasured)
- sources/repos/astral-sh__uv.md: the agent file says never to assume warnings or test failures are pre-existing, since main rarely has them (unmeasured)
- sources/repos/astral-sh__uv.md: the review prompt has the agent compare a finding's trigger at the merge base and the PR head and say when it already occurs on the base (unmeasured)
- sources/repos/scanaislop__aislop.md: hook feedback lists only findings new since a baseline fingerprinted as file:line:rule, meant to separate the agent's findings from legacy debt; a line inserted above legacy findings makes them look new (inferred from the fingerprint, unmeasured)

## History
- 2026-11-17 f-b73: created (verifier b73, log 11203): the b73 store_gap said no idea covers giving the agent the pre-work state, which makes the outcome new; baseline-test-status-at-start moved here from grade-by-world-evidence
- 2026-11-17 b115: refined with the uv repo study; statement unchanged
- 2026-11-17 f-b115: uv review-prompt line keeps only the merge-base comparison (verifier b115: ranking preferences and accepting no findings is not about pre-existing failures); statement unchanged
- 2026-11-18 b154: Implementations line from the aislop repo study; statement unchanged
- 2026-11-18 f-b154: verifier b154 (log 20500): a line-number-keyed baseline turns every inserted line into a new finding (finding-fingerprint-tuple's aislop line), so the scanaislop__aislop line keeps that limit instead of saying the agent answers only for what it introduced; statement unchanged
