---
name: Run guardrails enforced at a proxy outside the agent
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A proxy outside the agent enforces each run's limits by default: a 500-call cap, a block after 5 consecutive prompt-cache misses, and a credit budget with steering warnings at 80%, 90%, 95% and 99%; a negative budget disables both.

## Sources
- sources/repos/github__gh-aw.md: constants.go and the frontmatter reference; read, not run

## History
- 2026-11-17 b128: created from the gh-aw repo study
