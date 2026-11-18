---
name: A read-only key mount and a forwarded SSH agent both handed over the identity
kind: finding
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: evidence+}
---
A sandboxed guest given ~/.ssh as a read-only mount listed the key files and printed the private key; with SSH agent forwarding on, a guest could list the forwarded key and ask the agent to sign with it.

## Sources
- sources/repos/smol-machines__smolvm.md: docs/throwaway-machine/README.md; smolvm v1.23.1, a dummy key in a scratch HOME, a single observation

## History
- 2026-11-18 b157: created from the smolvm repo study
