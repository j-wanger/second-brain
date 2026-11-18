---
name: "Answer the sandbox's DNS on the host without asking upstream"
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Answer the sandbox's DNS queries on the host with synthetic A and AAAA replies and never query upstream, so DNS cannot carry data out; check the allowlist again on the address chosen at connect time, against DNS rebinding.

## Sources
- sources/repos/earendil-works__gondolin.md: docs/network.md, host/src/qemu/dns.ts and the guarded lookup in docs/security.md

## History
- 2026-11-17 b122: created from the Gondolin repo note
