---
name: A vendor's disable option was one term of an OR and disabled nothing
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
An agent SDK's documented option to turn off background summaries is one term of an OR, so it never disables anything; the only working setting removes background agents. A well-formed setting passes a configuration check yet has no effect.

## Sources
- notes/items/gist-github-com-flamerix-ai-c3905705cc4205e5de3011fa2e74efce.md: read from the client code by the gist authors

## History
- 2026-11-17 b78: created from the agent_summary gist
- 2026-11-17 f-b78: moved from check-agent-config-in-code (evidence-) to check-a-setting-by-its-effect (evidence+) (verifier b78, log 11913)
