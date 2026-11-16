---
name: Tests behind reliably failed tasks were often narrow or wide
aliases: [narrow tests, wide tests]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Auditing 138 tasks a model reliably failed, reviewers found 49 with narrow tests (checking unstated implementation details) and 26 with wide tests (requiring unrequested features); a reported 59.4% of audited problems had tests rejecting correct code.

## Sources
- notes/items/latent-space-reading-end-swe-bench-verified.md: OpenAI's SWE-bench Verified retirement via a podcast writeup; hand-picked failed subset; counts conflict across sources; the 59.4% figure is from search snippets, unverified

## History
- 2026-11-16 b9: created from the SWE-bench Verified retirement writeup
