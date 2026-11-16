---
name: Keep private values out of the agent's context
aliases: [context-borne leak, identity in context]
kind: principle
parent: null
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: lethal-trifecta, type: overlaps, why: "shared: private data in reach of an agent with a way out leaks; differs: here no attacker is needed, the agent's own tool use carries it out"}
  - {to: enforce-advice-at-action-points, type: supports, why: "a rule against using the value relies on compliance; the check at the tool boundary does not"}
---
A private value in an agent's context can surface in its tool calls, such as commit metadata or request headers, with no attacker involved. Keep it out: the owner inspects such values, and guards print fixed messages, never the value.

## Implementations
- notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md: a coding agent's context carried the signed-in account email with "authorship" named as an allowed use; users report commits made with it and the address sent in a request header (the case to avoid)

## History
- 2026-11-16 b7: created from the Aident post on agent git identity; no hub's problem fits (closest untrusted-input-steers-the-agent, which needs attacker text); agent-email-leaks attached
