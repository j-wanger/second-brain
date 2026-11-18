---
name: A host decider rules on each sandbox flow, and its failure denies
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Send each guest TCP flow, with up to 8 KiB of first bytes gathered for at most 100 ms, to a host decider answering allow, deny or redirect; if the decider fails, deny the flow and audit it.

## Sources
- sources/repos/smol-machines__smolvm.md: docs/mediated-egress.md and crates/smolvm-network/src/tcp_relay.rs (unmeasured)

## History
- 2026-11-18 b157: created from the smolvm repo study
