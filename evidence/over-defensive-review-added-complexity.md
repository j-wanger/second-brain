---
name: An over-defensive review led the agent to add needless validation
kind: finding
attached_to:
  - {to: review-checks-correctness-not-need, as: evidence+}
---
Adversarial review of agent changes was myopic: one review was over-defensive about trusting another service, so the agent added excessive validation and complexity, and engineers often had to tell it no.

## Sources
- notes/items/anthropic-com-engineering-redesigning-source-control.md: anecdotal, no counts

## History
- 2026-11-16 b64: created from Anthropic's source-control post
