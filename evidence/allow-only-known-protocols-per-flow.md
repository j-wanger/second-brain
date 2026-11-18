---
name: "Pass only recognised protocols through the sandbox's network"
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Mediate sandbox egress with a host-side network stack instead of NAT: classify each TCP flow and pass only HTTP, TLS (intercepted and replayed) or configured SSH, rejecting unknown protocols and HTTP CONNECT so the guest cannot tunnel.

## Sources
- sources/repos/earendil-works__gondolin.md: host/src/qemu/network-stack.ts and docs/security.md

## History
- 2026-11-17 b122: created from the Gondolin repo note
