---
name: A credential proxy allows only the model calls the agent needs
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
The proxy injecting the model key denies every method, path and upstream but the inference calls the configured agent needs, with a local 403 before connecting, so a compromised guest cannot use the key for account or admin APIs.

## Sources
- sources/repos/trailofbits__coop.md: coop-proxy/src/proxy.rs operation_allowed_bytes and docs/credential-proxy.md; widening the list requires security review and tests (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits coop repo study
