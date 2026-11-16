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
- notes/items/docs-github-com-en-account-and-profile-how-tos-email-preferences-blocking-comman.md: a leak hook prints counts only, never the matched email or name, so the check does not leak into its own output (unmeasured)
- notes/items/gh-awslabs-git-secrets.md: a scanner prints matched lines to stderr, putting the secret into agent transcripts and CI logs (the case to avoid)
- notes/items/gh-awslabs-git-secrets.md: a guard that commits unsalted digests of short private words leaves them recoverable by hashing every candidate (inferred, the case to avoid)
- notes/items/gh-binwiederhier-ntfy.md: a free notification topic is readable by anyone who knows its name, so messages carry a name and state only and the topic URL stays out of the repo (unmeasured)
- notes/items/gh-jennyzzt-dgm.md: provider API keys pass as environment variables into the container where self-modified code runs; a proxy or scoped key would keep them out (the case to avoid)

## History
- 2026-11-16 b7: created from the Aident post on agent git identity; no hub's problem fits (closest untrusted-input-steers-the-agent, which needs attacker text); agent-email-leaks attached
- 2026-11-16 b9: refined with the GitHub email push-block note; statement unchanged
- 2026-11-16 b9: refined with the git-secrets note; statement unchanged; local-pattern-provider attached
- 2026-11-16 b12: refined with ntfy; statement unchanged
- 2026-11-16 b14: reviewer-without-secrets (technique) attached from OpenQodex; statement unchanged
- 2026-11-16 b15: credentials-held-by-proxy (technique) attached from Anthropic's sandboxing post; statement unchanged
- 2026-11-16 b20: Sources line on credentials-held-by-proxy from antfu/dev-container; statement unchanged
- 2026-11-16 b21: private-config-for-agent-cli (technique) attached from LiteLLM; statement unchanged
- 2026-11-16 b21: refined with the DGM repo; statement unchanged
