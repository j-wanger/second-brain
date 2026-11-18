---
name: Workers get scored only through a gateway
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
  - {to: limits-outside-the-agent, as: technique}
---
Autonomous workers submit candidate bytes and an allowed evaluation id to a gateway; identity comes from the token, claimed scores and task overrides are refused, hidden tests are not offered, and per-worker evaluation caps apply.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/gateway/service.py and docs/V1_EVALUATION_GATEWAY.md; unmeasured

## History
- 2026-11-18 b150: created from the Proteus repo study
