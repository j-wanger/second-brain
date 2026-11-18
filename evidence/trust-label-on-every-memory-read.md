---
name: Show each memory's trust tier on every read
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Give every stored memory a trust tier shown as a label on every read. Save instruction-like agent writes but flag them, and keep an agent-relayed user claim unconfirmed until the owner confirms at a terminal.

## Sources
- sources/repos/garrytan__gbrain.md: docs/guides/memory-trust.md and src/core/trust/tier.ts

## History
- 2026-11-17 b126: created from the gbrain repo study
