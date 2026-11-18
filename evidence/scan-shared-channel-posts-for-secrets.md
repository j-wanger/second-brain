---
name: Scan what agents post to a shared channel for secrets
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Because messages on a shared coordination channel are stored and read by other agents and a dashboard, scan outbound text for secret patterns (API keys, private keys, JWTs, high-entropy tokens). It cannot stop an agent acting outside the channel.

## Sources
- sources/repos/sumanyumuku98__Nerveplane.md: src/security/scan.ts, in-process regexes plus an optional local deny-list (unmeasured)

## History
- 2026-11-18 b158: created from the Nerveplane repo study
