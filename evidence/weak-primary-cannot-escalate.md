---
name: A weak primary model did not know when to escalate
aliases: [smart friend failure]
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence-}
---
In a vendor experiment, a primary model meant to escalate hard sub-problems to a stronger model failed: it was too weak to know when to escalate or what to ask.

## Sources
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: one vendor-reported experiment, no numbers given
- notes/items/cognition-com-blog-multi-agents-working.md: the follow-up post itself; worked as a router between two frontier models; suggested fixes are a required first consultation and domain escalation rules
- conflicts with: small-model-learned-when-to-ask

## History
- 2026-11-16 b9: created from Cognition's multi-agent posts
- 2026-11-16 b52: Sources line from Cognition's multi-agents-working post
- 2026-11-17 b74: conflicts line added; a trained 7B model did learn when to ask (SWE-Protege)
