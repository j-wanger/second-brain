---
name: "Keep local checks runnable in the agent's sandbox by stubbing only what it lacks"
kind: technique
attached_to:
  - {to: run-the-change-to-verify, as: technique}
---
When an agent's sandbox lacks something the build needs, such as outbound network, let the build detect that sandbox and stub only the missing step, so the agent can still run the build and its local checks.

## Sources
- sources/repos/dubzzz__fast-check.md: a prebuild script reads an environment variable set in a cloud-hosted coding agent's sandbox and writes placeholder images instead of fetching them; local machines and CI keep the strict fetch (unmeasured)

## History
- 2026-11-18 c: demoted from idea stub-only-what-the-agent-sandbox-lacks: 'let the build detect that sandbox and stub only the missing step, so the agent can still run the build and its local checks' is one repo's way to keep running the change possible, which run-the-change-to-verify decides ('spend extra verification on running it').
