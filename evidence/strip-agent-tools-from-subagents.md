---
name: Remove agent tools from a subagent's tool registry
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Give each subagent a cloned tool registry with every agent-calling tool removed, so it cannot start another subagent even under a wildcard tool grant.

## Sources
- sources/repos/google-gemini__gemini-cli.md: agents/local-executor.ts skips tools of Kind.Agent; the subagent's history stays out of the parent's context; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
