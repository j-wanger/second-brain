---
name: Open the agent's pull request under the prompting user's identity
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Open the agent's pull request under the token of the user who prompted it, so the code host's own rule stops that user approving it and someone else must review.

## Sources
- notes/items/builders-ramp-com-post-why-we-built-our-background-agent.md: Inspect; a webhook tracks merges; unmeasured

## History
- 2026-11-16 b34: created from the Ramp background agent post
