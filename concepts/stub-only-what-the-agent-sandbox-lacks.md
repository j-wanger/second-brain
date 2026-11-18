---
name: Keep local checks runnable in the agent's sandbox by stubbing only what it lacks
aliases: [agent sandbox build stub, placeholder assets in agent sandbox]
kind: pattern
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: test-under-users-conditions, type: contrasts, why: "shared: changing the environment checks run in; differs: that one warns a kinder test environment hides user failures, this one stubs one step only in the agent's sandbox so its other checks still run, every other environment staying strict"}
---
When an agent's sandbox lacks something the build needs, such as outbound network, let the build detect that sandbox and stub only the missing step, so the agent can still run the build and its local checks.

## Implementations
- sources/repos/dubzzz__fast-check.md: a prebuild script reads an environment variable set in a cloud-hosted coding agent's sandbox and writes placeholder images instead of fetching them; local machines and CI keep the strict fetch (unmeasured)

## History
- 2026-11-17 b122: created from the fast-check repo note
